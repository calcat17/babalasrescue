"""Generate the yellow telephone-booth typographic poster as an outlined SVG.

Usage: python3 make_booth.py <letters_font> <sign_font> <out.svg> [ROWS] [WIDTHxHEIGHT]

ROWS sets how the letters stack: rows split by "/", words by spaces.
Default "HA/NG/IN RE/SC/UE". Example: "HA/NG/IN".
Canvas defaults to 1200x1500.
Set PARTS_DIR=<dir> to also save every element (roof, emblem, sign, each
letter, base, ...) as its own SVG on a transparent background, cropped to
the element and at the size it has on the poster.
The booth is scaled to fill the canvas height, whatever the row count.
"""
import os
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
parts = []          # every drawing command, in paint order
elements = {}       # name -> {"svg": [...], "box": [x0, y0, x1, y1]}


def add(name, svg, box):
    """Draw `svg` and record it under element `name` (box in design units)."""
    parts.append(svg)
    e = elements.setdefault(name, {"svg": [], "box": list(box)})
    e["svg"].append(svg)
    b = e["box"]
    e["box"] = [min(b[0], box[0]), min(b[1], box[1]), max(b[2], box[2]), max(b[3], box[3])]


# roof dome (flattened arch) + ledge
dx0, dx1 = CX - dome_w / 2, CX + dome_w / 2
dome_bot = y + DOME_H
add("roof",
    f'<path fill="{YELLOW_LIGHT}" d="M{dx0:.1f},{dome_bot:.1f} L{dx0:.1f},{y + 38:.1f} '
    f'C{dx0 + 30:.1f},{y - 8:.1f} {dx1 - 30:.1f},{y - 8:.1f} {dx1:.1f},{y + 38:.1f} '
    f'L{dx1:.1f},{dome_bot:.1f} Z"/>',
    (dx0, y + 3, dx1, dome_bot))
# thin crest line on the arch
add("roof",
    f'<path fill="none" stroke="{YELLOW_DARK}" stroke-width="5" d="M{dx0 + 14:.1f},{y + 44:.1f} '
    f'C{dx0 + 44:.1f},{y + 6:.1f} {dx1 - 44:.1f},{y + 6:.1f} {dx1 - 14:.1f},{y + 44:.1f}"/>',
    (dx0, y + 3, dx1, y + 47))
# emblem: rescue cross inside a ring
ex, ey = CX, y + 62
emb_box = (ex - 25, ey - 25, ex + 25, ey + 25)
add("emblem", f'<circle cx="{ex}" cy="{ey:.1f}" r="22" fill="none" stroke="{EMBLEM}" stroke-width="5"/>', emb_box)
add("emblem", f'<path fill="{EMBLEM}" d="M{ex - 5},{ey - 14:.1f} h10 v9 h9 v10 h-9 v9 h-10 v-9 h-9 v-10 h9 Z"/>', emb_box)
y = dome_bot
add("roof", f'<rect x="{CX - roof_w / 2}" y="{y:.1f}" width="{roof_w}" height="{LEDGE_H}" rx="5" fill="{YELLOW_DARK}"/>',
    (CX - roof_w / 2, y, CX + roof_w / 2, y + LEDGE_H))
y += LEDGE_H + ROOF_GAP

# sign: yellow frame + light panel + text
sign_box = (x0, y, x0 + BLOCK_W, y + SIGN_H)
add("sign", f'<rect x="{x0}" y="{y:.1f}" width="{BLOCK_W}" height="{SIGN_H}" fill="{YELLOW}"/>', sign_box)
pad_x, pad_y = 44, 14
add("sign", f'<rect x="{x0 + pad_x}" y="{y + pad_y:.1f}" width="{BLOCK_W - 2 * pad_x}" '
            f'height="{SIGN_H - 2 * pad_y}" fill="{PANEL}"/>', sign_box)
d, _ = text_path(sign, SIGN_TEXT, CX, y + SIGN_H / 2, 24, tracking=0.12)
add("sign", f'<path fill="{INK}" d="{d}"/>', sign_box)
y += SIGN_H + SIGN_GAP

# letter stack
r = 0
n_letter = 0
stack_top = y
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
            n_letter += 1
            add(f"letter-{n_letter}-{ch}",
                f'<path fill="{YELLOW}" d="{glyph_path(letters, ch, cx_, y, w_, ROW_H)}"/>',
                (cx_, y, cx_ + w_, y + ROW_H))
            cx_ += w_ + COL_GAP
        y += ROW_H + (ROW_GAP if k < n - 1 else 0)
        r += 1
    if wi < len(WORDS) - 1:
        bar_h = 8
        by = y + (WORD_GAP - bar_h) / 2
        add("divider", f'<rect x="{x0}" y="{by:.1f}" width="{BLOCK_W}" height="{bar_h}" fill="{YELLOW}"/>',
            (x0, by, x0 + BLOCK_W, by + bar_h))
        y += WORD_GAP
stack_box = (x0, stack_top, x0 + BLOCK_W, y)

# base plinth
y += BASE_GAP
base_box = (CX - roof_w / 2, y, CX + roof_w / 2, y + BASE_H)
add("base", f'<rect x="{CX - roof_w / 2}" y="{y:.1f}" width="{roof_w}" height="{BASE_H}" fill="{YELLOW}"/>', base_box)
add("base", f'<rect x="{CX - roof_w / 2}" y="{y + BASE_H - 7:.1f}" width="{roof_w}" height="7" fill="{YELLOW_DARK}"/>', base_box)

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">\n'
       f'<title>{" ".join(WORDS)} telephone booth</title>\n'
       f'<rect width="{W}" height="{H}" fill="{BG}"/>\n'
       f'<g transform="translate({CX * (1 - SCALE):.2f} {(H - total_h * SCALE) / 2:.2f}) scale({SCALE:.4f})">\n'
       + "\n".join(parts) + "\n</g>\n</svg>\n")
open(OUT, "w").write(svg)
print("wrote", OUT, "rows", rows, "scale", round(SCALE, 3))

# ---- separate elements ---------------------------------------------------
PARTS_DIR = os.environ.get("PARTS_DIR")
if PARTS_DIR:
    os.makedirs(PARTS_DIR, exist_ok=True)
    letter_names = [k for k in elements if k.startswith("letter-")]
    groups = dict(elements)
    groups["letters"] = {   # the whole word stack in one piece
        "svg": [x for k in letter_names + (["divider"] if "divider" in elements else [])
                for x in elements[k]["svg"]],
        "box": list(stack_box)}
    groups["booth"] = {"svg": parts, "box": [CX - roof_w / 2, top + 3, CX + roof_w / 2, y + BASE_H]}
    PAD = 2
    for name, e in groups.items():
        bx0, by0, bx1, by1 = e["box"]
        bx0, by0, bx1, by1 = bx0 - PAD, by0 - PAD, bx1 + PAD, by1 + PAD
        w, h = (bx1 - bx0) * SCALE, (by1 - by0) * SCALE
        doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{bx0:.2f} {by0:.2f} '
               f'{bx1 - bx0:.2f} {by1 - by0:.2f}" width="{w:.0f}" height="{h:.0f}">\n'
               f'<title>{name}</title>\n' + "\n".join(e["svg"]) + "\n</svg>\n")
        open(os.path.join(PARTS_DIR, f"{name}.svg"), "w").write(doc)
    print("elements:", ", ".join(groups))
