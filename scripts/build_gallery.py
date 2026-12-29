#!/usr/bin/env python3
"""Build gallery/index.html from catalog/styles.json.

Stdlib only. The page embeds the real token CSS from the sibling libraries, so
it is a static contact sheet that can be opened straight from disk. Re-run after
any catalogue, token, palette or brand-asset change.
"""

from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog/styles.json"
OUT = ROOT / "gallery/index.html"

PACKAGE_FILES = ["tokens.css", "soft.css", "sharp.css", "landing.css", "roles.css"]
HYBRID_SOURCE = "projects/ralvarez-apps/ralvafi/web/src/styles/hybrid.css"
DEV_THEMES_SOURCE = "projects/ralvarezdev/ralvarez.dev/src/styles/tokens.css"

PAGE_CSS = """
:root { color-scheme: dark; }
* { box-sizing: border-box; }
body {
  margin: 0;
  background: #0b0c0d;
  color: #d6d8da;
  font-family: "Inter", ui-sans-serif, system-ui, sans-serif;
  font-size: 14px;
  line-height: 1.5;
}
.g-page { max-width: 1200px; margin: 0 auto; padding: 32px 24px 64px; }
.g-header { margin-bottom: 32px; }
.g-header h1 { margin: 0 0 8px; font-size: 30px; letter-spacing: -0.02em; color: #f4f6f8; }
.g-header p { margin: 4px 0; color: #9aa0a6; }
.g-topnav { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 16px; }
.g-topnav a { color: #27b5d0; text-decoration: none; border: 1px solid #232527; border-radius: 999px; padding: 4px 10px; font-size: 12px; }
.g-section { margin-top: 40px; }
.g-section > h2 { font-size: 20px; margin: 0 0 4px; color: #f4f6f8; }
.g-section > p.g-lede { margin: 0 0 16px; color: #9aa0a6; }
.g-grid { display: grid; gap: 16px; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); }
.g-panel { background: #111317; border: 1px solid #232527; border-radius: 8px; padding: 16px; }
.g-panel h3 { margin: 0 0 2px; font-size: 15px; color: #f4f6f8; }
.g-panel .g-meta { margin: 0 0 12px; font-size: 12px; color: #868a90; word-break: break-word; }
.g-tag { display: inline-block; border: 1px solid #2c3034; border-radius: 999px; padding: 1px 8px; font-size: 11px; color: #9aa0a6; margin-right: 4px; }
.g-previews { display: grid; gap: 12px; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); }
.g-preview-label { font-size: 11px; color: #868a90; margin: 0 0 4px; text-transform: uppercase; letter-spacing: 0.06em; }
.demo {
  background: var(--color-bg);
  color: var(--color-text);
  font-family: var(--font-sans);
  border: 1px solid var(--color-border);
  border-radius: 6px;
  padding: 12px;
}
.g-row { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; }
.g-between { justify-content: space-between; }
.g-card { background: var(--color-card); border: 1px solid var(--color-card-border, var(--color-border)); border-radius: var(--radius-card); padding: 12px; margin: 10px 0; }
.g-title { font-weight: 600; font-size: var(--text-body, 14px); color: var(--color-text); }
.g-muted { color: var(--color-muted); font-size: var(--text-2xs, 12px); }
.g-chip { display: inline-flex; align-items: center; height: var(--chip-h, 22px); padding: 0 8px; border-radius: var(--radius-chip); background: var(--color-accent-tint); color: var(--color-accent-text); font-size: 11px; }
.g-btn { display: inline-flex; align-items: center; height: 32px; padding: 0 12px; border: 1px solid var(--color-primary); border-radius: var(--radius-control); background: var(--color-primary); color: var(--color-on-primary); font: inherit; font-size: 12px; }
.g-btn-ghost { background: transparent; color: var(--color-text); border-color: var(--color-border-strong); }
.g-btn-focus { outline: 2px solid var(--color-focus); outline-offset: 2px; }
.g-input { height: 32px; padding: 0 8px; border: 1px solid var(--color-border-strong); border-radius: var(--radius-control); background: var(--color-field); color: var(--color-text); font: inherit; font-size: 12px; }
.g-bar { height: 6px; border-radius: var(--radius-sm); background: var(--color-accent); margin: 10px 0 2px; }
.g-status { font-size: 11px; }
.g-ok { color: var(--color-success-text); }
.g-warn { color: var(--color-warning-text); }
.g-danger { color: var(--color-danger-text); }
.g-swatches { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 8px; }
.g-swatch { display: flex; align-items: center; gap: 6px; font-size: 11px; color: #9aa0a6; border: 1px solid #232527; border-radius: 4px; padding: 3px 6px; background: #0b0c0d; }
.g-swatch i { display: inline-block; width: 16px; height: 16px; border-radius: 3px; border: 1px solid #2c3034; }
.g-orgs { display: grid; gap: 8px; }
.g-org { display: flex; flex-wrap: wrap; align-items: center; gap: 12px; padding: 8px 10px; border: 1px solid #232527; border-radius: 6px; background: #0e1013; }
.g-org code { width: 150px; color: #d6d8da; }
.g-org img { display: block; border-radius: 6px; }
.g-org small { color: #868a90; }
table.g-table { width: 100%; border-collapse: collapse; font-size: 12px; }
.g-table th, .g-table td { text-align: left; padding: 6px 8px; border-bottom: 1px solid #1f2225; vertical-align: top; }
.g-table th { color: #9aa0a6; font-weight: 600; }
.g-table td { color: #c7cace; }
.g-list { margin: 8px 0 0; padding-left: 18px; color: #c7cace; font-size: 13px; }
.g-list li { margin-bottom: 4px; }
.g-footer { margin-top: 48px; padding-top: 16px; border-top: 1px solid #232527; color: #868a90; font-size: 12px; }
.g-notes { color: #9aa0a6; font-size: 12px; margin: 0 0 12px; }
"""


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def scope_css(css: str) -> str:
    """Make :root/html rules apply to a .demo element instead of the document."""
    css = css.replace("@theme static {", ".demo {").replace("@theme {", ".demo {")
    css = css.replace(":root", ".demo")
    css = re.sub(r"(?<![\w.-])html(?=[\[{])", ".demo", css)
    return css


