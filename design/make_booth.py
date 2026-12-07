"""Generate the yellow telephone-booth typographic poster as an outlined SVG.

Usage: python3 make_booth.py <letters_font> <sign_font> <out.svg> [ROWS] [WIDTHxHEIGHT]

ROWS sets how the letters stack: rows split by "/", words by spaces.
Default "HA/NG/IN RE/SC/UE". Example: "HA/NG/IN".
Canvas defaults to 1200x1500.
The booth is scaled to fill the canvas height, whatever the row count.
"""
import sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

LETTER_FONT, SIGN_FONT, OUT = sys.argv[1:4]
ROWS = sys.argv[4] if len(sys.argv) > 4 else "HA/NG/IN RE/SC/UE"

# ---- design settings -------------------------------------------------------
W, H = map(int, (sys.argv[5] if len(sys.argv) > 5 else "1200x1500").split("x"))
BG = "#463B52"            # muted aubergine, like the reference
YELLOW = "#F7C51E"        # booth / letters
YELLOW_LIGHT = "#FFD951"  # roof dome
YELLOW_DARK = "#DCA70C"   # roof ledge / shading
EMBLEM = "#B5740A"        # emblem in the dome
PANEL = "#FFFBEA"         # sign panel
INK = "#1E1A22"           # sign text

FILL = 0.82                    # booth height as a share of canvas height
SIGN_TEXT = "HOTLINE"

BLOCK_W = 350                  # width of the letter stack
ROW_H = 150
ROW_GAP = 6
COL_GAP = 4
WORD_GAP = 30                  # space for the divider bar between words
CX = W / 2


def load(path):
    f = TTFont(path)
    return f, f.getGlyphSet(), f.getBestCmap()


def glyph_aspect(font, ch):
    f, gs, cmap = font
    bp = BoundsPen(gs)
    gs[cmap[ord(ch)]].draw(bp)
    xmin, ymin, xmax, ymax = bp.bounds
    return (xmax - xmin) / (ymax - ymin)


def glyph_path(font, ch, x, y, w, h):
    """Outline of glyph `ch`, stretched to fill the box (x, y, w, h)."""
    f, gs, cmap = font
    g = gs[cmap[ord(ch)]]
    bp = BoundsPen(gs)
    g.draw(bp)
    xmin, ymin, xmax, ymax = bp.bounds
    sx, sy = w / (xmax - xmin), h / (ymax - ymin)
    sp = SVGPathPen(gs)
    g.draw(TransformPen(sp, (sx, 0, 0, -sy, x - xmin * sx, y + ymax * sy)))
    return sp.getCommands()


def text_path(font, text, cx, cy, cap_h, tracking=0.06):
    """Uniformly scaled, centred line of text (cap height = cap_h)."""
    f, gs, cmap = font
    upm = f["head"].unitsPerEm
    cap = getattr(f["OS/2"], "sCapHeight", 0) or upm * 0.7
    s = cap_h / cap
    hmtx = f["hmtx"]
    names = [cmap[ord(c)] for c in text]
    adv = [hmtx[n][0] * s for n in names]
    track = cap_h * tracking
    total = sum(adv) + track * (len(names) - 1)
    x = cx - total / 2
    base = cy + cap_h / 2
    out = []
    for n, a in zip(names, adv):
        sp = SVGPathPen(gs)
        gs[n].draw(TransformPen(sp, (s, 0, 0, -s, x, base)))
        out.append(sp.getCommands())
        x += a + track
    return " ".join(out), total


letters = load(LETTER_FONT)
sign = load(SIGN_FONT)

WORD_ROWS = [w.split("/") for w in ROWS.split()]
WORDS = ["".join(r) for r in WORD_ROWS]
rows = [r for w in WORD_ROWS for r in w]
rows_per_word = [len(w) for w in WORD_ROWS]
stack_h = len(rows) * ROW_H + (len(rows) - len(WORDS)) * ROW_GAP + (len(WORDS) - 1) * WORD_GAP

# vertical layout, top to bottom
DOME_H, LEDGE_H, ROOF_GAP = 95, 26, 14
SIGN_H, SIGN_GAP = 70, 16
BASE_GAP, BASE_H = 16, 28
total_h = DOME_H + LEDGE_H + ROOF_GAP + SIGN_H + SIGN_GAP + stack_h + BASE_GAP + BASE_H
top = 0
SCALE = H * FILL / total_h

x0 = CX - BLOCK_W / 2
roof_w = BLOCK_W + 30
dome_w = BLOCK_W - 10
y = top
parts = []

