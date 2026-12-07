# Hangin' Rescue+ London sticker pack (UK)

A die-cut sticker set in the travel-sticker style (boarding pass, passport stamp, luggage tags)
for **hangin' rescue+** in the UK, with London icons.

![sticker sheet](export/hangin-rescue-london-sticker-sheet.png)

| File | What it is |
|---|---|
| `export/hangin-rescue-london-sticker-sheet.png` | Composed sheet, 4000×4000, for social posts and mock-ups |
| `export/individual/*.png` | Each sticker on its own with a white die-cut border and a transparent background (3× scale), ready for a sticker printer |

## Brand source

Taken from the **Hangin Resue** folder on the shared drive. The Brand Guide folders there are empty, so the
brand was read off the finished designs (Father's Day, Monopoly, Big Ben, London Town, the December carousel):

- Colours: cyan `#00ACEF`, yellow `#FDEE11`, magenta `#F6009D`, white; black for small print.
- Wordmark: **hangin'** bold + **rescue+** light, lowercase, geometric sans (Futura / Century Gothic).
- Line: *we won't leave you hangin'*. Icon: the climber hanging off the cliff.
- Product: the yellow 13.4 g sachet, caffeine free (`assets/sachet-cutout.png` is cut out of the London Town artwork).

No logo file was in the folder, so the wordmark is set in Jost (open-licence Futura stand-in) to match the packs.
If you have the official logo file (AI/SVG/PNG), drop it in and it can replace the typed version.

## The stickers

| File | Sticker |
|---|---|
| `boarding-pass` | From last night to london, PUB → LDN. Passenger: the morning after · Seat: 1A near the loo · Arriving at: bounce back |
| `london-stamp` | Round stamp: "London • we won't leave you hangin'", the climber hanging off Big Ben |
| `hangin-at-big-ben` | The climber hanging off the Big Ben clock tower |
| `hangin-logo` | Climber + hangin' rescue+ + tagline |
| `hangin-sachet` | The sachet |
| `rescue-phone-box` | Magenta phone box, "RESCUE+ · 24hr hangover line" |
| `night-bus` | Yellow double-decker on route N2AM, home via the kebab shop |
| `proper-brew` | Cup of tea with a "+" tea bag |
| `union-heart` | Union flag heart in cyan, magenta and white |
| `rain-cloud` | "it's raining. you're hangin'." |
| `recovery-station` | London street sign: City of Hangin', Recovery Station, SW1 |
| `mind-the-hangover` | Platform-style sign |
| `ticket-sofa`, `ticket-noon` | Luggage tags: LHR → SOFA, GATE 2 · NOON |

## Editing

All artwork is vector SVG written by `build.py` (colours, copy and layout are at the top of each function).

```
python3 build.py   # writes sheet.html and singles.html
node render.js     # exports the PNGs (needs Playwright)
```

Barcodes are decorative and won't scan. PNGs are RGB: check print colours with the printer.
Fonts: Jost and Montserrat (OFL), see `assets/fonts/LICENSE`.