def load_token_css(base: Path) -> tuple[str, list[str]]:
    notes: list[str] = []
    tokens_dir = base / "libraries/ralvarez-ts/tokens/src"
    chunks: list[str] = []
    for name in PACKAGE_FILES:
        path = tokens_dir / name
        if not path.exists():
            raise FileNotFoundError(f"missing token stylesheet: {path}")
        chunks.append(scope_css(path.read_text(encoding="utf-8")))
    hybrid = base / HYBRID_SOURCE
    if hybrid.exists():
        chunks.append(scope_css(hybrid.read_text(encoding="utf-8")))
    else:
        notes.append(f"hybrid.css not found at {HYBRID_SOURCE}; hybrid preview omitted")
    return "\n".join(chunks), notes


def sample_markup() -> str:
    return (
        '<div class="g-row g-between"><span class="g-title">Ralva</span>'
        '<span class="g-chip">Active</span></div>'
        '<div class="g-card"><div class="g-title">Card title</div>'
        '<div class="g-muted">Secondary text and labels</div>'
        '<div class="g-bar"></div>'
        '<div class="g-row" style="margin-top:10px">'
        '<button class="g-btn">Primary</button>'
        '<button class="g-btn g-btn-ghost">Ghost</button>'
        '<button class="g-btn g-btn-focus">Focus</button>'
        '<input class="g-input" value="Field" readonly>'
        "</div></div>"
        '<div class="g-row"><span class="g-status g-ok">OK</span>'
        '<span class="g-status g-warn">Warn</span>'
        '<span class="g-status g-danger">Danger</span></div>'
    )


def render_style_preview(style: dict, theme: str) -> str:
    style_id = style["id"]
    attr = "" if style_id == "default" else f' data-style="{esc(style_id)}"'
    demo = (
        f'<div class="demo"{attr} data-theme="{theme}">'
        f"{sample_markup()}</div>"
    )
    return (
        f'<div class="g-preview"><p class="g-preview-label">{esc(theme)}</p>'
        f"{demo}</div>"
    )


def render_style_card(style: dict) -> str:
    sid = style["id"]
    status = style.get("status", "")
    summary = style.get("summary", "")
    source = style.get("source", "")
    previewable = sid in {"default", "soft", "sharp", "hybrid"}
    body = ""
    if previewable:
        body = '<div class="g-previews">' + "".join(
            render_style_preview(style, theme) for theme in ("dark", "light")
        ) + "</div>"
    elif sid == "touch":
        body = '<p class="g-notes">Android Compose theme: TouchTypography, TouchDimens, TouchMotion, Touch* components, reduced motion and large-font helpers.</p>'
    elif sid in {"landing", "roles"}:
        tokens = "--measure: 1200px; --space-4: 16px; --ease-spring: ..." if sid == "landing" else "--surface-page, --text-strong, --action-fill, --radius-panel ..."
        body = (
            f'<div class="demo" data-theme="dark">'
            f'<div class="g-title">{esc(sid)} layer</div>'
            f'<p class="g-muted">{esc(tokens)}</p>'
            f'<div class="g-card"><div class="g-title">Sample card</div>'
            f'<div class="g-muted">Layer read by components on top of a style.</div>'
            f'<div class="g-bar"></div></div></div>'
        )
    return (
        f'<article class="g-panel" data-style-id="{esc(sid)}">'
        f'<h3>{esc(sid)}</h3>'
        f'<p class="g-meta"><span class="g-tag">{esc(status)}</span> {esc(summary)}<br>'
        f"<code>{esc(source)}</code></p>{body}</article>"
    )


