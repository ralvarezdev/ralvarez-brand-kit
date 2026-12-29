# Changelog

Format after [Keep a Changelog](https://keepachangelog.com/), newest first. Reconstructed on 2026-11-05 from the git
history (10 commits, 2026-10-31 to 2026-11-02). No tag has been cut.

## [Unreleased]
### Added
- `scripts/build_gallery.py` and generated `gallery/index.html`: static contact sheet for style
  layers, app palettes, ralvarez.dev themes, brand assets, the app map and known drift.
- `catalog/styles.json`: mono-ink representative swatches; `scripts/check_catalog.py` now also
  verifies the gallery covers every catalogued style, palette and ralvarez.dev theme.
- `scripts/check_catalog.py`: stdlib drift check for the style/theme catalogue against the token
  package, the guide and the catalogued app repos.
- Style and theme hub: `docs/guides/styles-and-themes.md` (surfaces, styles, palettes, themes,
  app map, rules), `catalog/styles.json` (machine-readable registry), the 2026-12-29 inventory
  review and ADR 0001.
- The ralvarez-kt org brand assets (K monogram, shared Kotlin libraries).

## 2026-11-02
### Added
- Backlog: one file per item, with short titles and links fixed to the new layout.
### Changed
- `rsk`: docs-architect 1.1.0, rsk-guide 0.4.2; cache paths dropped from the lock.
- The rsk and rdk MCP servers are registered for Claude Code and OpenCode.

## 2026-11-01
### Added
- The ralvarez-edu org brand assets.
- The docs tree, with the generic org generator as a backlog item.

## 2026-10-31
### Added
- The initial brand kit (per-org sets such as `ralvarez-ai`, `ralvarez-apps`: `rose`, `sky`, `sky-lighter`).
### Changed
- Linked rsk skills in `.claude` are no longer tracked.
