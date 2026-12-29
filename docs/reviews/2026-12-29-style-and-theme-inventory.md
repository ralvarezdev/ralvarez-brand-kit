---
status: done
project: brand-kit
date: 2026-12-29
related: [guides/styles-and-themes.md, adr/0001-style-and-theme-hub.md]
---

# Style and theme inventory across the ralva apps

Snapshot of how styles, palettes and themes are implemented across the ralva projects and shared
libraries, taken 2026-12-29. Read-only pass (no builds or tests); every finding below names the
path it came from. Paths are relative to `~/Dev/active`.

## What was checked

- Apps: `ralvabacklog`, `ralvarez.dev`, `ralvaledger`, `ralvacommerce`, `ralvapass`, `ralvasend`,
  `ralvafi`, `ralvagym`, `ralvaskills`, `identity` (`libraries/ralvarez-go/identity`), `ralvadocket`.
- Shared implementation: `libraries/ralvarez-ts/tokens`, `libraries/ralvarez-ts/ui`,
  `libraries/ralvarez-kt/compose`.
- Surfaces: landing site (`site/`), web app/console (`web/`), Android (`android/`).

## Findings

- **Info — the shared style layers are only two of five in use.** `@ralvarez-ts/tokens` ships
  `soft` and `sharp` (`libraries/ralvarez-ts/tokens/src/soft.css`, `sharp.css`) plus neutral
  `tokens.css`, `landing.css` and `roles.css`. `hybrid` exists only in
  `ralvarez-apps/ralvafi/web/src/styles/hybrid.css`; "Touch" is a separate Compose vocabulary in
  `libraries/ralvarez-kt/compose`; `ralvarez.dev` has its own theme contract.
- **High — `hybrid` is not in the package but is declared as a style.**
  `ralvarez-apps/ralvafi/web/index.html:2` and `ralvafi/site/index.html:2` set
  `data-style="hybrid"`. The package has no `hybrid.css`; `ralvafi/site/src/styles/tokens.css`
  imports only `tokens.css` + `landing.css`, so the attribute is inert on the site. Tracked
  upstream in `tokens#94nxvq` and `ui#mfbd0x`.
- **High — dark `sharp` control boundary fails 3:1 on raised surfaces.** Base
  `libraries/ralvarez-ts/tokens/src/tokens.css` sets `--color-border-strong: #5c6065`; `sharp.css`
  does not override it, and `ralvarez-apps/ralvadocket/web/src/styles/overrides.css:4-12` raises
  it to `#6a6f75` locally because it is 2.73:1 on card. `ralvagym` tracks a gate for this
  (`b2k94p`).
- **Medium — landing pages override `sharp` geometry to be readable as pages.**
  `ralvagym/site/src/styles/tokens.css` restores 4/3/2 px radii on top of `sharp`;
  `ralvaskills/site/src/styles/tokens.css` restores 4/6 px. That is a package gap (a landing
  variant), not an app quirk.
- **Medium — `ralvagym` web uses a private 41 KB token sheet.** `ralvagym/web/src/styles/app.css`
  imports package `tokens.css` and `ui-core/styles.css`, then its own `tokens.css`; no
  `sharp.css`. The app's own backlog item `cya9x0` covers the move.
- **Medium — `ralvarez.dev` is a parallel design system.** `ralvarez.dev/src/styles/tokens.css`
  has its own 13-role contract with 10 `data-theme` palettes and `data-font` pairings (DM, IBM,
  Inter, mono, Outfit, Space); it does not depend on `@ralvarez-ts/tokens`.
- **Medium — landing token scaffolds are copy-pasted.** `ralvabacklog/site/src/styles/tokens.css`
  and `libraries/ralvarez-go/identity/site/src/styles/tokens.css` share the same duration,
  scrollbar and code-token blocks; several sites also copy the same two font files into
  `public/fonts/`. `ui-landing` exists (`@ralvarez-ts/ui-landing`) but is not yet the shared
  chrome/token entry for all of them.
- **Medium — brand kit and app styles are disconnected.** Org accents `#FF7A9A` / `#9CBBFF` /
  `#C4D6FF` appear in no app token sheet; app palettes use cyan/teal or their own named palettes.
  Per-app marks live outside this repo: `ralvapass/brand/` (9 files), `ralvasend/brand/` (9),
  `ralvacommerce/brand/` (6), `ralvaledger/brand/` (2), and `public/favicon.*` in the rest.
- **Low — `ralvaledger` and `ralvacommerce` have no UI surface yet.** Only `brand/` assets;
  `ralvamedia`, `ralvarates` and `ralvacar` also have no brand dir. No style or theme to hub yet.
- **Low — theme defaults differ across sites.** `ralvabacklog`, `ralvagym`, `ralvapass`, `identity`
  set `data-theme="dark"`; `ralvafi`, `ralvasend`, `ralvadocket`, `ralvaskills` omit it and rely on
  CSS fallbacks (`ralvadocket/site/src/styles/palette.css:17-36` restores OS light itself).
- **Low — two sites are Spanish.** `<html lang="es">` in `ralvadocket/site/index.html` and
  `ralvagym/web/index.html`; the rest are English.
- **Low — story galleries cover the package, not the estate.** `ralvarez-ts/ui` Storybook
  switches `sharp`/`soft`/default; `ralvadocket/web/.storybook/preview.css` imports `soft.css`
  while production is `sharp`. No gallery shows `hybrid`, Ink & Paper, Magnesio, Mono ink,
  Stategrid or Teal & Sand.
- **Low — historical layer names remain.** `calm` selectors remain in
  `ralvafi/web/src/styles/main.css:151`; `ralvagym/web/src/styles/app.css` still calls the palette
  "calm". October/November mockup layers were named `calm`, `today`, `clean` and `landing`
  (`ralvapass/docs/designs/2026-11-03-clean-style-for-the-console.md`).

## Styles, palettes and themes found

- **Styles:** default (package base), `soft`, `sharp`, `hybrid` (local), `landing` layer,
  `roles` aliases, Compose **Touch**; historical `calm`/`today`/`clean`.
- **Palettes:** package neutral (cyan/teal), **Ink & Paper** (ralvafi), **Magnesio** (ralvagym;
  superseded **Cobalto**), **Mono ink** (ralvapass), **Sharp ink** (ralvasend, identity landing,
  ralvadocket default), **Stategrid** (ralvabacklog), **Teal & Sand** (ralvaskills; superseded
  **Ember**), and ralvarez.dev's own 10 themes.
- **Interesting things worth reusing:** ralvarez.dev's editor/cinematic theme picker and font
  pairings; ralvadocket's CSP-safe external `theme-init.js` pre-paint script; the
  `data-density="compact"` axis in ralvapass/ralvasend; `pointer: coarse` radius/target rules and
  ui-core `.touch-coarse` helpers; Compose `rememberReducedMotion` / `rememberLargeFont`;
  ralvaskills' semantic `--human` accent.

## Follow-ups

- Canonical map and rules: [styles and themes guide](../guides/styles-and-themes.md).
- Machine-readable registry: `catalog/styles.json`.
- Upstream token package: `tokens#94nxvq` (paper palette + hybrid layer), `ui#mfbd0x`
  (promote ralvafi candidates), `ralvagym#cya9x0` (web package CSS), `ralvagym#b2k94p`
  (control-border contrast gate), `ui#yt735d` (move theme-init to ui-core).
- Catalogue drift check: `scripts/check_catalog.py` (shipped 2026-12-29).
- Gallery: `gallery/index.html`, generated from the catalogue by `scripts/build_gallery.py`
  (shipped 2026-12-29).
