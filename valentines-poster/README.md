# Babalas Rescue: Valentine's poster

`babalas-valentines-poster.png` / `.jpg`: 2400 × 3200 px (3:4).

- **Layout:** a mosaic of scene tiles in the style of "Live on the Coke side of life", with the Babalas Rescue bottle silhouette cut out of the centre. The silhouette is traced from the product shot.
- **Palette:** Babalas yellow `#FFF200`, cyan `#00B2EC`, hot pink `#FA3A9C`, royal blue `#1C5CC8` and cream `#FFF7D6`.
- **Type:** TeX Gyre Adventor, a free Avant Garde clone. The logo is the vector file from `Babalas logo.pdf`, recoloured cyan.
- **Illustrations** (`illustrations/`): generated with Recraft in the grainy textured-flat style of the villa and Shoprite artwork. Script: `source/gen2.py`.

## Re-render
```
cd source
python3 build.py      # writes poster.html (SVG): edit copy and positions in build.py
node render.js ../babalas-valentines-poster.png 1   # needs Playwright + Chromium
```
