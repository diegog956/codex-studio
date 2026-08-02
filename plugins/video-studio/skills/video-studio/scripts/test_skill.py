#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


HERE = Path(__file__).resolve().parent


def run(*args: object) -> subprocess.CompletedProcess[str]:
    result = subprocess.run([sys.executable, *(str(arg) for arg in args)], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if result.returncode:
        raise AssertionError(f"Failed: {args}\n{result.stdout}\n{result.stderr}")
    return result


def main() -> int:
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise SystemExit("ffmpeg and ffprobe are required for tests")
    with tempfile.TemporaryDirectory(prefix="video-studio-test-") as temp_name:
        root = Path(temp_name) / "project"
        run(HERE / "init_video_project.py", root)
        source = root / "_inputs" / "raw" / "sample.mp4"
        ffmpeg = subprocess.run([shutil.which("ffmpeg"), "-y", "-f", "lavfi", "-i", "testsrc2=size=320x180:rate=30:duration=3", "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000:duration=3", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", str(source)], capture_output=True, text=True)
        assert ffmpeg.returncode == 0, ffmpeg.stderr
        inventory = root / ".video-studio" / "media-inventory.json"
        run(HERE / "inventory_media.py", root / "_inputs" / "raw", inventory)
        assert len(json.loads(inventory.read_text(encoding="utf-8"))["files"]) == 1

        transcript = root / "working" / "transcripts" / "words.json"
        transcript.write_text(json.dumps({"sources": {"sample": {"words": [{"start": 0.2, "end": 0.6, "word": "Hola"}, {"start": 0.7, "end": 1.1, "word": "mundo"}, {"start": 1.8, "end": 2.2, "word": "final"}]}}}), encoding="utf-8")
        edl = root / ".video-studio" / "edl.json"
        edl.write_text(json.dumps({"sources": {"sample": str(source)}, "ranges": [{"source": "sample", "start": 0.0, "end": 1.25}, {"source": "sample", "start": 1.65, "end": 2.5}], "output": {"width": 320, "height": 180, "fps": 30}}), encoding="utf-8")
        subtitles = root / "working" / "subtitles" / "master.srt"
        run(HERE / "build_subtitles.py", transcript, edl, subtitles)
        assert "Hola mundo" in subtitles.read_text(encoding="utf-8")
        output = root / "previews" / "revisions" / "r001.mp4"
        run(HERE / "render_edl.py", edl, output, "--subtitles", subtitles, "--preset", "ultrafast")
        assert output.is_file() and output.stat().st_size > 1000
        probe = subprocess.run([shutil.which("ffprobe"), "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(output)], capture_output=True, text=True)
        duration = float(probe.stdout.strip())
        assert 1.9 <= duration <= 2.3, duration
    print("ALL_TESTS_PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
