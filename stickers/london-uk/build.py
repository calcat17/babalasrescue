"""Builds the Babalas Rescue+ London sticker pack as HTML (vector SVG).

    python3 build.py   -> writes sheet.html (composed sticker sheet) and singles.html
    node render.js     -> exports PNGs to export/

Brand: Babalas Blue #2CACEF, Rescue Yellow #FDEA12, Hangover Pink #F6009D (accent),
Night #0B2A40 (small text), Deep Blue #0F5F8F. Headlines Jost 800 (Futura stand-in),
small copy Montserrat. Logo files are used as artwork, never retyped.
"""
import random
import re
from pathlib import Path

HERE = Path(__file__).parent
B, Y, P, N, D, W = "#2CACEF", "#FDEA12", "#F6009D", "#0B2A40", "#0F5F8F", "#FFFFFF"
PINK_SHADE = "#C9007F"

# ---------------------------------------------------------------- shared art
icon_svg = (HERE / "assets/logo/babalas-icon-blue.svg").read_text()
ICON_PATH = re.search(r'<path d="([^"]+)"', icon_svg).group(1)

# Climber only (cliff clipped away), in the icon's own units.
PERSON_CLIP = "120.15,35.5 171.62,35.5 171.62,224.6 85.55,224.6 85.55,141.74 105.05,93.98 118.69,56.94 120.15,49.14"

PLANE = "M21 16v-2l-8-5V3.5c0-.83-.67-1.5-1.5-1.5S10 2.67 10 3.5V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5l8 2.5z"

DEFS = f"""
<svg width="0" height="0" style="position:absolute" aria-hidden="true">
 <defs>
  <filter id="diecut" x="-20%" y="-20%" width="140%" height="140%" color-interpolation-filters="sRGB">
   <feMorphology in="SourceAlpha" operator="dilate" radius="11" result="d"/>
   <feGaussianBlur in="d" stdDeviation="3" result="b"/>
   <feComponentTransfer in="b" result="m"><feFuncA type="linear" slope="12" intercept="-5"/></feComponentTransfer>
   <feFlood flood-color="#FFFFFF"/>
   <feComposite in2="m" operator="in" result="outline"/>
   <feMerge><feMergeNode in="outline"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <clipPath id="personClip"><polygon points="{PERSON_CLIP}"/></clipPath>
  <symbol id="person" viewBox="95 35 72 147" overflow="visible">
   <path fill="currentColor" stroke="{Y}" stroke-width="2.6" paint-order="stroke" stroke-linejoin="round" clip-path="url(#personClip)" d="{ICON_PATH}"/>
  </symbol>
  <symbol id="plane" viewBox="0 0 24 24"><path fill="currentColor" d="{PLANE}"/></symbol>
  <symbol id="ukflag" viewBox="0 0 120 70">
   <clipPath id="ukc"><rect width="120" height="70"/></clipPath>
   <g clip-path="url(#ukc)">
    <rect width="120" height="70" fill="{B}"/>
    <path d="M0 0L120 70M120 0L0 70" stroke="{W}" stroke-width="14"/>
    <path d="M0 0L120 70M120 0L0 70" stroke="{Y}" stroke-width="5"/>
    <path d="M60 0V70M0 35H120" stroke="{W}" stroke-width="22"/>
    <path d="M60 0V70M0 35H120" stroke="{Y}" stroke-width="12"/>
   </g>
  </symbol>
 </defs>
</svg>
"""


def barcode(x, y, w, h, seed, color=N, vertical=False):
    """Decorative barcode: bars run across w (or down h when vertical)."""
    rnd = random.Random(seed)
    out, pos, span = [], 0.0, (h if vertical else w)
    while pos < span:
        t = rnd.choice([2, 2, 3, 4, 6, 8])
        gap = rnd.choice([2, 3, 4, 5])
        t = min(t, span - pos)
        if vertical:
            out.append(f'<rect x="{x}" y="{y + pos:.1f}" width="{w}" height="{t}"/>')
        else:
            out.append(f'<rect x="{x + pos:.1f}" y="{y}" width="{t}" height="{h}"/>')
        pos += t + gap
    return f'<g fill="{color}">{"".join(out)}</g>'


def sticker(sid, vw, vh, body):
    return (f'<svg class="sticker" id="{sid}" viewBox="0 0 {vw} {vh}" '
            f'xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">'
            f'<g filter="url(#diecut)">{body}</g></svg>')


