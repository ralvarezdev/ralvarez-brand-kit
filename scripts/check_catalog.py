#!/usr/bin/env python3
"""Check catalog/styles.json against the token package and the app repos.

Stdlib only. Prints one line per problem and exits 1 on any; prints a short ok
line otherwise. Paths in the catalogue are relative to its "base" directory.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog/styles.json"
GUIDE = ROOT / "docs/guides/styles-and-themes.md"
GALLERY = ROOT / "gallery/index.html"

# Package CSS file stem -> catalogue style id. A new layer file fails until it is
# added here and to (or deliberately kept out of) the catalogue.
PACKAGE_STYLES = {
    "tokens": "default",
    "soft": "soft",
    "sharp": "sharp",
    "landing": "landing",
    "roles": "roles",
}
TOKENS_DIR = "libraries/ralvarez-ts/tokens/src"

# Directories that hold generated output, proposals or docs rather than app UI.
SKIP_DIRS = {
    ".git",
    ".next",
    ".astro",
    "node_modules",
    "dist",
    "build",
    "storybook-static",
    "mockups",
    "docs",
    "tmp",
    "reference",
    "demo-kit",
    "visual-baselines",
    "coverage",
    "test-results",
    "playwright-report",
    "public",
}
UI_SUFFIXES = {".html", ".astro", ".tsx", ".ts", ".jsx", ".js", ".css"}
DATA_STYLE = re.compile(r'data-style\s*=\s*["\']?([a-z][a-z-]*)')


def fail(errors: list[str], where: str, message: str) -> None:
    errors.append(f"{where}: {message}")


def check_path(errors: list[str], base: Path, where: str, rel: str) -> bool:
    if not rel:
        fail(errors, where, "missing path")
        return False
    if not (base / rel).exists():
        fail(errors, where, f"path does not exist: {rel}")
        return False
    return True


def scan_data_styles(repo: Path) -> dict[str, set[str]]:
    found: dict[str, set[str]] = {}
    for path in repo.rglob("*"):
        if path.is_file():
            if path.suffix not in UI_SUFFIXES:
                continue
            if any(part in SKIP_DIRS for part in path.relative_to(repo).parts):
                continue
            try:
                text = path.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            for match in DATA_STYLE.finditer(text):
                found.setdefault(match.group(1), set()).add(str(path.relative_to(repo)))
    return found


def main() -> int:
    errors: list[str] = []
    if not CATALOG.exists():
        print(f"missing {CATALOG}", file=sys.stderr)
        return 1
    try:
        catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"catalog/styles.json: invalid JSON: {exc}", file=sys.stderr)
        return 1

    base = Path(catalog.get("base", "")).expanduser()
    if not base.exists():
        print(f"catalog/styles.json: base directory not found: {base}", file=sys.stderr)
        return 1

    for key in ("styles", "palettes", "themes", "apps", "surfaces"):
        if key not in catalog:
            fail(errors, "catalog", f"missing top-level key: {key}")

    styles = catalog.get("styles", [])
    palettes = catalog.get("palettes", [])
    apps = catalog.get("apps", [])
    surfaces = catalog.get("surfaces", [])
    style_ids = {s.get("id") for s in styles}
    palette_ids = {p.get("id") for p in palettes}
    surface_ids = {s.get("id") for s in surfaces}

    for style in styles:
        sid = style.get("id", "?")
        check_path(errors, base, f"style {sid}", style.get("source", ""))

    for palette in palettes:
        pid = palette.get("id", "?")
        check_path(errors, base, f"palette {pid}", palette.get("source", ""))

    for name, theme in catalog.get("themes", {}).items():
        check_path(errors, base, f"theme {name}", theme.get("source", ""))

    package_dir = base / TOKENS_DIR
    if not package_dir.is_dir():
        fail(errors, "tokens package", f"missing directory: {TOKENS_DIR}")
    else:
        for css in sorted(package_dir.glob("*.css")):
            expected = PACKAGE_STYLES.get(css.stem)
            if expected is None:
                fail(errors, "tokens package", f"unmapped layer file: {css.name} (add it to the catalogue and PACKAGE_STYLES)")
                continue
            if expected not in style_ids:
                fail(errors, "catalog", f"style {expected} missing for package file {TOKENS_DIR}/{css.name}")
                continue
            entry = next(s for s in styles if s.get("id") == expected)
            if entry.get("source") != f"{TOKENS_DIR}/{css.name}":
                fail(errors, f"style {expected}", f"source should be {TOKENS_DIR}/{css.name}, got {entry.get('source')}")
        for stem, expected in PACKAGE_STYLES.items():
            if expected in style_ids and not (package_dir / f"{stem}.css").exists():
                fail(errors, f"style {expected}", f"catalogue points at missing package file {TOKENS_DIR}/{stem}.css")

    guide_text = GUIDE.read_text(encoding="utf-8") if GUIDE.exists() else ""
    if not guide_text:
        fail(errors, "guide", f"missing {GUIDE.relative_to(ROOT)}")
    else:
        for style in styles:
            sid = style.get("id", "")
            if sid and f"`{sid}`" not in guide_text and sid not in guide_text:
                fail(errors, f"style {sid}", "not mentioned in docs/guides/styles-and-themes.md")
        for palette in palettes:
            pid = palette.get("id", "")
            name = palette.get("name", "")
            if pid and pid not in guide_text and (not name or name not in guide_text):
                fail(errors, f"palette {pid}", "not mentioned in docs/guides/styles-and-themes.md")

    if not GALLERY.exists():
        fail(errors, "gallery", "missing gallery/index.html (run scripts/build_gallery.py)")
    else:
        gallery_text = GALLERY.read_text(encoding="utf-8")
        for style in styles:
            sid = style.get("id", "")
            if sid and f'data-style-id="{sid}"' not in gallery_text:
                fail(errors, "gallery", f"style {sid} missing from gallery/index.html")
        for palette in palettes:
            pid = palette.get("id", "")
            if pid and f'data-palette-id="{pid}"' not in gallery_text:
                fail(errors, "gallery", f"palette {pid} missing from gallery/index.html")
        dev_theme_ids = list(catalog.get("themes", {}).get("ralvarez-dev", {}).get("editor", [])) + list(
            catalog.get("themes", {}).get("ralvarez-dev", {}).get("cinematic", [])
        )
        for theme_id in dev_theme_ids:
            if f'data-theme-id="{theme_id}"' not in gallery_text:
                fail(errors, "gallery", f"ralvarez.dev theme {theme_id} missing from gallery/index.html")

    for app in apps:
        aid = app.get("id", "?")
        repo_rel = app.get("repo", "")
        if not check_path(errors, base, f"app {aid}", repo_rel):
            continue
        repo = base / repo_rel
        for surface in app.get("surfaces", []):
            if surface not in surface_ids:
                fail(errors, f"app {aid}", f"unknown surface: {surface}")
                continue
            if surface == "site":
                ok = (repo / "site").is_dir() or (repo / "src").is_dir() or (repo / "index.html").exists()
                if not ok:
                    fail(errors, f"app {aid}", "site surface declared but no site/, src/ or index.html found")
            elif not (repo / surface).is_dir():
                fail(errors, f"app {aid}", f"{surface} surface declared but {surface}/ not found")
        for style in app.get("styles", []):
            if style not in style_ids and style != "own":
                fail(errors, f"app {aid}", f"unknown style: {style}")
        palette = app.get("palette")
        if palette not in (None, "own") and palette not in palette_ids:
            fail(errors, f"app {aid}", f"unknown palette: {palette}")
        for value, where in scan_data_styles(repo).items():
            if value not in style_ids:
                sample = sorted(where)[0]
                fail(errors, f"app {aid}", f'data-style="{value}" is not in the catalogue (e.g. {sample})')

    if errors:
        for line in errors:
            print(line)
        print(f"{len(errors)} problem(s)", file=sys.stderr)
        return 1

    print(
        f"ok: {len(styles)} styles, {len(palettes)} palettes, {len(apps)} apps, "
        f"{len(catalog.get('themes', {}))} theme sets"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
