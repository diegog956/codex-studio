#!/usr/bin/env python3
"""Inventory optional security tools without installing or mutating anything."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


TOOLS: dict[str, list[str]] = {
    "git": ["git", "--version"],
    "python": [sys.executable, "--version"],
    "node": ["node", "--version"],
    "npm": ["npm", "--version"],
    "gh": ["gh", "--version"],
    "docker": ["docker", "--version"],
    "semgrep": ["semgrep", "--version"],
    "gitleaks": ["gitleaks", "version"],
    "trivy": ["trivy", "--version"],
    "osv-scanner": ["osv-scanner", "--version"],
    "syft": ["syft", "version"],
    "strix": ["strix", "--version"],
}


def inspect_tool(name: str, command: list[str]) -> dict[str, object]:
    executable = shutil.which(command[0]) if command[0] != sys.executable else sys.executable
    if not executable:
        return {"available": False, "path": None, "version": None, "error": None}

    checked_command = [executable, *command[1:]]
    try:
        result = subprocess.run(
            checked_command,
            capture_output=True,
            text=True,
            timeout=8,
            check=False,
            shell=False,
        )
        output = (result.stdout or result.stderr).strip().splitlines()
        return {
            "available": result.returncode == 0,
            "path": str(Path(executable).resolve()),
            "version": output[0] if output else None,
            "error": None if result.returncode == 0 else f"exit {result.returncode}",
        }
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"available": False, "path": executable, "version": None, "error": type(exc).__name__}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-core", action="store_true", help="Fail unless Git and Python are available.")
    args = parser.parse_args()

    inventory = {name: inspect_tool(name, command) for name, command in TOOLS.items()}
    payload = {
        "mutating": False,
        "tools": inventory,
        "core_ready": bool(inventory["git"]["available"] and inventory["python"]["available"]),
    }
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0 if payload["core_ready"] or not args.require_core else 2


if __name__ == "__main__":
    raise SystemExit(main())
