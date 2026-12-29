# ralvarez-brand-kit — agent guide

Generated brand assets (avatars, favicons, lockups, symbols) for the ralvarez GitHub orgs and
the personal site ralvarez.dev. Nine orgs x three accent themes, all drawn from the same
geometry as `ralvarez-go`. See `README.md` for the asset catalogue and colour tokens. This repo is
also the catalogue (not the implementation) for estate styles, palettes and themes; see
`docs/guides/styles-and-themes.md` and `catalog/styles.json`. Out of scope: application code, site
implementation.

## Commands

- Build: none (assets are committed artifacts); regenerate the hub gallery with `python3 scripts/build_gallery.py`
- Test: none
- Lint: `python3 scripts/check_catalog.py` (catalogue vs tokens package, guides, gallery and app repos)

## Layout

- `ralvarez-<org>/<theme>/<group>/`: assets for one org; themes `rose`, `sky`, `sky-lighter`; groups `avatar`, `favicon`, `lockup`, `symbol`.
- `ralvarez-dev-proposals/`: candidate marks A–F for ralvarez.dev (C "r dot" is the recommended one).
- `catalog/styles.json`: registry of surfaces, styles, palettes, themes and apps; prose map in `docs/guides/styles-and-themes.md`.
- `scripts/check_catalog.py`: stdlib check that keeps the catalogue, guide, gallery and token package in step.
- `scripts/build_gallery.py`, `gallery/index.html`: generated static contact sheet for styles, palettes, themes, brand assets and the app map.
- `.rsk/`, `.claude/skills/`: rsk-managed skills (rsk-guide, docs-architect, repo-tooling-architect).

## Conventions

- Geometry is fixed: stroke 5.2, corner radius 2.6, round joins, butt terminals. Never hand-edit one org's files in isolation; regenerate the whole set.
- Lockup wordmarks are outlined (IBM Plex Sans 600 + 400); no font dependency in SVGs.
- ralvarez-dev lockups read "ralvarez.dev"; its nodash variants read "ralvarezdev".

## Documentation

- Structure and conventions: `docs/README.md`
- Pending work: `docs/backlog/` (one file per item in `pending/`, `active/`, `done/`; the project note is `docs/backlog/project.md`); loose ideas are items too
- New docs start from `docs/templates/` and carry frontmatter

## Boundaries

- Always: keep SVG and PNG variants in sync; use the colour tokens from `README.md`; keep `catalog/styles.json` and `docs/guides/styles-and-themes.md` in sync with any style/palette change.
- Ask first: changing geometry, palette or theme accents; adding an org.
- Never: install rsk skills without asking; put app implementation or app-specific CSS in this repo.
