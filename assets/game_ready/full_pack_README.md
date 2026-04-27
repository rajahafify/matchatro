# Full Asset Pack (61/61)

This directory contains a complete set of **61 game-ready placeholder assets** derived from the reference screenshot taxonomy.

## What is included
- One SVG file per required asset from the battle UI decomposition.
- Stable filename ordering for deterministic import:
  - `01_...svg` through `61_...svg`.
- A machine-readable manifest at:
  - `assets/game_ready/full_pack_manifest.json`

## Why placeholders
These files are implementation-ready stand-ins for engineering integration (atlasing, layout, state wiring, animation hooks) while final painted art is generated/replaced.

## Replacement workflow
1. Keep each asset filename and dimensions stable.
2. Replace SVG contents (or swap to PNG) with final art.
3. Update `format` in manifest if needed.
4. Rebuild atlas/import in engine.

## Note on image generation
No image-generation API/tool is available in this environment, so this pack provides complete deterministic placeholders and pipeline metadata for direct replacement by generated or hand-painted art.