def render_palette_card(palette: dict) -> str:
    pid = palette["id"]
    parts: list[str] = []
    for theme in ("dark", "light"):
        colors = palette.get(theme)
        if not colors:
            continue
        chips = "".join(
            f'<span class="g-swatch"><i style="background:{esc(value)}"></i>'
            f"{esc(key)} {esc(value)}</span>"
            for key, value in colors.items()
        )
        parts.append(
            f'<p class="g-preview-label">{esc(theme)}</p>'
            f'<div class="g-swatches">{chips}</div>'
        )
    body = "".join(parts) or '<p class="g-notes">No representative swatches in the catalogue; see source.</p>'
    return (
        f'<article class="g-panel" data-palette-id="{esc(pid)}">'
        f'<h3>{esc(palette.get("name", pid))}</h3>'
        f'<p class="g-meta"><span class="g-tag">{esc(palette.get("status", ""))}</span> '
        f'{esc(palette.get("summary", ""))}<br><code>{esc(palette.get("source", ""))}</code></p>'
        f"{body}</article>"
    )


def parse_dev_themes(path: Path) -> list[tuple[str, dict[str, str]]]:
    if not path.exists():
        return []
    text = path.read_text(encoding="utf-8")
    found: list[tuple[str, dict[str, str]]] = []
    for match in re.finditer(r'\[data-theme="([\w-]+)"\]\s*\{([^}]*)\}', text):
        theme_id, body = match.group(1), match.group(2)
        values: dict[str, str] = {}
        for var in re.finditer(r"--([\w-]+)\s*:\s*([^;]+);", body):
            values[var.group(1)] = var.group(2).strip()
        found.append((theme_id, values))
    return found


def render_dev_themes(catalog: dict, base: Path) -> str:
    defined = catalog.get("themes", {}).get("ralvarez-dev", {})
    ids = list(defined.get("editor", [])) + list(defined.get("cinematic", []))
    parsed = dict(parse_dev_themes(base / DEV_THEMES_SOURCE))
    cards = []
    for theme_id in ids:
        values = parsed.get(theme_id, {})
        bg = values.get("bg", "#111")
        fg = values.get("fg", "#eee")
        accent = values.get("accent", fg)
        accent2 = values.get("accent-2", accent)
        extra = "".join(
            f'<span class="g-swatch"><i style="background:{esc(values.get(k, fg))}"></i>{esc(k)}</span>'
            for k in ("accent", "accent-2", "accent-3", "success", "warn", "danger")
            if values.get(k)
        )
        cards.append(
            f'<article class="g-panel" data-theme-id="{esc(theme_id)}">'
            f'<h3>{esc(theme_id)}</h3>'
            f'<p class="g-meta"><code>{esc(theme_id)}</code></p>'
            f'<div style="background:{esc(bg)};color:{esc(fg)};border:1px solid {esc(accent)};'
            f'border-radius:6px;padding:12px">'
            f'<div style="font-weight:600">Aa Heading</div>'
            f'<div style="font-size:12px;opacity:.8">Body text sample</div>'
            f'<div style="height:4px;background:{esc(accent)};margin:8px 0;border-radius:2px"></div>'
            f'<span style="font-size:11px;color:{esc(accent2)}">accent / {esc(theme_id)}</span>'
            f"</div>"
            f'<div class="g-swatches">{extra}</div></article>'
        )
    if not cards:
        return '<p class="g-notes">No ralvarez-dev theme ids in the catalogue.</p>'
    return f'<div class="g-grid">{"".join(cards)}</div>'


def render_brand_assets(catalog: dict) -> str:
    accents = catalog.get("brandAccents", {})
    chips = "".join(
        f'<span class="g-swatch"><i style="background:{esc(accents[key])}"></i>'
        f"{esc(key)} {esc(accents[key])}</span>"
        for key in ("rose", "sky", "sky-lighter")
        if key in accents
    )
    rows = []
    for org in sorted(ROOT.glob("ralvarez-*")):
        if not org.is_dir() or org.name == "ralvarez-dev-proposals":
            continue
        if not (org / "rose").is_dir():
            continue
        symbols = []
        for theme in ("rose", "sky", "sky-lighter"):
            symbol = org / theme / "symbol/symbol.svg"
            if symbol.exists():
                rel = symbol.relative_to(ROOT)
                symbols.append(
                    f'<img src="../{esc(rel)}" width="40" height="40" alt="{esc(org.name)} {theme} symbol">'
                )
        avatars = []
        for mode in ("light", "dark"):
            avatar = org / "rose/avatar" / f"avatar-{mode}.svg"
            if avatar.exists():
                rel = avatar.relative_to(ROOT)
                avatars.append(
                    f'<img src="../{esc(rel)}" width="32" height="32" alt="{esc(org.name)} {mode} avatar">'
                )
        rows.append(
            f'<div class="g-org"><code>{esc(org.name)}</code>{symbols}'
            f'<span style="flex:1"></span>{avatars}</div>'
        )
    return (
        f'<div class="g-swatches" style="margin-bottom:12px">{chips}</div>'
        f'<div class="g-orgs">{"".join(rows)}</div>'
    )


