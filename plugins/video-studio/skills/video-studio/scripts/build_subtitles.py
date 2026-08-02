#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path


def stamp(seconds: float, vtt: bool = False) -> str:
    milliseconds = max(0, round(seconds * 1000))
    hours, milliseconds = divmod(milliseconds, 3_600_000)
    minutes, milliseconds = divmod(milliseconds, 60_000)
    secs, milliseconds = divmod(milliseconds, 1000)
    separator = "." if vtt else ","
    return f"{hours:02d}:{minutes:02d}:{secs:02d}{separator}{milliseconds:03d}"


def collect(transcript: dict, edl: dict) -> list[dict]:
    sources = transcript.get("sources", {})
    output_words: list[dict] = []
    offset = 0.0
    for item in edl["ranges"]:
        start, end = float(item["start"]), float(item["end"])
        words = sources[item["source"]]["words"]
        for word in words:
            midpoint = (float(word["start"]) + float(word["end"])) / 2
            if start <= midpoint <= end:
                output_words.append({"start": max(0.0, float(word["start"]) - start + offset), "end": min(end - start, float(word["end"]) - start) + offset, "text": str(word.get("word", word.get("text", ""))).strip()})
        offset += end - start
    return [word for word in output_words if word["text"]]


def chunk(words: list[dict], max_words: int, max_chars: int, max_gap: float, max_duration: float) -> list[dict]:
    cues: list[dict] = []
    current: list[dict] = []
    for word in words:
        proposed = " ".join([*(w["text"] for w in current), word["text"]])
        split = bool(current) and (len(current) >= max_words or len(proposed) > max_chars or word["start"] - current[-1]["end"] > max_gap or word["end"] - current[0]["start"] > max_duration)
        if split:
            cues.append({"start": current[0]["start"], "end": current[-1]["end"], "text": " ".join(w["text"] for w in current)})
            current = []
        current.append(word)
    if current:
        cues.append({"start": current[0]["start"], "end": current[-1]["end"], "text": " ".join(w["text"] for w in current)})
    return cues


def main() -> int:
    parser = argparse.ArgumentParser(description="Map word timestamps through a Video Studio EDL and build subtitles.")
    parser.add_argument("transcript_json", type=Path)
    parser.add_argument("edl_json", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--max-words", type=int, default=6)
    parser.add_argument("--max-chars", type=int, default=42)
    parser.add_argument("--max-gap", type=float, default=0.55)
    parser.add_argument("--max-duration", type=float, default=3.0)
    args = parser.parse_args()
    transcript = json.loads(args.transcript_json.read_text(encoding="utf-8"))
    edl = json.loads(args.edl_json.read_text(encoding="utf-8"))
    cues = chunk(collect(transcript, edl), args.max_words, args.max_chars, args.max_gap, args.max_duration)
    vtt = args.output.suffix.lower() == ".vtt"
    lines = ["WEBVTT", ""] if vtt else []
    for index, cue in enumerate(cues, 1):
        if not vtt:
            lines.append(str(index))
        lines.extend([f"{stamp(cue['start'], vtt)} --> {stamp(cue['end'], vtt)}", cue["text"], ""])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"output": str(args.output.resolve()), "cues": len(cues)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
