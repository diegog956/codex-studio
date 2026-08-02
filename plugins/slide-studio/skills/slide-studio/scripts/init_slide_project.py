#!/usr/bin/env python3
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("root")
    args = parser.parse_args()

    root = Path(args.root).expanduser().resolve()
    root.mkdir(parents=True, exist_ok=True)
    for relative in (
        "_inputs",
        "outputs",
        ".slide-studio/revisions",
        ".slide-studio/archive",
    ):
        (root / relative).mkdir(parents=True, exist_ok=True)

    state_path = root / ".slide-studio/state.json"
    if not state_path.exists():
        now = datetime.now(timezone.utc).isoformat()
        state = {
            "schemaVersion": 1,
            "createdAt": now,
            "updatedAt": now,
            "stage": "initialized",
            "sourceDeck": None,
            "communicationJob": None,
            "selectedTemplate": None,
            "contentLedger": [],
            "decisions": [],
            "currentRevision": None,
            "canonical": None,
            "history": [],
        }
        state_path.write_text(
            json.dumps(state, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    print(json.dumps({
        "root": str(root),
        "inputs": str(root / "_inputs"),
        "outputs": str(root / "outputs"),
        "state": str(state_path),
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()

