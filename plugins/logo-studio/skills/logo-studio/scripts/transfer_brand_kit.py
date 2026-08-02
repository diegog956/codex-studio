#!/usr/bin/env python3
"""Validate and install a Logo Studio brand kit into a consumer module."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import tempfile


SCHEMA = "logo-studio.brand-kit.v1"
PACKET_ID = re.compile(r"[a-z0-9][a-z0-9._-]{0,79}\Z")
HASH = re.compile(r"[0-9a-f]{64}\Z")


def digest(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def inside(root: Path, path: Path) -> bool:
    try:
        return os.path.commonpath((str(root), str(path))) == str(root)
    except ValueError:
        return False


def reject_symlink_components(root: Path, path: Path) -> None:
    relative = path.relative_to(root)
    current = root
    for part in relative.parts:
        current = current / part
        if current.is_symlink():
            raise ValueError(f"Symlinked intake path is not allowed: {current}")


def load_packet(source: Path) -> tuple[dict, list[tuple[Path, str]]]:
    manifest_path = source / "manifest.json"
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Invalid manifest: {exc}") from exc
    if manifest.get("schema") != SCHEMA:
        raise ValueError(f"Unsupported schema: {manifest.get('schema')!r}")
    packet_id = manifest.get("packet_id", "")
    if not isinstance(packet_id, str) or not PACKET_ID.fullmatch(packet_id):
        raise ValueError("Invalid packet_id")
    items = manifest.get("files")
    if not isinstance(items, list) or not items:
        raise ValueError("files must be a non-empty array")

    verified: list[tuple[Path, str]] = []
    seen: set[str] = set()
    source_root = source.resolve()
    for index, item in enumerate(items):
        if not isinstance(item, dict) or not item.get("role"):
            raise ValueError(f"File {index}: missing role")
        rel = item.get("path")
        expected = item.get("sha256")
        if not isinstance(rel, str) or "\\" in rel:
            raise ValueError(f"File {index}: path must use POSIX separators")
        pure = PurePosixPath(rel)
        if pure.is_absolute() or not pure.parts or any(part in ("", ".", "..") for part in pure.parts):
            raise ValueError(f"File {index}: unsafe path")
        normalized = pure.as_posix()
        if normalized == "manifest.json" or normalized in seen:
            raise ValueError(f"File {index}: duplicate or reserved path")
        if not isinstance(expected, str) or not HASH.fullmatch(expected):
            raise ValueError(f"File {index}: invalid sha256")
        path = source.joinpath(*pure.parts)
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"File {index}: missing file or symlink ({normalized})")
        resolved = path.resolve()
        if not inside(source_root, resolved) or digest(path) != expected:
            raise ValueError(f"File {index}: path escape or hash mismatch ({normalized})")
        seen.add(normalized)
        verified.append((path, normalized))
    return manifest, verified


def same_packet(source: Path, destination: Path, files: list[tuple[Path, str]]) -> bool:
    if not destination.is_dir():
        return False
    if destination.is_symlink() or (destination / "manifest.json").is_symlink():
        return False
    if not (destination / "manifest.json").is_file() or digest(source / "manifest.json") != digest(destination / "manifest.json"):
        return False
    return all((destination / rel).is_file() and digest(src) == digest(destination / rel) for src, rel in files)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("logo_project_root", type=Path)
    parser.add_argument("consumer_module_root", type=Path)
    args = parser.parse_args()

    source = args.logo_project_root.expanduser().resolve() / "deliverables" / "brand-kit" / "portable"
    consumer = args.consumer_module_root.expanduser().resolve()
    consumer.mkdir(parents=True, exist_ok=True)
    manifest, files = load_packet(source)
    packet_id = manifest["packet_id"]
    if consumer.name.casefold() == "backoffice" or (consumer / ".backoffice-builder").is_dir():
        intake = consumer / "_inputs" / "handoffs" / "brand"
    else:
        intake = consumer / "_inputs" / "brand-kit"
    reject_symlink_components(consumer, intake)
    if not inside(consumer, intake.resolve(strict=False)):
        raise SystemExit(f"Intake escapes consumer root: {intake}")
    intake.mkdir(parents=True, exist_ok=True)
    destination = intake / packet_id
    if destination.is_symlink():
        raise SystemExit(f"Symlinked destination is not allowed: {destination}")

    if destination.exists():
        if not same_packet(source, destination, files):
            raise SystemExit(f"Destination packet exists with different content: {destination}")
    else:
        staging = Path(tempfile.mkdtemp(prefix=".brand-kit-", dir=intake))
        try:
            shutil.copy2(source / "manifest.json", staging / "manifest.json")
            for src, rel in files:
                target = staging / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, target)
            staging.replace(destination)
        except Exception:
            shutil.rmtree(staging, ignore_errors=True)
            raise

    manifest_hash = digest(source / "manifest.json")
    current = {"packet_id": packet_id, "manifest_sha256": manifest_hash}
    current_path = intake / "current.json"
    temporary = intake / ".current.json.tmp"
    temporary.write_text(json.dumps(current, indent=2) + "\n", encoding="utf-8")
    temporary.replace(current_path)
    print(f"Installed packet: {packet_id}")
    print(f"Manifest SHA-256: {manifest_hash}")
    print(f"Destination: {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
