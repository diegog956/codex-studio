#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess


MEDIA_EXTENSIONS = {".mp4", ".mov", ".mkv", ".m4v", ".avi", ".webm", ".mts", ".m2ts", ".mpg", ".mpeg", ".wav", ".mp3", ".m4a", ".aac", ".flac"}


def fingerprint(path: Path) -> str:
    stat = path.stat()
    digest = hashlib.sha256()
    digest.update(f"{stat.st_size}:{stat.st_mtime_ns}".encode())
    with path.open("rb") as handle:
        digest.update(handle.read(1024 * 1024))
        if stat.st_size > 1024 * 1024:
            handle.seek(max(0, stat.st_size - 1024 * 1024))
            digest.update(handle.read(1024 * 1024))
    return digest.hexdigest()


def probe(path: Path) -> dict:
    command = [shutil.which("ffprobe") or "ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)]
    result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if result.returncode:
        return {"path": str(path), "error": result.stderr.strip(), "fingerprint": fingerprint(path)}
    data = json.loads(result.stdout)
    return {"path": str(path), "fingerprint": fingerprint(path), "size_bytes": path.stat().st_size, **data}


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a deterministic ffprobe inventory.")
    parser.add_argument("input_root", type=Path)
    parser.add_argument("output_json", type=Path)
    args = parser.parse_args()
    if not shutil.which("ffprobe"):
        raise SystemExit("ffprobe is required")
    root = args.input_root.expanduser().resolve()
    files = sorted(p for p in root.rglob("*") if p.is_file() and p.suffix.lower() in MEDIA_EXTENSIONS)
    payload = {"schema": "video-studio.inventory.v1", "input_root": str(root), "files": [probe(path) for path in files]}
    args.output_json.parent.mkdir(parents=True, exist_ok=True)
    args.output_json.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(args.output_json.resolve()), "files": len(files), "errors": sum("error" in item for item in payload["files"])}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