# ---------------------------------------------------------------- stickers
def boarding_pass():
    lab = f'font-family="Montserrat" font-weight="700" font-size="12" letter-spacing="1.6" fill="{D}"'
    val = f'font-family="Jost" font-weight="700" font-size="21" fill="{N}"'
    body = f"""
    <clipPath id="bpClip"><rect x="20" y="20" width="900" height="400" rx="26"/></clipPath>
    <g clip-path="url(#bpClip)">
      <rect x="20" y="20" width="900" height="400" fill="{W}"/>
      <rect x="20" y="20" width="44" height="400" fill="{B}"/>
      <text transform="translate(48 220) rotate(-90)" text-anchor="middle" font-family="Jost" font-weight="800"
            font-size="17" letter-spacing="3" fill="{N}">BOARDING PASS · BR+ 001</text>
      {barcode(78, 44, 58, 352, 7, vertical=True)}
      <rect x="150" y="20" width="12" height="400" fill="{B}"/>
      <rect x="740" y="20" width="180" height="400" fill="{Y}"/>
    </g>
    <text x="186" y="74" {lab}>FROM JOHANNESBURG · TO</text>
    <text x="180" y="186" font-family="Jost" font-weight="800" font-size="118" letter-spacing="-1" fill="{N}">LONDON</text>
    <g transform="translate(186 214)">
      <rect width="92" height="46" rx="10" fill="{N}"/>
      <text x="46" y="32" text-anchor="middle" font-family="Jost" font-weight="800" font-size="26" fill="{Y}">JNB</text>
      <use href="#plane" x="104" y="5" width="40" height="40" transform="rotate(90 124 25)" style="color:{N}"/>
      <rect x="156" width="92" height="46" rx="10" fill="{N}"/>
      <text x="202" y="32" text-anchor="middle" font-family="Jost" font-weight="800" font-size="26" fill="{Y}">LHR</text>
      <use href="#ukflag" x="264" y="0" width="76" height="46" preserveAspectRatio="none"/>
      <rect x="264" y="0" width="76" height="46" fill="none" stroke="{N}" stroke-width="2"/>
      <rect x="356" width="176" height="46" rx="23" fill="{P}"/>
      <text x="444" y="29" text-anchor="middle" font-family="Jost" font-weight="800" font-size="14.5" letter-spacing=".6" fill="{W}">PRIORITY BREKKIE</text>
    </g>
    <text x="186" y="302" {lab}>PASSENGER</text><text x="186" y="327" {val}>THE MORNING AFTER</text>
    <text x="470" y="302" {lab}>SEAT</text><text x="470" y="327" {val}>1A · NEAR THE LOO</text>
    <text x="186" y="358" {lab}>BOARDING</text><text x="186" y="383" {val}>WHEN YOU CAN FACE IT</text>
    <text x="470" y="358" {lab}>LUGGAGE</text><text x="470" y="383" {val}>ONE BABALAS (HEAVY)</text>
    <text x="186" y="408" font-family="Montserrat" font-weight="600" font-size="10.5" letter-spacing="1" fill="{D}">18+ · WE SUPPORT RESPONSIBLE DRINKING</text>
    <line x1="740" y1="34" x2="740" y2="406" stroke="{N}" stroke-width="2.5" stroke-dasharray="8 7"/>
    <image href="assets/logo/babalas-logo-blue.svg" x="752" y="34" width="156" height="79"/>
    <text x="762" y="146" {lab.replace(D, N)}>ARRIVING AT</text>
    <text x="760" y="174" font-family="Jost" font-weight="800" font-size="24" fill="{N}">bounce back</text>
    <text x="762" y="208" {lab.replace(D, N)}>GATE</text>
    <g fill="{N}"><rect x="768" y="222" width="14" height="44" rx="3"/><rect x="753" y="237" width="44" height="14" rx="3"/></g>
    <text x="816" y="208" {lab.replace(D, N)}>FLIGHT</text>
    <text x="814" y="262" font-family="Jost" font-weight="800" font-size="34" fill="{N}">BR+1</text>
    {barcode(760, 288, 142, 84, 21)}
    <text x="831" y="396" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="12" letter-spacing="2.5" fill="{N}">5662BR+LDN</text>
    """
    return sticker("boarding-pass", 940, 440, body)