# roof dome (flattened arch) + ledge
dx0, dx1 = CX - dome_w / 2, CX + dome_w / 2
dome_bot = y + DOME_H
parts.append(
    f'<path fill="{YELLOW_LIGHT}" d="M{dx0:.1f},{dome_bot:.1f} L{dx0:.1f},{y + 38:.1f} '
    f'C{dx0 + 30:.1f},{y - 8:.1f} {dx1 - 30:.1f},{y - 8:.1f} {dx1:.1f},{y + 38:.1f} '
    f'L{dx1:.1f},{dome_bot:.1f} Z"/>')
# thin crest line on the arch
parts.append(
    f'<path fill="none" stroke="{YELLOW_DARK}" stroke-width="5" d="M{dx0 + 14:.1f},{y + 44:.1f} '
    f'C{dx0 + 44:.1f},{y + 6:.1f} {dx1 - 44:.1f},{y + 6:.1f} {dx1 - 14:.1f},{y + 44:.1f}"/>')
# emblem: rescue cross inside a ring
ex, ey = CX, y + 62
parts.append(f'<circle cx="{ex}" cy="{ey:.1f}" r="22" fill="none" stroke="{EMBLEM}" stroke-width="5"/>')
parts.append(f'<path fill="{EMBLEM}" d="M{ex - 5},{ey - 14:.1f} h10 v9 h9 v10 h-9 v9 h-10 v-9 h-9 v-10 h9 Z"/>')
y = dome_bot
parts.append(f'<rect x="{CX - roof_w / 2}" y="{y:.1f}" width="{roof_w}" height="{LEDGE_H}" rx="5" fill="{YELLOW_DARK}"/>')
y += LEDGE_H + ROOF_GAP

# sign: yellow frame + light panel + text
parts.append(f'<rect x="{x0}" y="{y:.1f}" width="{BLOCK_W}" height="{SIGN_H}" fill="{YELLOW}"/>')
pad_x, pad_y = 44, 14
parts.append(f'<rect x="{x0 + pad_x}" y="{y + pad_y:.1f}" width="{BLOCK_W - 2 * pad_x}" '
             f'height="{SIGN_H - 2 * pad_y}" fill="{PANEL}"/>')
d, _ = text_path(sign, SIGN_TEXT, CX, y + SIGN_H / 2, 24, tracking=0.12)
parts.append(f'<path fill="{INK}" d="{d}"/>')
y += SIGN_H + SIGN_GAP

# letter stack
letter_d = []
r = 0
for wi, n in enumerate(rows_per_word):
    for k in range(n):
        pair = rows[r]
        # widths proportional to each letter's natural shape, so narrow
        # letters (I) stay narrow and the pair still fills the block
        asp = [glyph_aspect(letters, ch) for ch in pair]
        avail = BLOCK_W - COL_GAP * (len(pair) - 1)
        cx_ = x0
        for ch, a in zip(pair, asp):
            w_ = avail * a / sum(asp)
            letter_d.append(glyph_path(letters, ch, cx_, y, w_, ROW_H))
            cx_ += w_ + COL_GAP
        y += ROW_H + (ROW_GAP if k < n - 1 else 0)
        r += 1
    if wi < len(WORDS) - 1:
        bar_h = 8
        parts.append(f'<rect x="{x0}" y="{y + (WORD_GAP - bar_h) / 2:.1f}" width="{BLOCK_W}" '
                     f'height="{bar_h}" fill="{YELLOW}"/>')
        y += WORD_GAP
parts.append(f'<path fill="{YELLOW}" d="{" ".join(letter_d)}"/>')

# base plinth
y += BASE_GAP
parts.append(f'<rect x="{CX - roof_w / 2}" y="{y:.1f}" width="{roof_w}" height="{BASE_H}" fill="{YELLOW}"/>')
parts.append(f'<rect x="{CX - roof_w / 2}" y="{y + BASE_H - 7:.1f}" width="{roof_w}" height="7" fill="{YELLOW_DARK}"/>')

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">\n'
       f'<title>{" ".join(WORDS)} telephone booth</title>\n'
       f'<rect width="{W}" height="{H}" fill="{BG}"/>\n'
       f'<g transform="translate({CX * (1 - SCALE):.2f} {(H - total_h * SCALE) / 2:.2f}) scale({SCALE:.4f})">\n'
       + "\n".join(parts) + "\n</g>\n</svg>\n")
open(OUT, "w").write(svg)
print("wrote", OUT, "rows", rows, "scale", round(SCALE, 3))
