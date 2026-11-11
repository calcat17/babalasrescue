"""Build an Illustrator-openable (PDF-based) .ai with live Century Gothic text in the bottle shape."""
import sys, ast, zlib
from fontTools.ttLib import TTFont
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen

OUT = sys.argv[1]; LINES = [l.strip().lower() for l in sys.argv[2:] if l.strip()]
P = ast.literal_eval(open(__import__("os").path.join(__import__("os").path.dirname(__file__), "bottle_profile.txt")).read()); HW = P["hw"]; ASPECT = P["aspect"]
# URW Gothic is metric-compatible with ITC Avant Garde, which Century Gothic was built to match.
BOLD = TTFont("/usr/share/fonts/opentype/urw-base35/URWGothic-Demi.otf")
BOOK = TTFont("/usr/share/fonts/opentype/urw-base35/URWGothic-Book.otf")

def tools(font):
    gs, cmap, hm = font.getGlyphSet(), font.getBestCmap(), font["hmtx"]
    def ink(text):
        bp = BoundsPen(gs); x = 0
        for ch in text:
            g = cmap.get(ord(ch))
            if g is None: continue
            gs[g].draw(TransformPen(bp, (1, 0, 0, 1, x, 0))); x += hm[g][0]
        return bp.bounds
    def adv(text): return sum(hm[cmap[ord(c)]][0] for c in text if ord(c) in cmap)
    def widths(): return [hm[cmap[c]][0] if c in cmap else 0 for c in range(32, 256) if True] 
    return ink, adv, cmap, hm
ink, adv, cmapB, hmB = tools(BOLD)
inkR, advR, cmapR, hmR = tools(BOOK)

def halfwidth(t):
    t = min(max(t, 0), 1) * (len(HW) - 1); i = int(t); f = t - i
    return HW[i] if i >= len(HW) - 1 else HW[i] * (1 - f) + HW[i + 1] * f
def minhw(t0, t1):
    n = max(2, int((t1 - t0) * (len(HW) - 1) * 2) + 2)
    return min(halfwidth(t0 + (t1 - t0) * i / n) for i in range(n + 1))

REF = ink("bdfhklgjpqy"); ASC, DESC = REF[3], -REF[1]; ROWH = ASC + DESC
W = 400.0; BH = W * ASPECT; PAD = 0.02; GAP0 = W * 0.012
def iw(t): b = ink(t); return b[2] - b[0]
def stack(asp, gap, k):
    rows = []; y = PAD * BH
    for a in asp:
        w = 2 * halfwidth(y / BH) * W * k
        for _ in range(40):
            h = a * w; w = 2 * minhw(y / BH, (y + h) / BH) * W * k
        h = a * w; rows.append((y, w, h)); y += h + gap
    return rows, y - gap
usable = BH * (1 - 2 * PAD)
def asp(rt): return [ROWH / iw(t) for t in rt]
def best_split(t):
    w = t.split(" ")
    if len(w) < 2: return None
    c = min(range(1, len(w)), key=lambda i: max(iw(" ".join(w[:i])), iw(" ".join(w[i:]))))
    return [" ".join(w[:c]), " ".join(w[c:])]
rt = list(LINES)
while stack(asp(rt), GAP0, 1)[1] < usable:
    c = [(iw(t), i) for i, t in enumerate(rt) if " " in t]
    if not c: break
    i = max(c)[1]; trial = rt[:i] + best_split(rt[i]) + rt[i+1:]
    if stack(asp(trial), GAP0, 1)[1] > usable * 1.04: break
    rt = trial
a = asp(rt)
if stack(a, GAP0, 1)[1] <= usable:
    lo, hi = GAP0, BH
    for _ in range(50):
        g = (lo + hi) / 2
        if stack(a, g, 1)[1] > usable: hi = g
        else: lo = g
    rows, k = stack(a, lo, 1)[0], 1
else:
    lo, hi = 0.2, 1
    for _ in range(50):
        k = (lo + hi) / 2
        if stack(a, GAP0, k)[1] > usable: hi = k
        else: lo = k
    rows, k = stack(a, GAP0, lo)[0], lo
print("rows:", rt, "k=%.3f" % k)

