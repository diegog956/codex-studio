#!/usr/bin/env python3
"""Validate Logo Studio SVG safety and release manifest integrity."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import xml.etree.ElementTree as ET


FORBIDDEN = {"script", "foreignObject", "image"}


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def check_svg(path: Path) -> list[str]:
    errors: list[str] = []
    try:
        root = ET.parse(path).getroot()
    except (ET.ParseError, OSError) as exc:
        return [f"{path}: invalid XML ({exc})"]
    if local_name(root.tag) != "svg":
        errors.append(f"{path}: root is not svg")
    viewbox = root.attrib.get("viewBox", "").split()
    try:
        nums = [float(v) for v in viewbox]
        if len(nums) != 4 or not all(math.isfinite(v) for v in nums) or nums[2] <= 0 or nums[3] <= 0:
            raise ValueError
    except ValueError:
        errors.append(f"{path}: missing or invalid finite viewBox")
    for node in root.iter():
        tag = local_name(node.tag)
        if tag in FORBIDDEN:
            errors.append(f"{path}: forbidden <{tag}> element")
        if tag == "text":
            errors.append(f"{path}: live text must be converted to paths for release")
        for key, value in node.attrib.items():
            name = local_name(key).lower()
            val = value.strip().lower()
            if name.startswith("on"):
                errors.append(f"{path}: event attribute {name} is forbidden")
            if name == "href" and (val.startswith(("http:", "https:", "data:", "//"))):
                errors.append(f"{path}: external or embedded href is forbidden")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("project_root", type=Path)
    parser.add_argument("--release", action="store_true")
    args = parser.parse_args()

    root = args.project_root.expanduser().resolve()
    package = root / "deliverables" / "logo"
    errors: list[str] = []
    svgs = sorted(package.rglob("*.svg")) if package.exists() else []
    if not svgs:
        errors.append(f"{package}: no SVG files found")
    for path in svgs:
        errors.extend(check_svg(path))

    manifest_path = package / "manifest.json"
    if args.release:
        if not manifest_path.is_file():
            errors.append(f"{manifest_path}: missing release manifest")
        else:
            try:
                manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
                items = manifest.get("files")
                if not isinstance(items, list) or not items:
                    errors.append(f"{manifest_path}: files must be a non-empty array")
                else:
                    for index, item in enumerate(items):
                        if not isinstance(item, dict):
                            errors.append(f"manifest item {index}: must be an object")
                            continue
                        rel = item.get("path", "")
                        expected = item.get("sha256", "")
                        role = item.get("role", "")
                        if not role:
                            errors.append(f"manifest item {index}: missing role")
                        if not isinstance(rel, str) or not rel or Path(rel).is_absolute() or ".." in Path(rel).parts:
                            errors.append(f"manifest item {index}: unsafe path")
                            continue
                        target = (package / rel).resolve()
                        if package.resolve() not in target.parents or not target.is_file():
                            errors.append(f"manifest item {index}: file not found ({rel})")
                        elif not re.fullmatch(r"[0-9a-f]{64}", str(expected)) or sha256(target) != expected:
                            errors.append(f"manifest item {index}: sha256 mismatch ({rel})")
            except (OSError, json.JSONDecodeError) as exc:
                errors.append(f"{manifest_path}: invalid JSON ({exc})")

    if errors:
        print("VALIDATION FAILED")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"VALIDATION PASSED: {len(svgs)} SVG file(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