def big_ben(cx, cy, s, climber=True):
    slits = "".join(
        f'<rect x="{x}" y="{y}" width="4" height="22" rx="2"/>'
        for x in (-21, -8, 4, 17) for y in (86, 118, 150, 182, 214))
    ticks = "".join(
        f'<rect x="-1.5" y="-26" width="3" height="6" transform="rotate({a})"/>' for a in range(0, 360, 30))
    person = (f'<use href="#person" x="17" y="-19" width="72" height="147" style="color:{B}"/>'
              if climber else "")
    return f"""
    <g transform="translate({cx} {cy}) scale({s})">
      <g fill="{N}">
        <rect x="-32" y="70" width="64" height="240"/>
        <rect x="-46" y="66" width="92" height="9" rx="2"/>
        <rect x="-42" y="-18" width="84" height="88"/>
        <rect x="-47" y="-26" width="94" height="10" rx="2"/>
        <polygon points="-47,-26 -41,-26 -44,-52"/><polygon points="47,-26 41,-26 44,-52"/>
        <rect x="-36" y="-60" width="72" height="36"/>
        <polygon points="-41,-60 41,-60 24,-110 -24,-110"/>
        <rect x="-13" y="-130" width="26" height="22"/>
        <polygon points="-13,-130 13,-130 0,-188"/>
        <rect x="-1.5" y="-200" width="3" height="16"/>
      </g>
      <g fill="{Y}">{slits}
        <rect x="-24" y="-54" width="10" height="24" rx="5"/><rect x="-5" y="-54" width="10" height="24" rx="5"/><rect x="14" y="-54" width="10" height="24" rx="5"/>
        <rect x="-6" y="-125" width="4" height="12" rx="2"/><rect x="2" y="-125" width="4" height="12" rx="2"/>
      </g>
      <g transform="translate(0 26)">
        <circle r="32" fill="{Y}"/><circle r="28" fill="none" stroke="{N}" stroke-width="2"/>
        <g fill="{N}">{ticks}</g>
        <rect x="-2.5" y="-24" width="5" height="26" rx="2.5" fill="{N}"/>
        <rect x="-2.5" y="-16" width="5" height="18" rx="2.5" fill="{N}" transform="rotate(-30)"/>
        <circle r="4" fill="{N}"/>
      </g>
      {person}
    </g>"""


def stamp():
    body = f"""
    <circle cx="230" cy="230" r="210" fill="{W}"/>
    <circle cx="230" cy="230" r="200" fill="none" stroke="{D}" stroke-width="6"/>
    <circle cx="230" cy="230" r="141" fill="none" stroke="{D}" stroke-width="4"/>
    <path id="stampArc" d="M230,230 m-158,0 a158,158 0 1,1 316,0 a158,158 0 1,1 -316,0" fill="none"/>
    <text font-family="Jost" font-weight="800" font-size="31" fill="{D}">
      <textPath href="#stampArc" textLength="985" lengthAdjust="spacing">LONDON • WE WON'T LEAVE YOU HANGIN' • </textPath></text>
    <clipPath id="stampDisc"><circle cx="230" cy="230" r="136"/></clipPath>
    <g clip-path="url(#stampDisc)">
      <circle cx="230" cy="230" r="136" fill="{Y}"/>
      {big_ben(200, 258, 0.8)}
    </g>
    """
    return sticker("london-stamp", 460, 460, body)


def phone_box():
    panes = []
    for c in range(3):
        for r in range(6):
            panes.append(f'<rect x="{82 + c * 47:.0f}" y="{180 + r * 41:.0f}" width="40" height="34" rx="3"/>')
    body = f"""
    <rect x="28" y="516" width="244" height="26" rx="5" fill="{N}"/>
    <path d="M44 106 Q150 40 256 106 Z" fill="{P}"/>
    <rect x="36" y="100" width="228" height="24" rx="6" fill="{P}"/>
    <circle cx="150" cy="66" r="24" fill="{Y}"/>
    <g fill="{N}"><rect x="144" y="50" width="12" height="32" rx="3"/><rect x="134" y="60" width="32" height="12" rx="3"/></g>
    <rect x="44" y="122" width="212" height="398" fill="{P}"/>
    <rect x="44" y="122" width="22" height="398" fill="{PINK_SHADE}"/>
    <rect x="234" y="122" width="22" height="398" fill="{PINK_SHADE}"/>
    <rect x="70" y="130" width="160" height="38" rx="4" fill="{N}"/>
    <text x="150" y="158" text-anchor="middle" font-family="Jost" font-weight="800" font-size="27" letter-spacing="2" fill="{Y}">RESCUE+</text>
    <rect x="74" y="174" width="152" height="252" rx="4" fill="{PINK_SHADE}"/>
    <g fill="{W}">{"".join(panes)}</g>
    <rect x="214" y="290" width="7" height="36" rx="3.5" fill="{N}"/>
    <rect x="86" y="440" width="128" height="58" rx="6" fill="{N}"/>
    <text x="150" y="466" text-anchor="middle" font-family="Jost" font-weight="800" font-size="22" fill="{Y}">24HR</text>
    <text x="150" y="486" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="11" letter-spacing="1.2" fill="{W}">HANGOVER LINE</text>
    """
    return sticker("rescue-phone-box", 300, 562, body)


