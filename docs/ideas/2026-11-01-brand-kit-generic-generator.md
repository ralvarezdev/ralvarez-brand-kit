---
status: draft
project: brand-kit
date: 2026-11-01
related: [backlog/brand-kit.md]
---

# Generic org asset generator

The kit has nine orgs x three themes (about 108 files each) and no generator in the repo. Adding
`ralvarez-edu` took a one-off script that copied `ralvarez-ts` files and swapped the glyph. It
worked, but it is not reusable: the suffix, output folder and glyph path were hard-coded, and it
lived in `/tmp`. A generic generator would turn "add an org" or "change the geometry" into a
regeneration instead of hand work, and would make the AGENTS.md rule "never hand-edit one org's
files in isolation; regenerate the whole set" actually executable.

## Proposal

- One small definition per org: name, lockup suffix, nodash suffix, glyph SVG (the elements drawn
  on the 64-unit tile). `ralvarez-dev` is a special case (suffix `.dev`, nodash `dev`).
- One command regenerates one org or all orgs, all three themes, all groups
  (avatar, favicon, lockup, symbol), SVG and PNG, plus `favicon.ico`.
- Verification built in: rebuild the existing lockups and compare to the committed files, so a
  generator change that breaks an org fails visibly.
- Fonts (IBM Plex Sans SemiBold and Regular) fetched on demand, not committed.

## What the `ralvarez-edu` prototype established

The prototype is gone with `/tmp`; these are the parameters it recovered and verified against all
64 existing lockups (8 orgs x 8 variants, worst error 0.003 units).

- Wordmark: IBM Plex Sans, "ralvarez" in 600 and the suffix in 400, outlined, **no kerning**; the
  suffix starts at the advance of "ralvarez". Nodash variants drop the hyphen only.
- Horizontal lockup: height 148; symbol at `translate(36 36) scale(1.29) translate(-6 -2.5)`;
  font size 36, baseline y 83.396, text origin x 126.983; right margin about 36.
- Stacked lockup: height 302.8; symbol scale 2.24 at y 56, centred on the canvas; font size 40,
  baseline y 246.8, text origin x 56 (width = text advance + 2 x 56).
- Backgrounds and ink: on-dark `#0D1117` / `#F4F6F8`; on-light `#F4F6F8` / `#0E1726`; stacked
  on-white `#FFFFFF` / `#0E1726`.
- Themes: sky and sky-lighter are rose with only the accent colour swapped (checked across 240
  existing files).
- PNGs: avatar and symbol 1024; `favicon-N` is `favicon.svg` (viewBox `2 2 60 60`) at N px,
  transparent; `apple-touch-icon` (180), `icon-192`, `icon-512` are `symbol.svg` flattened on
  `#F4F6F8`; lockup PNGs are 2x the SVG size. Two existing lockup PNG heights are 1 px off from a
  clean 2x (rounding quirk in the originals).
- Glyph grammar the marks follow: glyph box roughly x 14.6-49, y 18.5-46.5 centred on the tile;
  straight lines, circular arcs and rounded rects only; one solid accent element.

## Open questions

- Language and tooling: Python with `fonttools` worked; should it follow the repo's task-runner
  and version-pinning conventions (see `.rsk/` skills) from the start?
- Where do org definitions live: one file per org, or a single manifest?
- Does the glyph stay as raw SVG markup, or get a small spec so the mono (mask) and on-dark
  (hairline) variants derive from it automatically?
- Reproduce the 1 px lockup PNG rounding quirk, or regenerate the originals cleanly?
- Replace the AGENTS.md lines "Build: none" and "no generator in this repo yet" once it lands.
