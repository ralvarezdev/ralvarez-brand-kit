---
adr: 1
status: accepted
date: 2026-12-29
project: brand-kit
---

# Brand kit as the style and theme catalogue

## Context

Brand assets (avatars, favicons, lockups, symbols) already live here, but styles, palettes and
themes are spread across `@ralvarez-ts/tokens`, `dev.ralva:compose` and each app's CSS. The same
copy-pasted landing token blocks and app-local layers (`hybrid`, paper palette) exist because
there is no single catalogue to name them or say where they live. Nothing in this repository
referenced the app styles, and no skill pointed at either.

## Options considered

- **Move all styles/tokens into the brand kit** — one repo to look at, but duplicates a published
  package (`@ralvarez-ts/tokens`), breaks npm consumers and fights the library ownership rule.
- **Catalogue and rules here, implementation stays in the libraries** — keeps the package as the
  source of truth, gives the estate one naming and status map, and keeps this repo asset/docs
  only. Slight risk of drift between catalogue and package.
- **Leave it in each repo** — no new work, but the misalignments stay invisible and skills keep
  guessing.

## Decision

This repository is the catalogue and naming hub for styles, palettes and themes. Implementation
stays in `libraries/ralvarez-ts/tokens`, `libraries/ralvarez-ts/ui`, `libraries/ralvarez-kt/compose`
and the apps' own role files. The hub consists of:

- `docs/guides/styles-and-themes.md` — canonical map and rules;
- `catalog/styles.json` — machine-readable registry of surfaces, styles, palettes, themes and apps;
- `docs/reviews/` — dated snapshots of the estate;
- this ADR and the brand assets already present.

## Consequences

- Easier: choosing a style/palette, spotting drift, and pointing agents/skills at one place.
- Harder: the catalogue must be updated when a layer, palette or app changes; a drift check is a
  follow-up backlog item.
- Revisit: promote `hybrid` and the paper palette into `@ralvarez-ts/tokens`, then update the
  guide and catalogue entries; Android palettes stay in Compose with catalogue links.