def bus():
    up = "".join(f'<rect x="{62 + i * 92}" y="66" width="80" height="62" rx="10"/>' for i in range(6))
    low = "".join(f'<rect x="{150 + i * 112}" y="222" width="100" height="58" rx="10"/>' for i in range(4))
    body = f"""
    <path d="M60 36 H578 Q612 36 612 70 V296 H28 V80 Q28 36 60 36 Z" fill="{Y}"/>
    <g fill="{B}">{up}{low}<rect x="48" y="214" width="78" height="82" rx="6"/></g>
    <g fill="{W}" opacity=".55">{"".join(f'<rect x="{70 + i * 92}" y="72" width="14" height="48" rx="7" transform="skewX(-12)"/>' for i in range(6))}</g>
    <rect x="86" y="214" width="3" height="82" fill="{Y}"/>
    <rect x="40" y="142" width="290" height="56" rx="8" fill="{N}"/>
    <text x="58" y="181" font-family="Jost" font-weight="800" font-size="32" fill="{Y}">N2AM</text>
    <text x="178" y="166" font-family="Montserrat" font-weight="700" font-size="11" letter-spacing=".8" fill="{W}">HOME VIA THE</text>
    <text x="178" y="184" font-family="Montserrat" font-weight="700" font-size="11" letter-spacing=".8" fill="{W}">KEBAB SHOP</text>
    <image href="assets/logo/babalas-wordmark-blue.svg" x="420" y="137" width="150" height="75"/>
    <rect x="28" y="288" width="584" height="16" fill="{N}"/>
    <g><circle cx="150" cy="304" r="38" fill="{N}"/><circle cx="150" cy="304" r="15" fill="{Y}"/>
       <circle cx="500" cy="304" r="38" fill="{N}"/><circle cx="500" cy="304" r="15" fill="{Y}"/></g>
    <circle cx="36" cy="262" r="7" fill="{W}"/>
    """
    return sticker("night-bus", 640, 362, body)


def teacup():
    steam = "".join(
        f'<path d="M{x} 112 c-14 -16 14 -28 0 -44 s14 -28 0 -44" fill="none" stroke="{B}" stroke-width="10" stroke-linecap="round"/>'
        for x in (130, 172, 214))
    body = f"""
    {steam}
    <ellipse cx="175" cy="276" rx="146" ry="24" fill="{Y}"/>
    <ellipse cx="175" cy="272" rx="90" ry="12" fill="#E8D40A"/>
    <path d="M276 160 C338 156 336 236 262 232" fill="none" stroke="{B}" stroke-width="18" stroke-linecap="round"/>
    <path d="M68 132 H282 Q276 252 175 266 Q74 252 68 132 Z" fill="{B}"/>
    <ellipse cx="175" cy="132" rx="107" ry="18" fill="{B}"/>
    <ellipse cx="175" cy="132" rx="95" ry="12" fill="#B9792F"/>
    <path d="M226 130 L262 196" stroke="{N}" stroke-width="2.5"/>
    <g transform="rotate(14 262 214)"><rect x="244" y="196" width="36" height="36" rx="5" fill="{Y}"/>
      <g fill="{N}"><rect x="258" y="203" width="8" height="22" rx="2"/><rect x="251" y="210" width="22" height="8" rx="2"/></g></g>
    <text x="172" y="198" text-anchor="middle" font-family="Jost" font-weight="800" font-size="31" fill="{N}">proper</text>
    <text x="172" y="228" text-anchor="middle" font-family="Jost" font-weight="500" font-size="31" fill="{N}">brew</text>
    """
    return sticker("proper-brew", 360, 322, body)


