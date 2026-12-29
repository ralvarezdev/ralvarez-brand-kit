# ralvarez brand kit

Nine orgs x three accent themes. Every file is generated from the same geometry as `ralvarez-go`
(stroke 5.2, corner radius 2.6, round joins, butt terminals).

Orgs: ralvarez-go (reference), ralvarez-ai, ralvarez-ts, ralvarez-kt (shared Kotlin libraries; K monogram),
ralvarez-studio, ralvarez-apis, ralvarez-infra, ralvarez-apps,
ralvarez-edu (teaching material; open book, a paper page beside an accent page),
ralvarez-dev (personal site, ralvarez.dev; mark C "r dot", the recommended proposal)
Themes: rose (default, #FF7A9A), sky (#9CBBFF), sky-lighter (#C4D6FF)

Layout: `<org>/<theme>/<group>/<file>`

## avatar/
- avatar-light.svg/.png  1024x1024, paper background (#F4F6F8)
- avatar-dark.svg/.png   1024x1024, GitHub dark background (#0D1117)

## favicon/
- favicon.svg (tight crop), favicon-16/32/48.png, favicon.ico (16/32/48)
- apple-touch-icon.png (180), icon-192.png, icon-512.png (paper background)

## lockup/ (wordmark converted to outlines, IBM Plex Sans 600 + 400, no font needed)
- lockup-horizontal-on-dark / on-light  (symbol left, name right)
- lockup-stacked-on-dark / on-white     (symbol above name)
- lockup-horizontal-nodash-* and lockup-stacked-nodash-*: the same lockups with the hyphen
  removed (ralvarezapis). The weight change from 600 to 400 separates the two words. Test variant.
- ralvarez-dev is the exception: the default lockups read "ralvarez.dev" (with the dot), and the
  nodash lockups read "ralvarezdev" (the handle form).
- SVG plus PNG at 2x

## symbol/
- symbol           tile + glyph in full color, transparent background
- symbol-on-dark   same with a hairline outline so the navy tile separates from dark backgrounds
- symbol-mono-ink  single color #0E1726, glyph knocked out of the tile (transparent)
- symbol-mono-paper single color #F4F6F8, glyph knocked out of the tile (transparent)
- SVG plus 1024 PNG

## Styles and themes hub

This repository is also the catalogue for the estate's styles, palettes and themes; the code
lives in `@ralvarez-ts/tokens`, `@ralvarez-ts/ui`, `dev.ralva:compose` and each app.

- Guide and canonical names: `docs/guides/styles-and-themes.md`
- Machine-readable registry: `catalog/styles.json`
- Static contact sheet: `gallery/index.html` (regenerate with `python3 scripts/build_gallery.py`)
- Inventory review: `docs/reviews/2026-12-29-style-and-theme-inventory.md`
- Boundary decision: `docs/adr/0001-style-and-theme-hub.md`

## ralvarez-dev-proposals/
Six candidate marks for ralvarez.dev as loose 1024 symbols, per theme:
A explorer tree, B prompt, C r dot (recommended), D workspace panes, E slash dot, F r node.

## Colors
tile #0F2A5E | paper #F4F6F8 | ink #0E1726 | dark #0D1117 | white #FFFFFF
