# Subagent Production Plan

Use these specialized subagents in sequence to transform the screenshot-inspired style into implementation-ready assets.

## Subagent A — UI Decomposer
**Goal:** isolate frame systems, bars, badges, and panel variants.

**Deliverables:**
- 9-slice specs for all panel families.
- HUD component list with states: idle, hover, pressed, disabled.
- Pixel padding and anchor-point metadata.

## Subagent B — Iconography Artist
**Goal:** build clean, scalable icon set matching the screenshot taxonomy.

**Deliverables:**
- SVG masters for elemental and utility icons.
- PNG exports in 32/64/128.
- Monochrome fallback glyph set.

## Subagent C — Token Material Artist
**Goal:** create match-3 orb tokens with rim, core, caustic highlight, and symbol layer.

**Deliverables:**
- 6 elemental token families.
- Variants: normal, selected, matched, disabled.
- Normal-map optional pass for 2.5D lighting.

## Subagent D — FX/Animation Integrator
**Goal:** produce VFX overlays for matching path, combo pop, and hit feedback.

**Deliverables:**
- Additive glows and trail sprites.
- Sprite-sheet or frame strips for impacts.
- Animation timing table (ms + easing).

## Subagent E — Technical Artist / Packager
**Goal:** pack and validate assets for engine import.

**Deliverables:**
- Texture atlases + JSON manifest.
- Naming and folder convention checks.
- Import settings profile (compression, mipmaps, filter mode).