def heart():
    h = "M160 276 C96 226 24 170 24 106 C24 56 58 24 100 24 C130 24 150 44 160 70 C170 44 190 24 220 24 C262 24 296 56 296 106 C296 170 224 226 160 276 Z"
    body = f"""
    <clipPath id="heartClip"><path d="{h}"/></clipPath>
    <g clip-path="url(#heartClip)">
      <rect width="320" height="300" fill="{B}"/>
      <path d="M0 0L320 300M320 0L0 300" stroke="{W}" stroke-width="40"/>
      <path d="M0 0L320 300M320 0L0 300" stroke="{Y}" stroke-width="13"/>
      <path d="M160 0V300M0 150H320" stroke="{W}" stroke-width="64"/>
      <path d="M160 0V300M0 150H320" stroke="{Y}" stroke-width="36"/>
    </g>
    """
    return sticker("union-heart", 320, 300, body)


def cloud():
    drop = "M0 -20 C9 -7 13 0 13 7 A13 13 0 0 1 -13 7 C-13 0 -9 -7 0 -20 Z"
    drops = "".join(f'<path d="{drop}" transform="translate({x} {y})"/>' for x, y in ((115, 232), (172, 262), (229, 236), (286, 266), (343, 238)))
    body = f"""
    <g fill="{B}"><circle cx="128" cy="124" r="62"/><circle cx="214" cy="96" r="78"/><circle cx="300" cy="128" r="60"/>
      <rect x="66" y="122" width="296" height="80" rx="40"/></g>
    <g fill="{Y}">{drops}</g>
    <text x="214" y="154" text-anchor="middle" font-family="Jost" font-weight="800" font-size="31" fill="{N}">it's raining.</text>
    <text x="214" y="188" text-anchor="middle" font-family="Jost" font-weight="500" font-size="31" fill="{N}">you're hangin'.</text>
    """
    return sticker("rain-cloud", 420, 300, body)


def can():
    return sticker("rescue-can", 220, 474,
                   '<image href="assets/can-cutout.png" x="20" y="20" width="180" height="399"/>')


def ticket(sid, big, l1, l2, seed):
    lab = f'font-family="Montserrat" font-weight="700" font-size="11.5" letter-spacing="1.4" fill="{D}"'
    body = f"""
    <clipPath id="{sid}c"><rect x="20" y="20" width="350" height="150" rx="14"/></clipPath>
    <g clip-path="url(#{sid}c)"><rect x="20" y="20" width="350" height="150" fill="{W}"/>
      <rect x="342" y="20" width="28" height="150" fill="{B}"/></g>
    {barcode(36, 36, 52, 118, seed, vertical=True)}
    <text x="104" y="74" font-family="Jost" font-weight="800" font-size="28" fill="{N}">{big}</text>
    <line x1="104" y1="90" x2="326" y2="90" stroke="{D}" stroke-width="1.5"/>
    <text x="104" y="116" {lab}>{l1}</text>
    <text x="104" y="140" {lab}>{l2}</text>
    """
    return sticker(sid, 390, 190, body)


def mind_sign():
    body = f"""
    <rect x="20" y="20" width="500" height="104" rx="52" fill="{N}"/>
    <rect x="30" y="30" width="480" height="84" rx="42" fill="none" stroke="{Y}" stroke-width="3"/>
    <text x="270" y="86" text-anchor="middle" font-family="Jost" font-weight="800" font-size="34" letter-spacing="1.5" fill="{Y}">MIND THE HANGOVER</text>
    """
    return sticker("mind-the-hangover", 540, 144, body)


def logo_sticker():
    body = f"""
    <rect x="20" y="20" width="480" height="252" rx="32" fill="{B}"/>
    <image href="assets/logo/babalas-logo-yellow.svg" x="44" y="30" width="432" height="218"/>
    """
    return sticker("babalas-logo", 520, 292, body)


def tower_climber():
    body = f"""
    <clipPath id="tcClip"><rect x="20" y="20" width="260" height="440" rx="130"/></clipPath>
    <g clip-path="url(#tcClip)"><rect x="20" y="20" width="260" height="440" fill="{Y}"/>{big_ben(132, 282, 1.0)}</g>
    """
    return sticker("hangin-at-big-ben", 300, 480, body)


