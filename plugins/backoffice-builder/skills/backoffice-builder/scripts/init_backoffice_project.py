#!/usr/bin/env python3
"""Create a non-destructive Backoffice Builder module skeleton."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import subprocess


DIRECTORIES = (
    "_inputs/inbox",
    "_inputs/requirements",
    "_inputs/data-model",
    "_inputs/references",
    "_inputs/legacy",
    "_inputs/handoffs/business",
    "_inputs/handoffs/brand",
    "_inputs/handoffs/design",
    ".backoffice-builder",
    "src",
    "worker",
    "shared",
    "supabase/migrations",
    "supabase/tests",
    "supabase/seed",
    "tests/unit",
    "tests/integration",
    "tests/e2e",
    "tests/visual",
    "docs/operator",
    "docs/technical",
    "deliverables/integration-kit",
)

FILES = {
    "README.md": """# Backoffice

Este módulo será gestionado por Backoffice Builder. Los comandos verificados de desarrollo, pruebas, build y despliegue se documentarán aquí cuando el stack quede materializado.

- Brief: [`.backoffice-builder/brief.md`](.backoffice-builder/brief.md)
- Alcance: [`.backoffice-builder/scope-contract.md`](.backoffice-builder/scope-contract.md)
- Material recibido: [`_inputs/`](_inputs/)
""",
    "_inputs/README.md": """# Entradas

Podés dejar todo mezclado en `inbox/`; el agente inspeccionará y clasificará los archivos.

- `requirements/`: procesos, reglas, roles y reportes.
- `data-model/`: SQL, diagramas, planillas, exports o descripciones de datos.
- `references/`: URLs, capturas, Figma y notas visuales.
- `legacy/`: material de sistemas anteriores.
- `handoffs/`: paquetes versionados importados de Discovery, Identidad o Landing. No editarlos manualmente.

No guardes contraseñas, tokens, datos reales innecesarios ni credenciales.
""",
    ".backoffice-builder/brief.md": "# Brief del backoffice\n\nEstado: borrador\n",
    ".backoffice-builder/scope-contract.md": "# Contrato de alcance\n\nEstado: pendiente de aprobación\n",
    ".backoffice-builder/data-audit.md": "# Auditoría del modelo de datos\n\nEstado: pendiente\n",
    ".backoffice-builder/project-state.md": "# Estado privado\n\nFase: intake\n",
    ".backoffice-builder/assets.md": "# Activos y licencias\n",
    ".backoffice-builder/release-state.md": "# Estado privado de releases\n",
    "docs/operator/README.md": "# Guía operativa\n\nSe completará con el sistema implementado.\n",
    "docs/technical/README.md": "# Documentación técnica\n\nSe completará con arquitectura, datos, permisos, pruebas y operación.\n",
}

IGNORE_LINES = (
    ".env",
    ".env.*",
    "!.env.example",
    "node_modules/",
    "dist/",
    ".wrangler/",
    "playwright-report/",
    "test-results/",
    ".backoffice-builder/project-state.md",
    ".backoffice-builder/assets.md",
    ".backoffice-builder/release-state.md",
)


def safe_path(root: Path, relative: str) -> Path:
    path = root / relative
    resolved = path.resolve(strict=False)
    if os.path.normcase(os.path.commonpath((str(root), str(resolved)))) != os.path.normcase(str(root)):
        raise ValueError(f"Path escapes module root: {relative}")
    return path


def find_parent_git(root: Path) -> Path | None:
    for parent in root.parents:
        if (parent / ".git").exists():
            return parent
    return None


def update_gitignore(root: Path) -> str:
    target = root / ".gitignore"
    if target.is_symlink():
        raise ValueError(f"Refusing symlinked .gitignore: {target}")
    if target.exists() and not target.is_file():
        raise ValueError(f"Expected regular .gitignore file: {target}")
    existing = target.read_text(encoding="utf-8").splitlines() if target.is_file() else []
    missing = [line for line in IGNORE_LINES if line not in existing]
    if not missing:
        return "preserved"
    content = "\n".join(existing)
    if content and not content.endswith("\n"):
        content += "\n"
    content += "\n".join(missing) + "\n"
    target.write_text(content, encoding="utf-8")
    return "updated" if existing else "created"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("backoffice_root", type=Path)
    parser.add_argument("--init-git", action="store_true")
    parser.add_argument("--allow-legacy-root", action="store_true")
    args = parser.parse_args()

    root = args.backoffice_root.expanduser().resolve()
    if root.name.casefold() != "backoffice" and not args.allow_legacy_root and not (root / ".backoffice-builder").exists():
        raise SystemExit("Refusing ambiguous root: use <project-root>/backoffice or --allow-legacy-root for an established module")
    if (root / ".logo-studio").exists() or (root / ".premium-landing").exists():
        raise SystemExit("Refusing shared module root owned by another skill")
    if args.init_git and not (root / ".git").exists():
        parent_git = find_parent_git(root)
        if parent_git:
            raise SystemExit(f"Refusing nested repository; parent Git root detected: {parent_git}")
    root.mkdir(parents=True, exist_ok=True)

    created: list[str] = []
    preserved: list[str] = []
    for relative in DIRECTORIES:
        path = safe_path(root, relative)
        if path.exists():
            if not path.is_dir() or path.is_symlink():
                raise NotADirectoryError(f"Expected safe directory: {path}")
            preserved.append(relative + "/")
        else:
            path.mkdir(parents=True)
            created.append(relative + "/")

    for relative, content in FILES.items():
        path = safe_path(root, relative)
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            if not path.is_file() or path.is_symlink():
                raise IsADirectoryError(f"Expected safe file: {path}")
            preserved.append(relative)
        else:
            path.write_text(content, encoding="utf-8")
            created.append(relative)

    ignore_status = update_gitignore(root)
    git_status = "not requested"
    if args.init_git:
        if (root / ".git").exists():
            git_status = "preserved"
        else:
            subprocess.run(["git", "init", str(root)], check=True, capture_output=True, text=True)
            git_status = "initialized"

    print(f"Backoffice root: {root}")
    print("Created: " + (", ".join(created) if created else "nothing"))
    print("Preserved: " + (", ".join(preserved) if preserved else "nothing"))
    print(f".gitignore: {ignore_status}")
    print(f"Git: {git_status}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
