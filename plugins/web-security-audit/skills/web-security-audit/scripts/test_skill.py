#!/usr/bin/env python3
"""Deterministic self-test for the web-security-audit skill."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def snapshot() -> dict[str, str]:
    result: dict[str, str] = {}
    for path in sorted(ROOT.rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts:
            result[str(path.relative_to(ROOT))] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


def main() -> int:
    required = [
        ROOT / "SKILL.md",
        ROOT / "agents" / "openai.yaml",
        ROOT / "references" / "threat-model-and-scope.md",
        ROOT / "references" / "web-security-matrix.md",
        ROOT / "references" / "deterministic-tooling.md",
        ROOT / "references" / "active-validation.md",
        ROOT / "references" / "remediation-mode.md",
        ROOT / "references" / "report-format.md",
    ]
    missing = [str(path.relative_to(ROOT)) for path in required if not path.is_file()]
    if missing:
        raise AssertionError(f"Missing required resources: {missing}")

    instructions = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    for command in ("AUDITAR SEGURIDAD", "VALIDAR ACTIVAMENTE", "CREAR CORRECCION"):
        if command not in instructions:
            raise AssertionError(f"Missing public command: {command}")
    if "audit-only" not in instructions.lower():
        raise AssertionError("Audit-only default is not explicit")

    before = snapshot()
    run = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "security_doctor.py")],
        check=True,
        capture_output=True,
        text=True,
    )
    report = json.loads(run.stdout)
    if not {"core_ready", "tools"}.issubset(report):
        raise AssertionError("Doctor output is incomplete")
    after = snapshot()
    if before != after:
        raise AssertionError("Doctor mutated the skill directory")

    print("ALL_TESTS_PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