STICKERS = {
    "boarding-pass": boarding_pass(),
    "london-stamp": stamp(),
    "rescue-phone-box": phone_box(),
    "night-bus": bus(),
    "proper-brew": teacup(),
    "union-heart": heart(),
    "rain-cloud": cloud(),
    "rescue-can": can(),
    "ticket-sofa": ticket("ticket-sofa", "LHR → SOFA", "CLASS: HUNGOVER", "PRIORITY: SNACKS", 3),
    "ticket-noon": ticket("ticket-noon", "GATE 2 · NOON", "PASSENGER: YOU, MATE", "STATUS: DELAYED (AGAIN)", 11),
    "mind-the-hangover": mind_sign(),
    "babalas-logo": logo_sticker(),
    "hangin-at-big-ben": tower_climber(),
}

# Composed sheet: id -> (centre x, centre y, width, rotation). Order = stacking order.
SHEET = [
    ("ticket-sofa", 245, 1265, 360, 12),
    ("hangin-at-big-ben", 1790, 1050, 250, 9),
    ("boarding-pass", 1000, 900, 1300, -2),
    ("babalas-logo", 520, 300, 520, -6),
    ("union-heart", 1080, 380, 270, 8),
    ("london-stamp", 1600, 330, 520, 8),
    ("proper-brew", 380, 650, 320, -10),
    ("rain-cloud", 1450, 1270, 360, 6),
    ("night-bus", 560, 1530, 660, -5),
    ("ticket-noon", 860, 1810, 360, -12),
    ("rescue-phone-box", 1180, 1500, 300, 9),
    ("rescue-can", 1720, 1560, 190, 11),
    ("mind-the-hangover", 1500, 1850, 560, -3),
]

HEAD = """<!DOCTYPE html><html><head><meta charset="utf-8"><title>{title}</title><style>
@font-face{{font-family:Jost;font-weight:500;src:url(assets/fonts/jost-latin-500-normal.woff2)}}
@font-face{{font-family:Jost;font-weight:700;src:url(assets/fonts/jost-latin-700-normal.woff2)}}
@font-face{{font-family:Jost;font-weight:800;src:url(assets/fonts/jost-latin-800-normal.woff2)}}
@font-face{{font-family:Montserrat;font-weight:600;src:url(assets/fonts/montserrat-latin-600-normal.woff2)}}
@font-face{{font-family:Montserrat;font-weight:700;src:url(assets/fonts/montserrat-latin-700-normal.woff2)}}
html,body{{margin:0}} {css}
</style></head><body>{defs}{body}</body></html>"""


def viewbox_size(svg):
    w, h = re.search(r'viewBox="0 0 (\d+) (\d+)"', svg).groups()
    return int(w), int(h)


def build():
    parts = []
    for sid, cx, cy, w, rot in SHEET:
        vw, vh = viewbox_size(STICKERS[sid])
        h = w * vh / vw
        style = f"left:{cx - w / 2:.0f}px;top:{cy - h / 2:.0f}px;width:{w}px;height:{h:.0f}px;transform:rotate({rot}deg)"
        parts.append(STICKERS[sid].replace('class="sticker"', f'class="sticker" style="{style}"', 1))
    css = (f"#sheet{{position:relative;width:2000px;height:2000px;background:{B};overflow:hidden}}"
           ".sticker{position:absolute;filter:drop-shadow(0 10px 12px rgba(11,42,64,.35))}")
    (HERE / "sheet.html").write_text(HEAD.format(title="Babalas Rescue+ London stickers", css=css, defs=DEFS,
                                                 body=f'<div id="sheet">{"".join(parts)}</div>'))

    singles = []
    for sid, svg in STICKERS.items():
        vw, vh = viewbox_size(svg)
        singles.append(svg.replace('class="sticker"', f'class="sticker" width="{vw}" height="{vh}"', 1))
    css = "body{display:flex;flex-wrap:wrap;gap:30px;padding:30px;width:2000px;background:transparent} .sticker{display:block}"
    (HERE / "singles.html").write_text(HEAD.format(title="Babalas Rescue+ London stickers (singles)", css=css,
                                                   defs=DEFS, body="".join(singles)))


if __name__ == "__main__":
    build()
    print("wrote sheet.html and singles.html")
