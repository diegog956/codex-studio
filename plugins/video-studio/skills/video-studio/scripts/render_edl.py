#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path
import shutil
import subprocess
import tempfile


def run(command: list[str]) -> None:
    result = subprocess.run(command, text=True, encoding="utf-8", errors="replace")
    if result.returncode:
        raise SystemExit(f"Command failed ({result.returncode}): {' '.join(command)}")


def probe(path: Path) -> dict:
    result = subprocess.run([shutil.which("ffprobe") or "ffprobe", "-v", "error", "-show_streams", "-of", "json", str(path)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if result.returncode:
        raise SystemExit(result.stderr.strip())
    return json.loads(result.stdout)


def source_path(edl: dict, item: dict) -> Path:
    value = edl.get("sources", {}).get(item["source"], item["source"])
    path = Path(value).expanduser().resolve()
    if not path.is_file():
        raise SystemExit(f"Missing source: {path}")
    return path


def main() -> int:
    parser = argparse.ArgumentParser(description="Render a deterministic straight-cut Video Studio EDL.")
    parser.add_argument("edl_json", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--subtitles", type=Path)
    parser.add_argument("--crf", type=int, default=18)
    parser.add_argument("--preset", default="medium")
    args = parser.parse_args()
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise SystemExit("ffmpeg and ffprobe are required")

    edl = json.loads(args.edl_json.read_text(encoding="utf-8"))
    if not edl.get("ranges"):
        raise SystemExit("EDL contains no ranges")
    first = source_path(edl, edl["ranges"][0])
    first_video = next(stream for stream in probe(first)["streams"] if stream.get("codec_type") == "video")
    profile = edl.get("output", {})
    width = int(profile.get("width", first_video["width"]))
    height = int(profile.get("height", first_video["height"]))
    fps_value = profile.get("fps", first_video.get("avg_frame_rate", "30/1"))
    fps = float(Fraction(str(fps_value))) if "/" in str(fps_value) else float(fps_value)
    global_filter = str(edl.get("video_filter", "")).strip()
    args.output.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="video-studio-render-", dir=args.output.parent) as temp_name:
        temp = Path(temp_name)
        segments: list[Path] = []
        for index, item in enumerate(edl["ranges"]):
            source = source_path(edl, item)
            start, end = float(item["start"]), float(item["end"])
            duration = end - start
            if duration <= 0:
                raise SystemExit(f"Invalid range {index}: end must be greater than start")
            streams = probe(source)["streams"]
            has_audio = any(stream.get("codec_type") == "audio" for stream in streams)
            segment = temp / f"segment-{index:04d}.mp4"
            filters = [f"fps={fps:g}", f"scale={width}:{height}:force_original_aspect_ratio=decrease", f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2", "setsar=1", "format=yuv420p"]
            for extra in (global_filter, str(item.get("video_filter", "")).strip()):
                if extra:
                    filters.append(extra)
            command = [shutil.which("ffmpeg") or "ffmpeg", "-y", "-ss", f"{start:.6f}", "-t", f"{duration:.6f}", "-i", str(source)]
            if not has_audio:
                command += ["-f", "lavfi", "-t", f"{duration:.6f}", "-i", "anullsrc=r=48000:cl=stereo"]
            audio_map = "0:a:0" if has_audio else "1:a:0"
            fade_out = max(0.0, duration - 0.03)
            command += ["-map", "0:v:0", "-map", audio_map, "-vf", ",".join(filters), "-af", f"aresample=48000,afade=t=in:st=0:d=0.03,afade=t=out:st={fade_out:.6f}:d=0.03", "-c:v", "libx264", "-crf", str(args.crf), "-preset", args.preset, "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-shortest", str(segment)]
            run(command)
            segments.append(segment)

        concat_file = temp / "concat.txt"
        concat_file.write_text("\n".join(f"file '{path.as_posix().replace(chr(39), chr(39) + chr(92) + chr(39) + chr(39))}'" for path in segments) + "\n", encoding="utf-8")
        base = temp / "base.mp4"
        run([shutil.which("ffmpeg") or "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_file), "-c", "copy", str(base)])

        if args.subtitles:
            subtitle = args.subtitles.expanduser().resolve()
            if not subtitle.is_file():
                raise SystemExit(f"Missing subtitles: {subtitle}")
            escaped = subtitle.as_posix().replace(":", "\\:").replace("'", "\\'")
            run([shutil.which("ffmpeg") or "ffmpeg", "-y", "-i", str(base), "-vf", f"subtitles=filename='{escaped}'", "-c:v", "libx264", "-crf", str(args.crf), "-preset", args.preset, "-c:a", "copy", "-movflags", "+faststart", str(args.output)])
        else:
            shutil.copy2(base, args.output)

    print(json.dumps({"output": str(args.output.resolve()), "segments": len(edl["ranges"]), "width": width, "height": height, "fps": fps}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
