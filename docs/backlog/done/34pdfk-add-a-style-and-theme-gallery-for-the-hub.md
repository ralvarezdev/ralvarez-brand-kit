---
title: Add a style-and-theme gallery for the hub
priority: p3
section: brand-kit
topics:
    - design-system
    - brand-kit
---
The catalogue (`catalog/styles.json`) and drift check (`scripts/check_catalog.py`) exist; the hub has no visuals yet. Add a static contact-sheet/gallery page that renders the site, web and Android surfaces from the same registry: style layers (default, soft, sharp, hybrid, landing), app palettes and both themes, plus brand assets. Keep it docs-only (no app implementation). Done when the gallery can be regenerated from the catalogue and shows every catalogued style, palette and theme.

Update 2026-12-29: shipped `scripts/build_gallery.py` and generated `gallery/index.html` from `catalog/styles.json`: live token CSS previews for default/soft/sharp/hybrid dark+light, palette swatches, 10 ralvarez.dev themes, brand symbol/avatar grids, app map and known drift. `scripts/check_catalog.py` now fails when the gallery misses a catalogued style, palette or theme.
