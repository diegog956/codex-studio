#!/usr/bin/env python3
"""Create a non-destructive Logo Studio workspace."""

from __future__ import annotations

import argparse
from pathlib import Path


DIRS = (
    "_inputs/inbox",
    "_inputs/current-brand",
    "_inputs/references",
    "_inputs/business",
    ".logo-studio",
    "deliverables/logo/master",
    "deliverables/logo/variants",
    "deliverables/logo/exports",
    "deliverables/logo/previews",
)

FILES = {
    "_inputs/README.md": """# Intake\n\nDrop every available logo, image, document, link, and reference into `inbox/`. The agent will inspect, rename, and organize it after you return control. Do not place credentials here.\n""",
    ".logo-studio/brief.md": """# Logo brief\n\n## Verified facts\n\n## Operator decisions\n\n## Assumptions\n\n## Audience and positioning\n\n## Desired and avoided perception\n\n## Uses and constraints\n\n## Reference conclusions\n\n## Approval criteria\n\n## Open risks\n""",
    ".logo-studio/project-state.md": """# Project state\n\n- Phase: intake\n- Last decision:\n- Next action: operator adds available material to `_inputs/inbox/`\n\n## Asset ledger\n\n## Rejected directions\n\n## Private operating notes\n""",
    ".logo-studio/originality-screen.md": """# Preliminary originality screen\n\nThis is a creative similarity screen, not legal clearance.\n\n| Date | Query | Source | Result | Risk/action |\n|---|---|---|---|---|\n""",
}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("project_root", type=Path)
    args = parser.parse_args()

    root = args.project_root.expanduser().resolve()
    if (root / ".premium-landing").exists():
        raise SystemExit(
            "Refusing shared root: Premium Landing already owns this directory. "
            "Use a dedicated identity module root."
        )
    root.mkdir(parents=True, exist_ok=True)
    created: list[str] = []
    preserved: list[str] = []

    for rel in DIRS:
        target = (root / rel).resolve()
        if root not in target.parents:
            raise SystemExit(f"Unsafe path: {target}")
        if not target.exists():
            target.mkdir(parents=True)
            created.append(rel + "/")

    for rel, content in FILES.items():
        target = (root / rel).resolve()
        if root not in target.parents:
            raise SystemExit(f"Unsafe path: {target}")
        if target.exists():
            preserved.append(rel)
        else:
            target.write_text(content, encoding="utf-8", newline="\n")
            created.append(rel)

    print(f"Project root: {root}")
    print(f"Created: {len(created)}")
    print(f"Preserved: {len(preserved)}")
    if created:
        print("Next: return control so the operator can fill _inputs/inbox/.")
    else:
        print("Workspace already initialized; continue from project state.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
