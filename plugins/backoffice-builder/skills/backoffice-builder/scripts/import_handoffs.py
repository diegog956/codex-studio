#!/usr/bin/env python3
"""Discover, validate, and immutably install sibling portable packets."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import tempfile


HASH = re.compile(r"[0-9a-f]{64}\Z")
PACKET_ID = re.compile(r"[a-z0-9][a-z0-9._-]{0,79}\Z")
SOURCES = (
    ("business", ".website-discovery/portable/manifest.json"),
    ("brand", "identidad/deliverables/brand-kit/portable/manifest.json"),
    ("design", "landing/deliverables/design-kit/portable/manifest.json"),
)


def digest(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def inside(root: Path, path: Path) -> bool:
    try:
        return os.path.normcase(os.path.commonpath((str(root), str(path)))) == os.path.normcase(str(root))
    except ValueError:
        return False


def reject_symlink_components(root: Path, path: Path) -> None:
    relative = path.relative_to(root)
    current = root
    for part in relative.parts:
        current = current / part
        if current.is_symlink():
            raise ValueError(f"Symlinked intake path is not allowed: {current}")


def load_packet(manifest_path: Path) -> tuple[dict, list[tuple[Path, str]]]:
    if manifest_path.is_symlink() or not manifest_path.is_file():
        raise ValueError(f"Missing or unsafe manifest: {manifest_path}")
    root = manifest_path.parent.resolve()
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Invalid manifest {manifest_path}: {exc}") from exc
    packet_id = manifest.get("packet_id")
    if not isinstance(packet_id, str) or not PACKET_ID.fullmatch(packet_id):
        raise ValueError(f"Invalid packet_id in {manifest_path}")
    items = manifest.get("files")
    if not isinstance(items, list) or not items:
        raise ValueError(f"Manifest files must be non-empty: {manifest_path}")
    hash_map = manifest.get("sha256")
    if hash_map is not None and not isinstance(hash_map, dict):
        raise ValueError(f"Manifest sha256 must be an object: {manifest_path}")

    verified: list[tuple[Path, str]] = []
    seen: set[str] = set()
    for index, item in enumerate(items):
        if isinstance(item, str):
            item = {
                "path": item,
                "sha256": hash_map.get(item) if isinstance(hash_map, dict) else None,
                "role": Path(item).stem.replace("_", "-"),
            }
        if not isinstance(item, dict) or not isinstance(item.get("role"), str) or not item["role"]:
            raise ValueError(f"File {index}: missing role")
        rel = item.get("path")
        expected = item.get("sha256")
        if not isinstance(rel, str) or "\\" in rel:
            raise ValueError(f"File {index}: invalid path")
        pure = PurePosixPath(rel)
        if pure.is_absolute() or not pure.parts or any(part in ("", ".", "..") for part in pure.parts):
            raise ValueError(f"File {index}: unsafe path")
        normalized = pure.as_posix()
        if normalized == "manifest.json" or normalized in seen:
            raise ValueError(f"File {index}: duplicate or reserved path")
        if not isinstance(expected, str) or not HASH.fullmatch(expected):
            raise ValueError(f"File {index}: invalid sha256")
        source = root.joinpath(*pure.parts)
        if source.is_symlink() or not source.is_file():
            raise ValueError(f"File {index}: missing file or symlink")
        resolved = source.resolve()
        if not inside(root, resolved) or digest(source) != expected:
            raise ValueError(f"File {index}: escape or hash mismatch")
        seen.add(normalized)
        verified.append((source, normalized))
    return manifest, verified


def same_packet(source_manifest: Path, destination: Path, files: list[tuple[Path, str]]) -> bool:
    target_manifest = destination / "manifest.json"
    return (
        destination.is_dir()
        and not destination.is_symlink()
        and target_manifest.is_file()
        and not target_manifest.is_symlink()
        and digest(source_manifest) == digest(target_manifest)
        and all((destination / rel).is_file() and digest(src) == digest(destination / rel) for src, rel in files)
    )


def install(kind: str, source_manifest: Path, backoffice: Path, overall: Path) -> tuple[str, str, Path]:
    manifest, files = load_packet(source_manifest)
    packet_id = manifest["packet_id"]
    intake = backoffice / "_inputs" / "handoffs" / kind
    reject_symlink_components(backoffice, intake)
    if not inside(backoffice, intake.resolve(strict=False)):
        raise ValueError(f"Intake escapes backoffice root: {intake}")
    intake.mkdir(parents=True, exist_ok=True)
    destination = intake / packet_id
    if destination.is_symlink():
        raise ValueError(f"Symlinked destination is not allowed: {destination}")
    if destination.exists():
        if not same_packet(source_manifest, destination, files):
            raise ValueError(f"Destination collision with different content: {destination}")
    else:
        staging = Path(tempfile.mkdtemp(prefix=f".{kind}-", dir=intake))
        try:
            shutil.copy2(source_manifest, staging / "manifest.json")
            for source, relative in files:
                target = staging / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, target)
            staging.replace(destination)
        except Exception:
            shutil.rmtree(staging, ignore_errors=True)
            raise

    manifest_hash = digest(source_manifest)
    source_rel = source_manifest.relative_to(overall).as_posix()
    current = {"packet_id": packet_id, "manifest_sha256": manifest_hash, "source": source_rel}
    temporary = intake / ".current.json.tmp"
    temporary.write_text(json.dumps(current, indent=2) + "\n", encoding="utf-8")
    temporary.replace(intake / "current.json")
    return packet_id, manifest_hash, destination


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("overall_project_root", type=Path)
    parser.add_argument("backoffice_root", type=Path)
    args = parser.parse_args()
    overall = args.overall_project_root.expanduser().resolve()
    backoffice = args.backoffice_root.expanduser().resolve()
    expected = (overall / "backoffice").resolve()
    if backoffice != expected and not (backoffice / ".backoffice-builder").is_dir():
        raise SystemExit("Backoffice root must be <overall-project-root>/backoffice or an established module")
    if not inside(overall, backoffice):
        raise SystemExit("Backoffice root is outside the overall project root")

    installed = 0
    for kind, relative in SOURCES:
        source = overall / relative
        if not source.exists():
            print(f"Not found: {kind} ({relative})")
            continue
        packet_id, manifest_hash, destination = install(kind, source, backoffice, overall)
        print(f"Installed {kind}: {packet_id} {manifest_hash} -> {destination}")
        installed += 1
    print(f"Installed packets: {installed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
