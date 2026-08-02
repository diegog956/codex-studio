#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path
from datetime import datetime, timezone


DIRECTORIES = (
    "_inputs/raw", "_inputs/brand", "_inputs/music", "_inputs/fonts", "_inputs/brief",
    ".video-studio", "analysis/frames", "analysis/contact-sheets", "analysis/scene-maps",
    "analysis/candidates", "working/proxies", "working/transcripts", "working/subtitles",
    "working/audio", "working/color", "working/crops", "working/motion", "working/renders",
    "previews/current", "previews/revisions", "outputs", "docs",
)


def main() -> int:
    parser = argparse.ArgumentParser(description="Initialize a non-destructive Video Studio project.")
    parser.add_argument("project_root", type=Path)
    args = parser.parse_args()
    root = args.project_root.expanduser().resolve()
    root.mkdir(parents=True, exist_ok=True)
    for relative in DIRECTORIES:
        (root / relative).mkdir(parents=True, exist_ok=True)

    state = root / ".video-studio" / "state.json"
    if not state.exists():
        payload = {
            "schema": "video-studio.state.v1",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "phase": "awaiting-media",
            "current_preview": None,
            "approved_outputs": [],
        }
        state.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    inbox_note = root / "_inputs" / "LEEME.txt"
    if not inbox_note.exists():
        inbox_note.write_text(
            "Dejá todos los videos crudos y materiales recibidos dentro de _inputs/raw.\n"
            "No hace falta ordenarlos ni renombrarlos. No guardes credenciales aquí.\n",
            encoding="utf-8",
        )

    media = [p for p in (root / "_inputs" / "raw").rglob("*") if p.is_file()]
    print(json.dumps({"project_root": str(root), "media_files": len(media), "ready": bool(media)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
