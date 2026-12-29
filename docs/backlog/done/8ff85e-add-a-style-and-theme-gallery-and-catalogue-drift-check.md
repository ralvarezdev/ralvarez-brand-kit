---
title: Add a style-and-theme gallery and catalogue drift check
priority: p3
section: brand-kit
topics:
    - brand-kit
    - design-system
---
`catalog/styles.json` and `docs/guides/styles-and-themes.md` are hand-maintained as of 2026-12-29. Add a small check that reads `@ralvarez-ts/tokens/src` (and the app-local `hybrid.css` / palette sources listed in the catalogue) and fails when a style layer, `data-style` value or palette is missing from the catalogue or stale in the guide. Later: a static contact-sheet page for the site, web app and Android surfaces rendered from the same registry.

Update 2026-12-29: the catalogue drift check shipped as `scripts/check_catalog.py` (paths, package layers, guide mentions, declared surfaces and `data-style` literals). The gallery is split out to brand-kit#34pdfk.