def render_apps(catalog: dict) -> str:
    rows = []
    for app in catalog.get("apps", []):
        rows.append(
            "<tr>"
            f"<td><code>{esc(app.get('id', ''))}</code></td>"
            f"<td>{esc(', '.join(app.get('surfaces', [])) or '—')}</td>"
            f"<td>{esc(', '.join(app.get('styles', [])) or '—')}</td>"
            f"<td>{esc(app.get('palette') or '—')}</td>"
            f"<td>{esc(app.get('themeDefault') or '—')}</td>"
            f"<td>{esc(app.get('notes', ''))}</td>"
            "</tr>"
        )
    drift = "".join(f"<li>{esc(item)}</li>" for item in catalog.get("knownDrift", []))
    return (
        '<table class="g-table"><thead><tr>'
        "<th>App</th><th>Surfaces</th><th>Styles</th><th>Palette</th><th>Theme</th><th>Notes</th>"
        f"</tr></thead><tbody>{''.join(rows)}</tbody></table>"
        f'<h3 style="margin-top:24px">Known drift</h3><ul class="g-list">{drift}</ul>'
    )


def main() -> int:
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    base = Path(catalog.get("base", "")).expanduser()
    token_css, notices = load_token_css(base)

    styles = catalog.get("styles", [])
    palettes = catalog.get("palettes", [])
    style_cards = "".join(render_style_card(s) for s in styles)
    palette_cards = "".join(render_palette_card(p) for p in palettes)
    dev_themes = render_dev_themes(catalog, base)
    brand_assets = render_brand_assets(catalog)
    apps = render_apps(catalog)

    notes_html = ""
    if notices:
        notes_html = '<p class="g-notes">' + "; ".join(esc(n) for n in notices) + "</p>"

    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ralvarez styles and themes hub</title>
<style>
{PAGE_CSS}
{token_css}
</style>
</head>
<body>
<main class="g-page">
<header class="g-header">
<h1>ralvarez styles and themes hub</h1>
<p>Static contact sheet generated from <code>catalog/styles.json</code> (updated {esc(catalog.get("updated", ""))}).</p>
<p>Code lives in <code>@ralvarez-ts/tokens</code>, <code>@ralvarez-ts/ui</code> and <code>dev.ralva:compose</code>; this page is the catalogue preview.</p>
<nav class="g-topnav">
<a href="#styles">Styles</a><a href="#palettes">Palettes</a><a href="#dev-themes">ralvarez.dev themes</a>
<a href="#brand">Brand assets</a><a href="#apps">Apps</a>
</nav>
</header>

<section class="g-section" id="styles">
<h2>Style layers</h2>
<p class="g-lede">Each preview is rendered with the live token CSS in dark and light. <code>data-style</code> switches the layer.</p>
{notes_html}
<div class="g-grid">{style_cards}</div>
</section>

<section class="g-section" id="palettes">
<h2>Palettes</h2>
<p class="g-lede">Representative swatches from the catalogue; app palettes layer on the package tokens.</p>
<div class="g-grid">{palette_cards}</div>
</section>

<section class="g-section" id="dev-themes">
<h2>ralvarez.dev themes</h2>
<p class="g-lede">Ten themes under <code>data-theme</code> (7 editor + 3 cinematic), plus <code>data-font</code> pairings: {esc(", ".join(catalog.get("themes", {}).get("ralvarez-dev", {}).get("fonts", [])))}.</p>
{dev_themes}
</section>

<section class="g-section" id="brand">
<h2>Brand assets</h2>
<p class="g-lede">Org symbols across the three logo accents and rose avatars; org accents are for generated assets, not app UI tokens.</p>
{brand_assets}
</section>

<section class="g-section" id="apps">
<h2>Apps and drift</h2>
<p class="g-lede">Current surface/style/palette map from the catalogue.</p>
{apps}
</section>

<footer class="g-footer">
Regenerate: <code>python3 scripts/build_gallery.py</code>. Check: <code>python3 scripts/check_catalog.py</code>.
</footer>
</main>
</body>
</html>
"""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(doc, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({len(doc)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
