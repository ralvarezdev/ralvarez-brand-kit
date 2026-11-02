# ralvarez-brand-kit — agent guide

Generated brand assets (avatars, favicons, lockups, symbols) for the ralvarez GitHub orgs and
the personal site ralvarez.dev. Nine orgs x three accent themes, all drawn from the same
geometry as `ralvarez-go`. See `README.md` for the asset catalogue and colour tokens. Out of
scope: application code, site implementation.

## Commands

- Build: none (assets are committed artifacts; there is no generator in this repo yet)
- Test: none
- Lint: none

## Layout

- `ralvarez-<org>/<theme>/<group>/`: assets for one org; themes `rose`, `sky`, `sky-lighter`; groups `avatar`, `favicon`, `lockup`, `symbol`.
- `ralvarez-dev-proposals/`: candidate marks A–F for ralvarez.dev (C "r dot" is the recommended one).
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

- Always: keep SVG and PNG variants in sync; use the colour tokens from `README.md`.
- Ask first: changing geometry, palette or theme accents; adding an org.
- Never: install rsk skills without asking.
