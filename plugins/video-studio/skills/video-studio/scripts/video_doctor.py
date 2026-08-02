#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys


def version(command: str) -> str | None:
    path = shutil.which(command)
    if not path:
        return None
    result = subprocess.run([path, "-version"], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return result.stdout.splitlines()[0] if result.stdout else path


def main() -> int:
    parser = argparse.ArgumentParser(description="Check Video Studio runtime dependencies.")
    parser.add_argument("--require-core", action="store_true")
    args = parser.parse_args()
    tools = {name: version(name) for name in ("ffmpeg", "ffprobe")}
    tools.update({name: shutil.which(name) for name in ("node", "npx")})
    encoders: list[str] = []
    if tools["ffmpeg"]:
        result = subprocess.run([shutil.which("ffmpeg"), "-hide_banner", "-encoders"], capture_output=True, text=True, encoding="utf-8", errors="replace")
        for name in ("h264_nvenc", "h264_qsv", "h264_amf", "hevc_nvenc", "hevc_qsv", "hevc_amf"):
            if name in result.stdout:
                encoders.append(name)
    payload = {"python": sys.version.split()[0], "tools": tools, "hardware_encoders": encoders, "core_ready": bool(tools["ffmpeg"] and tools["ffprobe"])}
    print(json.dumps(payload, indent=2))
    return 1 if args.require_core and not payload["core_ready"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
