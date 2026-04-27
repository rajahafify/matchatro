# Image Analysis & Asset Breakdown

This document extracts production-ready game assets from the provided screenshot of a dark-fantasy match-RPG battle scene.

## 1) Scene Summary
- **Genre/UI style:** dark fantasy, high-contrast, gem-match RPG combat.
- **Layout:** top enemy HUD, center character vignette + forecast panel, central 6x6 match grid, bottom player HUD/equipment/consumables/mastery/progression.
- **Color language:**
  - Red = attack/fire/health
  - Blue = ice/mana-like/defense values
  - Green = earth/nature
  - Pink = heal/life
  - Silver = shield/armor
  - Gold = special/crown/treasure

## 2) Asset Inventory (Game-Ready)

### A. Core Combat Board
1. **Board cell frame** (square tile border).
2. **Board background panel** (6x6 container).
3. **Token: Fire** (red orb + flame glyph).
4. **Token: Ice** (blue orb + snowflake glyph).
5. **Token: Nature** (green orb + crystal glyph).
6. **Token: Heart** (pink orb + heart glyph).
7. **Token: Shield** (silver orb + shield glyph).
8. **Token: Crown** (gold orb + crown glyph).
9. **Token selected ring** (gold glow ring overlay).
10. **Path line FX** (glowing connector line).
11. **Cursor/gauntlet pointer**.

### B. Enemy + Encounter HUD
12. **Enemy nameplate frame**.
13. **Enemy HP bar empty**.
14. **Enemy HP bar fill (red)**.
15. **Enemy portrait badge (skull token)**.
16. **Enemy level badge hex**.
17. **"Next Move" forecast panel frame**.
18. **Forecast sword icon**.
19. **Forecast shield icon**.
20. **Timer bar frame**.
21. **Timer bar fill (gold)**.
22. **Hourglass icon badge**.

### C. Combatants / Characters
23. **Enemy key art** (Dreadknight full-body).
24. **Enemy sword prop**.
25. **Enemy shield prop**.
26. **Dungeon hall backdrop**.
27. **Ambient torch flame FX**.

### D. Result / Combo / Score Strip
28. **Combo badge frame**.
29. **Result stat slot frame** (repeating panel).
30. **Per-element result icons** (reuse token glyphs).

### E. Player HUD
31. **Player HP bar frame**.
32. **Player HP fill**.
33. **Armor value panel**.
34. **Gold value panel**.
35. **Heart HUD icon**.
36. **Shield HUD icon**.
37. **Coin HUD icon**.

### F. Inventory / Equipment
38. **Equipment panel frame**.
39. **Inventory slot frame**.
40. **Sword item icon**.
41. **Round shield item icon**.
42. **Coin pouch item icon**.
43. **Ring item icon**.
44. **Magnifier item icon**.

### G. Consumables
45. **Consumables panel frame**.
46. **Scroll base icon**.
47. **Fire scroll icon**.
48. **Ice scroll icon**.
49. **Nature scroll icon**.
50. **Consumable count badge**.

### H. Mastery + Progression
51. **Mastery strip frame**.
52. **Mastery element icons (6)**.
53. **Mastery progress mini-bars**.
54. **Stage progress track**.
55. **Node dots (inactive/active)**.
56. **Dungeon portal icon**.
57. **Skull milestone icon**.
58. **Chest reward icon**.

### I. Utility / Global UI
59. **Settings cog button**.
60. **Generic dark-gold panel frame kit** (9-slice).
61. **Typography style tokens** (title, numeric, stat labels).

## 3) Recommended Export Spec
- **Format:** PNG for runtime sprites, SVG for source icons, WebP optional for UI atlases.
- **Power-of-two atlases:** 1024x1024 and 2048x2048.
- **Nominal icon size:** 128x128 for tokens, downscaled in-engine.
- **HUD glyphs:** 64x64 or 96x96.
- **9-slice frame parts:** corner 32 px, edge thickness 16 px (base scale).
- **Color space:** sRGB.
- **Naming:** `ui_<group>_<name>_<state>_<size>`.

## 4) Layering Order (Render)
1. Backdrop
2. Character art + environmental FX
3. Top HUD panels
4. Timer bar
5. Board container
6. Board tokens
7. Selection/path FX
8. Result strip
9. Player HUD + inventory strips
10. Foreground highlights

## 5) Animation Hooks
- Token idle pulse (1.5-2.0s loop).
- Token match pop (scale up + dissolve + particles).
- HP bar lerp + flash on damage.
- Forecast panel icon bounce when updated.
- Combo banner punch-in (overshoot easing).

