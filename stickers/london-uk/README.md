# Babalas Rescue+ London sticker pack (UK)

A die-cut sticker set in the travel-sticker style (boarding pass, passport stamp, luggage tags),
built in Babalas Rescue+ brand colours with London icons, for the UK launch.

![sticker sheet](export/babalas-london-sticker-sheet.png)

| File | What it is |
|---|---|
| `export/babalas-london-sticker-sheet.png` | Composed sheet, 4000×4000, for social posts and mock-ups |
| `export/individual/*.png` | Each sticker on its own with a white die-cut border and a transparent background (3× scale), ready for a sticker printer |

## The stickers

| File | Sticker |
|---|---|
| `boarding-pass` | JNB → LHR boarding pass. Passenger: the morning after · Seat: 1A near the loo · Arriving at: bounce back |
| `london-stamp` | Round passport stamp: "London • we won't leave you hangin'", the climber hanging off Big Ben |
| `hangin-at-big-ben` | The climber hanging off the Big Ben clock tower |
| `rescue-phone-box` | Phone box in Hangover Pink, "RESCUE+ · 24hr hangover line" |
| `night-bus` | Yellow double-decker on route N2AM, home via the kebab shop |
| `proper-brew` | Cup of tea with a "+" tea bag |
| `union-heart` | Union flag heart in brand blue, yellow and white |
| `rain-cloud` | "it's raining. you're hangin'." |
| `ticket-sofa`, `ticket-noon` | Luggage tags: LHR → SOFA, GATE 2 · NOON |
| `mind-the-hangover` | Platform-style sign |
| `babalas-logo` | Yellow-on-blue logo sticker |
| `rescue-can` | The 300 ml can |

## Editing

All artwork is vector SVG written by `build.py` (colours, copy and layout are at the top of each function).

```
python3 build.py   # writes sheet.html and singles.html
node render.js     # exports the PNGs (needs Playwright)
```

Brand rules followed: yellow on blue only for the logo and large type, small text in Night `#0B2A40`,
pink used as an accent only, and logo files used as artwork rather than retyped. The boarding pass carries "18+ · We support responsible drinking".

Notes: the barcodes are decorative and won't scan. The phone box is pink because the brand has no red.
For print, check the brand guide's open item on CMYK/Pantone values with the client first; these PNGs are RGB.
Fonts: Jost and Montserrat (OFL), see `assets/fonts/LICENSE`.
