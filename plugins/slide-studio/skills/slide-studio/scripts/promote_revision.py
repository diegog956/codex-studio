#!/usr/bin/env python3
import argparse
import hashlib
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path


DELIVERABLES = {
    "pptx": "presentacion-final.pptx",
    "pdf": "presentacion-final.pdf",
    "comparison": "comparativa.pdf",
    "changes": "cambios.txt",
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def resolve_file(value: str | None, suffix: str) -> Path | None:
    if not value:
        return None
    path = Path(value).expanduser().resolve()
    if not path.is_file() or path.suffix.lower() != suffix:
        raise SystemExit(f"Archivo inválido: {path}")
    return path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("root")
    parser.add_argument("pptx")
    parser.add_argument("--pdf")
    parser.add_argument("--comparison")
    parser.add_argument("--changes")
    args = parser.parse_args()

    root = Path(args.root).expanduser().resolve()
    state_dir = root / ".slide-studio"
    outputs = root / "outputs"
    revisions = (state_dir / "revisions").resolve()
    state_path = state_dir / "state.json"
    if not state_path.is_file():
        raise SystemExit("Proyecto Slide Studio no inicializado.")

    pptx = resolve_file(args.pptx, ".pptx")
    assert pptx is not None
    try:
        pptx.relative_to(revisions)
    except ValueError as exc:
        raise SystemExit("La revisión PPTX debe estar dentro de .slide-studio/revisions/.") from exc

    candidates = {
        "pptx": pptx,
        "pdf": resolve_file(args.pdf, ".pdf"),
        "comparison": resolve_file(args.comparison, ".pdf"),
        "changes": resolve_file(args.changes, ".txt"),
    }

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    archive = state_dir / "archive" / stamp
    existing = [outputs / name for name in DELIVERABLES.values() if (outputs / name).exists()]
    if existing:
        archive.mkdir(parents=True, exist_ok=False)
        for path in existing:
            shutil.move(str(path), str(archive / path.name))

    outputs.mkdir(parents=True, exist_ok=True)
    promoted = {}
    for kind, source in candidates.items():
        if source is None:
            continue
        target = outputs / DELIVERABLES[kind]
        shutil.copy2(source, target)
        promoted[kind] = {
            "path": str(target),
            "sha256": sha256(target),
        }

    state = json.loads(state_path.read_text(encoding="utf-8"))
    now = datetime.now(timezone.utc).isoformat()
    release = {
        "promotedAt": now,
        "revision": str(pptx),
        "deliverables": promoted,
        "archivedPrevious": str(archive) if existing else None,
    }
    state["updatedAt"] = now
    state["stage"] = "delivered"
    state["currentRevision"] = str(pptx)
    state["canonical"] = promoted["pptx"]
    state.setdefault("history", []).append(release)
    state_path.write_text(
        json.dumps(state, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(release, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
