#!/usr/bin/env python3
"""Self-test Backoffice Builder scaffolding and cross-module handoffs."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile


HERE = Path(__file__).resolve().parent
SKILLS = HERE.parent.parent
INIT = HERE / "init_backoffice_project.py"
IMPORT = HERE / "import_handoffs.py"
PACKAGE_INTEGRATION = HERE / "package_integration_kit.py"


def sibling_script(skill: str, script: str) -> Path:
    candidates = (
        SKILLS / skill / "scripts" / script,
        HERE.parents[3] / skill / "skills" / skill / "scripts" / script,
        Path.home() / ".codex" / "skills" / skill / "scripts" / script,
    )
    return next((path for path in candidates if path.is_file()), candidates[0])


PACKAGE_DESIGN = sibling_script("premium-landing", "package_design_kit.py")
IMPORT_INTEGRATION = sibling_script("premium-landing", "import_integration_kit.py")
TRANSFER_BRAND = sibling_script("logo-studio", "transfer_brand_kit.py")
SKILL_MD = HERE.parent / "SKILL.md"
DESIGN_UX = HERE.parent / "references" / "design-and-ux.md"


def run(*args: object, succeed: bool = True) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        [sys.executable, *(str(arg) for arg in args)],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if succeed and result.returncode:
        raise AssertionError(f"Command failed: {args}\n{result.stdout}\n{result.stderr}")
    if not succeed and not result.returncode:
        raise AssertionError(f"Command unexpectedly passed: {args}")
    return result


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    skill_text = SKILL_MD.read_text(encoding="utf-8")
    design_text = DESIGN_UX.read_text(encoding="utf-8")
    assert "explicitly confirmed template/reference direction is sufficient authority" in skill_text
    assert "Never pause or mark the task/goal blocked merely because visual adjectives" in skill_text
    assert "missing vocabulary is not a blocker" in design_text

    with tempfile.TemporaryDirectory(prefix="backoffice-builder-test-") as temporary:
        overall = Path(temporary)
        backoffice = overall / "backoffice"
        landing = overall / "landing"
        identity = overall / "identidad"

        run(INIT, backoffice, "--init-git")
        run(INIT, backoffice, "--init-git")
        assert (backoffice / ".git").is_dir()
        assert (backoffice / ".backoffice-builder" / "scope-contract.md").is_file()

        design_source = overall / "design-source"
        design_source.mkdir()
        (design_source / "visual-rules.md").write_text("# Visual rules\n", encoding="utf-8")
        design_packet = landing / "deliverables" / "design-kit" / "portable"
        run(PACKAGE_DESIGN, design_source, design_packet, "--packet-id", "design-test-v1", "--source-release", "abc123")

        integration_source = overall / "integration-source"
        integration_source.mkdir()
        (integration_source / "routes.md").write_text("# Public routes\n", encoding="utf-8")
        integration_packet = backoffice / "deliverables" / "integration-kit" / "portable"
        run(PACKAGE_INTEGRATION, integration_source, integration_packet, "--packet-id", "integration-test-v1", "--source-release", "def456")

        discovery_packet = overall / ".website-discovery" / "portable"
        discovery_packet.mkdir(parents=True)
        discovery_brief = discovery_packet / "brief.md"
        discovery_brief.write_text("# Business brief\n", encoding="utf-8")
        discovery_manifest = {
            "packet_id": "discovery-test-v1",
            "version": 1,
            "status": "approved",
            "files": ["brief.md"],
            "sha256": {"brief.md": sha256(discovery_brief)},
        }
        (discovery_packet / "manifest.json").write_text(json.dumps(discovery_manifest, indent=2) + "\n", encoding="utf-8")

        run(IMPORT, overall, backoffice)
        run(IMPORT_INTEGRATION, overall, landing)
        assert (backoffice / "_inputs" / "handoffs" / "design" / "design-test-v1" / "visual-rules.md").is_file()
        assert (backoffice / "_inputs" / "handoffs" / "business" / "discovery-test-v1" / "brief.md").is_file()
        assert (landing / "_inputs" / "integration-kit" / "integration-test-v1" / "routes.md").is_file()

        (design_packet / "visual-rules.md").write_text("tampered\n", encoding="utf-8")
        run(IMPORT, overall, backoffice, succeed=False)

        brand_packet = identity / "deliverables" / "brand-kit" / "portable"
        (brand_packet / "assets").mkdir(parents=True)
        logo = brand_packet / "assets" / "logo.svg"
        logo.write_text('<svg xmlns="http://www.w3.org/2000/svg"></svg>\n', encoding="utf-8")
        manifest = {
            "schema": "logo-studio.brand-kit.v1",
            "packet_id": "brand-test-v1",
            "brand_name": "Test",
            "created_at": "2026-07-22T00:00:00Z",
            "source_logo_version": "v1",
            "files": [{"path": "assets/logo.svg", "sha256": sha256(logo), "role": "logo-primary"}],
        }
        (brand_packet / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        run(TRANSFER_BRAND, identity, backoffice)
        assert (backoffice / "_inputs" / "handoffs" / "brand" / "brand-test-v1" / "assets" / "logo.svg").is_file()

        unsafe = overall / "unsafe-root"
        run(INIT, unsafe, succeed=False)

        parent_repo = overall / "parent-repository"
        (parent_repo / ".git").mkdir(parents=True)
        nested_backoffice = parent_repo / "backoffice"
        run(INIT, nested_backoffice, "--init-git", succeed=False)
        assert not nested_backoffice.exists()

    print("ALL_TESTS_PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