# ---------------------------------------------------------------- page layout (pt, y down for now)
PW, PH = 1080, 1920
X0 = (PW - W) / 2; Y0 = (PH - BH) / 2 - 110
YELLOW = (0.988, 0.933, 0.333); GREY = (0.369, 0.369, 0.369)

def esc(s):
    return s.encode("cp1252").replace(b"\\", b"\\\\").replace(b"(", b"\\(").replace(b")", b"\\)")

cs = []
cs.append(b"%% Background\n%.3f %.3f %.3f rg 0 0 %d %d re f\n" % (*GREY, PW, PH))
cs.append(b"%% Bottle text\n%.3f %.3f %.3f rg\n" % YELLOW)
for t, (y, w, h) in zip(rt, rows):
    b = ink(t); s = w / (b[2] - b[0])          # font units -> pt
    size = s * 1000
    x = X0 + W / 2 - w / 2 - b[0] * s
    base = Y0 + y + ASC * s
    cs.append(b"BT /F1 %.3f Tf %.3f %.3f Td (" % (size, x, PH - base) + esc(t) + b") Tj ET\n")

def centred(text, fontkey, size, adv_fn, baseline):
    x = PW / 2 - adv_fn(text) * size / 1000 / 2
    return b"BT /%s %.3f Tf %.3f %.3f Td (" % (fontkey.encode(), size, x, PH - baseline) + esc(text) + b") Tj ET\n"
cs.append(b"%% Title\n")
cs.append(centred("new year's resolutions", "F1", 60, adv, Y0 + BH + 110))
cs.append(centred("babalas rescue · 2027", "F2", 36, advR, Y0 + BH + 165))
content = zlib.compress(b"".join(cs))

def widths(cmap, hm):
    out = []
    for c in range(32, 256):
        ch = bytes([c]).decode("cp1252", errors="ignore")
        g = cmap.get(ord(ch)) if ch else None
        out.append(str(hm[g][0] if g else 0))
    return " ".join(out)

def fontobjs(name, cmap, hm, font, flags_bold):
    hhea = font["OS/2"]
    desc = (f"<< /Type /FontDescriptor /FontName /{name} /Flags 32 /FontBBox [-200 -250 1200 950] "
            f"/ItalicAngle 0 /Ascent {hhea.sTypoAscender} /Descent {hhea.sTypoDescender} "
            f"/CapHeight {getattr(hhea, 'sCapHeight', 740) or 740} /StemV {140 if flags_bold else 80} >>")
    fnt = (f"<< /Type /Font /Subtype /TrueType /BaseFont /{name} /FirstChar 32 /LastChar 255 "
           f"/Widths [{widths(cmap, hm)}] /Encoding /WinAnsiEncoding /FontDescriptor %d 0 R >>")
    return desc, fnt

d1, f1 = fontobjs("CenturyGothic-Bold", cmapB, hmB, BOLD, True)
d2, f2 = fontobjs("CenturyGothic", cmapR, hmR, BOOK, False)
objs = [
    b"<< /Type /Catalog /Pages 2 0 R >>",
    b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
    (f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {PW} {PH}] /ArtBox [0 0 {PW} {PH}] /TrimBox [0 0 {PW} {PH}] "
     f"/Resources << /Font << /F1 5 0 R /F2 7 0 R >> >> /Contents 4 0 R >>").encode(),
    b"<< /Length %d /Filter /FlateDecode >>\nstream\n" % len(content) + content + b"\nendstream",
    (f1 % 6).encode(), d1.encode(), (f2 % 8).encode(), d2.encode(),
    b"<< /Title (Babalas Rescue - New Year's Resolutions bottle) /Creator (Adobe Illustrator compatible) >>",
]
pdf = b"%PDF-1.5\n%\xe2\xe3\xcf\xd3\n"; offs = []
for i, o in enumerate(objs, 1):
    offs.append(len(pdf)); pdf += b"%d 0 obj\n" % i + o + b"\nendobj\n"
xref = len(pdf)
pdf += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objs) + 1) + b"".join(b"%010d 00000 n \n" % o for o in offs)
pdf += b"trailer\n<< /Size %d /Root 1 0 R /Info %d 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(objs) + 1, len(objs), xref)
open(OUT, "wb").write(pdf)
print("wrote", OUT, len(pdf), "bytes")
