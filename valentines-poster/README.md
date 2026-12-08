# Babalas Rescue: Valentine's poster

## v2: flowing composition (current) → `v2-flow/`

`v2-flow/babalas-valentines-poster-v2.png` / `.jpg`: 2400 × 3200 px (3:4).

- **Layout:** cut-out figures overlap across big sweeping shapes (waves, ribbons, discs) around the Babalas Rescue bottle silhouette, so the eye flows around the bottle like it does in the Coke reference. There are no flower props. The supporting elements are on-brand:
  - a rope tied around the bottle neck with a climber hanging off it ("we won't leave you hangin'")
  - a rescue-ring pool float
  - cocktails and shots
  - hearts, sparkles and music notes
- **Copy:** "this valentine's, / love hard. / party harder. / we won't leave you hangin'". The yellow logo sits on a blue wave band at the bottom.
- **Figures** (`v2-flow/illustrations/`): Recraft cut-outs in the grainy textured-flat style, with backgrounds removed.

Re-render:
```
cd v2-flow/source
python3 build2.py                                   # writes poster.html; edit copy/positions in build2.py
node render.js ../babalas-valentines-poster-v2.png 1  # needs Playwright + Chromium
```

## v1: tile mosaic

`babalas-valentines-poster.png` / `.jpg`, with its sources in `source/` and its tiles in `illustrations/`.

## Shared details
- **Palette:** Babalas yellow `#FFF200`, cyan `#00B2EC`, hot pink `#FA3A9C`, royal blue `#1C5CC8` and cream `#FFF7D6`.
- **Bottle:** the silhouette is traced from the product shot (`bottle_profile.json`).
- **Type:** TeX Gyre Adventor, a free Avant Garde clone. The logo is the vector file from `Babalas logo.pdf`.
- **Illustration generator:** `gen2.py` (Recraft, `digital_illustration` / `grain`).
