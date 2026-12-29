---
status: active
project: brand-kit
date: 2026-12-29
related: [adr/0001-style-and-theme-hub.md, reviews/2026-12-29-style-and-theme-inventory.md]
---

# Styles and themes hub

One place to answer: which style, palette and theme does a ralva surface use, where does it live,
and what is the canonical name? This repository is the catalogue; the code stays in
`@ralvarez-ts/tokens`, `@ralvarez-ts/ui`, `dev.ralva:compose` and each app. Machine-readable
mirror: `catalog/styles.json`; rendered contact sheet: `gallery/index.html` (regenerate with
`python3 scripts/build_gallery.py`).

## Choose a surface first

| Surface | Implementation | Default style | Tokens |
|---|---|---|---|
| Landing site (`site/`) | `@ralvarez-ts/ui-landing` + `@ralvarez-ts/tokens` | `sharp` + `landing` (per-app palette) | package + landing layer |
| Web app / console (`web/`) | `@ralvarez-ts/ui-*` + `@ralvarez-ts/tokens` | `sharp` (ralvafi: `hybrid`) | package + roles layer |
| Android (`android/`) | `dev.ralva:compose` (Material 3) | Touch components | Compose tokens |

## Style layer (`data-style`)

Set on `<html>`; one value at a time. Applies to web/site, not Android.

| Style | What it is | Source | Status |
|---|---|---|---|
| default | Neutral teal, 6 px card radius, dense 11–12 px labels, dark first | `ralvarez-ts/tokens/src/tokens.css` | shipped |
| `soft` | Rounder (8/10/16), pill chips, sans figures, 15 px body, labels ≥ 12 px | `ralvarez-ts/tokens/src/soft.css` | shipped |
| `sharp` | Square, flat, hairline; ink primary and focus ring; 15 px body | `ralvarez-ts/tokens/src/sharp.css` | shipped |
| `hybrid` | "Soft Paper Console": 4/6/8 radii + 20 px sheet, 36/30 px controls, 44 px coarse targets, ink focus, paper palette | `ralvafi/web/src/styles/hybrid.css` | app-local; proposed for package (`tokens#94nxvq`) |
| `landing` | Layout, spacing, specular and motion layer layered after a style; not a `data-style` value | `ralvarez-ts/tokens/src/landing.css` | shipped layer |
| `roles` | Semantic aliases components read; not a style | `ralvarez-ts/tokens/src/roles.css` | shipped layer |
| Touch | Compose `TouchTypography`/`TouchDimens`/`TouchMotion`/`Touch*` components, reduced motion and large-font helpers | `ralvarez-kt/compose` | shipped for Android |

Historical names in old docs/mockups: `calm` (console baseline), `today` (calm + console layer),
`clean` (square proposal that became `sharp`). Do not use them for new work.

## Palette

| Palette | Character | Used by | Source of truth |
|---|---|---|---|
| Package neutral | Cyan/teal accent on a neutral ladder | `ralvadocket`, fallback for all sites | `ralvarez-ts/tokens/src/tokens.css` |
| Ink & Paper | Warm paper, ink action, teal data, money green/red/amber | `ralvafi` site, web, Android | `ralvafi/web/src/styles/finance-tokens.css`, `hybrid.css`, `ralvafi/site/src/styles/tokens.css` |
| Magnesio | Olive/near-black with acid-lime accent; muscle-group hues | `ralvagym` site, web, Android | `ralvagym/site/src/styles/tokens.css`, `android/core/designsystem/.../Theme.kt` |
| Mono ink | Monochrome ink on paper, colour only for status | `ralvapass` site | `ralvapass/site/src/styles/tokens.css` |
| Sharp ink | Zinc surfaces, ink primary, colour only for status | `ralvasend` site/web, `identity` site, `ralvadocket` default | `ralvasend/web/src/theme/tokens/palette.css`, `ralvasend/site/src/styles/tokens.css` |
| Stategrid | Deep pine ink with emerald signal; warm paper light | `ralvabacklog` site | `ralvabacklog/site/src/styles/tokens.css` |
| Teal & Sand | Warm sand paper, deep teal, coral `--human` | `ralvaskills` site | `ralvaskills/site/src/styles/tokens.css` |
| Org accents | Brand-kit logo accents: rose `#FF7A9A`, sky `#9CBBFF`, sky-lighter `#C4D6FF` | generated org assets only | this repo |

Superseded: Cobalto (`ralvagym`, ADR 0002), Ember (`ralvaskills`, replaced by Teal & Sand).

## Theme axis (`data-theme`)

- Web/site: `light` and `dark`; the package is dark-first unless `data-theme="light"` is set.
  Apps that omit the attribute must keep their own light fallback (e.g. `ralvadocket` site).
- `ralvarez.dev` keeps its own contract and 10 themes under its own `data-theme` values:
  editor — Tokyo Night, Catppuccin Mocha, Nord, Dracula, Gruvbox Dark, Monochrome (default),
  Everforest Dark; cinematic — Blade Runner 2049, Synthwave, Cyberpunk 2077.
- `ralvarez.dev` also switches `data-font` between DM, IBM Plex, Inter, mono, Outfit and Space.
- Optional axes: `data-density="compact"` (ralvapass, ralvasend consoles) and `pointer: coarse`
  (touch target/radius rules in package and hybrid).

## App map

| App | Surfaces | Style | Palette |
|---|---|---|---|
| `ralvabacklog` | site | `sharp` + `landing` | Stategrid |
| `ralvarez.dev` | site | own | own 10 themes |
| `ralvaledger` | — | — | — (`brand/` only) |
| `ralvacommerce` | — | — | — (`brand/` only) |
| `ralvapass` | site, web | `sharp` (+ `data-density`) | Mono ink |
| `ralvasend` | site, web | `sharp` (+ `data-density`) | Sharp ink |
| `ralvafi` | site, web, android | `hybrid` (site declares it without the layer) | Ink & Paper |
| `ralvagym` | site, web, android | `sharp` (site restores radii); web private | Magnesio |
| `ralvaskills` | site | `sharp` + `landing` | Teal & Sand |
| `identity` (`libraries/ralvarez-go/identity`) | site | `sharp` + `landing` | Sharp ink |
| `ralvadocket` | site, web | `sharp` + `landing` / `roles` | Sharp ink default |

## Rules

1. Name the surface, style and palette before adding CSS. If a new look is needed, add or change a
   layer in `@ralvarez-ts/tokens` (or `dev.ralva:compose` for Android), then update this guide and
   `catalog/styles.json`.
2. Never copy a palette between `site/` and `web/`; import the package and keep only app-specific
   roles (money, brand mark) local.
3. Do not restore radii or override focus/border tokens ad hoc without a note saying which package
   gap it covers.
4. Brand marks for orgs are generated here; per-app marks still live in the app's `brand/` folder
   until promoted.
5. Check contrast against the resolved tokens, not the palette values; axe does not measure
   control borders or non-text pairs.
6. Every style/theme change ships with a check in the owning repo (tokens or contrast test) and a
   line in this repo's `CHANGELOG.md`.
7. Run `python3 scripts/check_catalog.py` after any style, palette, theme or app change; it
   verifies paths, package layers, guide mentions, declared surfaces and every `data-style`
   literal in the catalogued app repos.
