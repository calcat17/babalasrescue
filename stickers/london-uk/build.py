"""Builds the Hangin' Rescue+ London sticker pack (UK) as HTML (vector SVG).

    python3 build.py   -> writes sheet.html (composed sticker sheet) and singles.html
    node render.js     -> exports PNGs to export/

Brand (from the Hangin Resue folder on the shared drive: Father's Day, Monopoly,
Big Ben, London Town and December carousel designs):
  cyan #00ACEF (field), yellow #FDEE11, magenta #F6009D, white, black for small print.
  Wordmark: "hangin'" bold + "rescue+" light, all lowercase, geometric sans
  (Futura / Century Gothic; Jost is the open-licence stand-in used here).
  Line: "we won't leave you hangin'". Icon: the climber hanging off the cliff.
  Product: the yellow 13.4 g sachet (caffeine free).
"""
import random
import re
from pathlib import Path

HERE = Path(__file__).parent
B, Y, P, K, W = "#00ACEF", "#FDEE11", "#F6009D", "#141414", "#FFFFFF"
PINK_SHADE = "#CC0083"

# ---------------------------------------------------------------- shared art
icon_svg = (HERE / "assets/climber-icon.svg").read_text()
ICON_PATH = re.search(r'<path d="([^"]+)"', icon_svg).group(1)
ICON_VB = "27.070312 29.648438 144.394532 194.710937"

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
  <symbol id="climber" viewBox="{ICON_VB}"><path fill="currentColor" d="{ICON_PATH}"/></symbol>
  <symbol id="plane" viewBox="0 0 24 24"><path fill="currentColor" d="{PLANE}"/></symbol>
  <symbol id="ukflag" viewBox="0 0 120 70" preserveAspectRatio="none">
   <rect width="120" height="70" fill="{B}"/>
   <path d="M0 0L120 70M120 0L0 70" stroke="{W}" stroke-width="14"/>
   <path d="M0 0L120 70M120 0L0 70" stroke="{P}" stroke-width="5"/>
   <path d="M60 0V70M0 35H120" stroke="{W}" stroke-width="22"/>
   <path d="M60 0V70M0 35H120" stroke="{P}" stroke-width="12"/>
  </symbol>
 </defs>
</svg>
"""


def person(x, y, scale, fill, edge):
    """The climber from the icon, without the cliff. (x, y) is where the hand grips."""
    return (f'<g transform="translate({x - 122 * scale:.2f} {y - 38 * scale:.2f}) scale({scale})">'
            f'<path fill="{fill}" stroke="{edge}" stroke-width="{3.2 / scale:.2f}" paint-order="stroke" '
            f'stroke-linejoin="round" clip-path="url(#personClip)" d="{ICON_PATH}"/></g>')


def wordmark(x, y, size, c1, c2=None, anchor="start", stacked=False):
    """hangin' (bold) + rescue+ (light), as on the packs. Stacked = two lines, as on the cards."""
    c2 = c2 or c1
    a = f'text-anchor="{anchor}"'
    if stacked:
        return (f'<text x="{x}" y="{y}" {a} font-family="Jost" font-weight="700" font-size="{size}" '
                f'letter-spacing="-.5" fill="{c1}">hangin’</text>'
                f'<text x="{x}" y="{y + size * 0.86:.1f}" {a} font-family="Jost" font-size="{size}" fill="{c2}">'
                f'<tspan font-weight="300">rescue</tspan><tspan font-weight="700">+</tspan></text>')
    return (f'<text x="{x}" y="{y}" {a} font-family="Jost" font-size="{size}" fill="{c2}">'
            f'<tspan font-weight="700" fill="{c1}" letter-spacing="-.5">hangin’</tspan>'
            f'<tspan font-weight="300" dx="{size * 0.2:.1f}">rescue</tspan><tspan font-weight="700">+</tspan></text>')


def tagline(x, y, size, color, anchor="start"):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Jost" font-weight="300" '
            f'font-size="{size}" fill="{color}">we won’t leave you hangin’</text>')


def barcode(x, y, w, h, seed, color=K, vertical=False):
    """Decorative barcode (does not scan)."""
    rnd = random.Random(seed)
    out, pos, span = [], 0.0, (h if vertical else w)
    while pos < span:
        t = min(rnd.choice([2, 2, 3, 4, 6, 8]), span - pos)
        gap = rnd.choice([2, 3, 4, 5])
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
    lab = f'font-family="Montserrat" font-weight="700" font-size="12" letter-spacing="1.6" fill="{P}"'
    val = f'font-family="Jost" font-weight="700" font-size="21" fill="{K}"'
    lab_k = lab.replace(P, K)
    body = f"""
    <clipPath id="bpClip"><rect x="20" y="20" width="900" height="400" rx="26"/></clipPath>
    <g clip-path="url(#bpClip)">
      <rect x="20" y="20" width="900" height="400" fill="{W}"/>
      <rect x="20" y="20" width="44" height="400" fill="{B}"/>
      <text transform="translate(48 220) rotate(-90)" text-anchor="middle" font-family="Jost" font-weight="700"
            font-size="17" letter-spacing="3" fill="{W}">BOARDING PASS · HR+ 001</text>
      {barcode(78, 44, 58, 352, 7, vertical=True)}
      <rect x="150" y="20" width="12" height="400" fill="{B}"/>
      <rect x="740" y="20" width="180" height="400" fill="{Y}"/>
    </g>
    <text x="186" y="64" {lab}>FROM LAST NIGHT · TO</text>
    <text x="180" y="186" font-family="Jost" font-weight="700" font-size="140" letter-spacing="-1" fill="{B}">london</text>
    <g transform="translate(186 214)">
      <rect width="92" height="46" rx="10" fill="{K}"/>
      <text x="46" y="32" text-anchor="middle" font-family="Jost" font-weight="700" font-size="26" fill="{Y}">PUB</text>
      <use href="#plane" x="104" y="5" width="40" height="40" transform="rotate(90 124 25)" style="color:{K}"/>
      <rect x="156" width="92" height="46" rx="10" fill="{K}"/>
      <text x="202" y="32" text-anchor="middle" font-family="Jost" font-weight="700" font-size="26" fill="{Y}">LDN</text>
      <use href="#ukflag" x="264" y="0" width="76" height="46"/>
      <rect x="264" y="0" width="76" height="46" fill="none" stroke="{K}" stroke-width="2"/>
      <rect x="356" width="176" height="46" rx="23" fill="{P}"/>
      <text x="444" y="29" text-anchor="middle" font-family="Jost" font-weight="700" font-size="15" letter-spacing=".6" fill="{W}">PRIORITY BREKKIE</text>
    </g>
    <text x="186" y="302" {lab}>PASSENGER</text><text x="186" y="327" {val}>THE MORNING AFTER</text>
    <text x="470" y="302" {lab}>SEAT</text><text x="470" y="327" {val}>1A · NEAR THE LOO</text>
    <text x="186" y="358" {lab}>BOARDING</text><text x="186" y="383" {val}>WHEN YOU CAN FACE IT</text>
    <text x="470" y="358" {lab}>LUGGAGE</text><text x="470" y="383" {val}>ONE HANGOVER</text>
    <text x="186" y="408" font-family="Montserrat" font-weight="600" font-size="10.5" letter-spacing="1" fill="{K}">18+ · PLEASE DRINK RESPONSIBLY</text>
    <line x1="740" y1="34" x2="740" y2="406" stroke="{K}" stroke-width="2.5" stroke-dasharray="8 7"/>
    {wordmark(758, 78, 38, B, stacked=True)}
    <text x="760" y="134" font-family="Jost" font-weight="500" font-size="11.5" fill="{B}">we won’t leave you hangin’</text>
    <text x="762" y="172" {lab_k}>ARRIVING AT</text>
    <text x="760" y="198" font-family="Jost" font-weight="700" font-size="24" fill="{K}">bounce back</text>
    <text x="762" y="228" {lab_k}>GATE</text>
    <g fill="{K}"><rect x="768" y="238" width="13" height="40" rx="3"/><rect x="754.5" y="251.5" width="40" height="13" rx="3"/></g>
    <text x="816" y="228" {lab_k}>FLIGHT</text>
    <text x="814" y="276" font-family="Jost" font-weight="700" font-size="32" fill="{K}">HR+1</text>
    {barcode(760, 296, 142, 78, 21)}
    <text x="831" y="396" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="12" letter-spacing="2.5" fill="{K}">5662HR+LDN</text>
    """
    return sticker("boarding-pass", 940, 440, body)


def big_ben(cx, cy, s, tower, detail, face, hands, climber=None):
    slits = "".join(
        f'<rect x="{x}" y="{y}" width="4" height="22" rx="2"/>'
        for x in (-21, -8, 4, 17) for y in (86, 118, 150, 182, 214))
    ticks = "".join(
        f'<rect x="-1.5" y="-26" width="3" height="6" transform="rotate({a})"/>' for a in range(0, 360, 30))
    man = person(44, -14, 1.0, *climber) if climber else ""
    return f"""
    <g transform="translate({cx} {cy}) scale({s})">
      <g fill="{tower}">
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
      <g fill="{detail}">{slits}
        <rect x="-24" y="-54" width="10" height="24" rx="5"/><rect x="-5" y="-54" width="10" height="24" rx="5"/><rect x="14" y="-54" width="10" height="24" rx="5"/>
        <rect x="-6" y="-125" width="4" height="12" rx="2"/><rect x="2" y="-125" width="4" height="12" rx="2"/>
      </g>
      <g transform="translate(0 26)">
        <circle r="32" fill="{face}"/><circle r="28" fill="none" stroke="{hands}" stroke-width="2"/>
        <g fill="{hands}">{ticks}</g>
        <rect x="-2.5" y="-24" width="5" height="26" rx="2.5" fill="{hands}"/>
        <rect x="-2.5" y="-16" width="5" height="18" rx="2.5" fill="{hands}" transform="rotate(-30)"/>
        <circle r="4" fill="{hands}"/>
      </g>
      {man}
    </g>"""


def stamp():
    body = f"""
    <circle cx="230" cy="230" r="210" fill="{W}"/>
    <circle cx="230" cy="230" r="200" fill="none" stroke="{B}" stroke-width="6"/>
    <circle cx="230" cy="230" r="141" fill="none" stroke="{B}" stroke-width="4"/>
    <path id="stampArc" d="M230,230 m-158,0 a158,158 0 1,1 316,0 a158,158 0 1,1 -316,0" fill="none"/>
    <text font-family="Jost" font-weight="700" font-size="31" fill="{B}">
      <textPath href="#stampArc" textLength="985" lengthAdjust="spacing">LONDON • WE WON’T LEAVE YOU HANGIN’ • </textPath></text>
    <clipPath id="stampDisc"><circle cx="230" cy="230" r="134"/></clipPath>
    <g clip-path="url(#stampDisc)">
      <circle cx="230" cy="230" r="134" fill="{B}"/>
      {big_ben(200, 258, 0.8, Y, B, W, B, climber=(Y, B))}
    </g>
    """
    return sticker("london-stamp", 460, 460, body)


def tower_climber():
    body = f"""
    <clipPath id="tcClip"><rect x="20" y="20" width="260" height="440" rx="130"/></clipPath>
    <g clip-path="url(#tcClip)"><rect x="20" y="20" width="260" height="440" fill="{Y}"/>
      {big_ben(132, 282, 1.0, B, Y, W, B, climber=(B, Y))}</g>
    """
    return sticker("hangin-at-big-ben", 300, 480, body)


def phone_box():
    panes = "".join(f'<rect x="{82 + c * 47}" y="{180 + r * 41}" width="40" height="34" rx="3"/>'
                    for c in range(3) for r in range(6))
    body = f"""
    <rect x="28" y="516" width="244" height="26" rx="5" fill="{K}"/>
    <path d="M44 106 Q150 40 256 106 Z" fill="{P}"/>
    <rect x="36" y="100" width="228" height="24" rx="6" fill="{P}"/>
    <circle cx="150" cy="66" r="24" fill="{Y}"/>
    <g fill="{P}"><rect x="144" y="50" width="12" height="32" rx="3"/><rect x="134" y="60" width="32" height="12" rx="3"/></g>
    <rect x="44" y="122" width="212" height="398" fill="{P}"/>
    <rect x="44" y="122" width="22" height="398" fill="{PINK_SHADE}"/>
    <rect x="234" y="122" width="22" height="398" fill="{PINK_SHADE}"/>
    <rect x="70" y="130" width="160" height="38" rx="4" fill="{K}"/>
    <text x="150" y="158" text-anchor="middle" font-family="Jost" font-weight="700" font-size="27" letter-spacing="1.5" fill="{Y}">RESCUE+</text>
    <rect x="74" y="174" width="152" height="252" rx="4" fill="{PINK_SHADE}"/>
    <g fill="{W}">{panes}</g>
    <rect x="214" y="290" width="7" height="36" rx="3.5" fill="{K}"/>
    <rect x="86" y="440" width="128" height="58" rx="6" fill="{K}"/>
    <text x="150" y="466" text-anchor="middle" font-family="Jost" font-weight="700" font-size="22" fill="{Y}">24HR</text>
    <text x="150" y="486" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="11" letter-spacing="1.2" fill="{W}">HANGOVER LINE</text>
    """
    return sticker("rescue-phone-box", 300, 562, body)


def bus():
    up = "".join(f'<rect x="{62 + i * 92}" y="66" width="80" height="62" rx="10"/>' for i in range(6))
    low = "".join(f'<rect x="{150 + i * 112}" y="222" width="100" height="58" rx="10"/>' for i in range(4))
    shine = "".join(f'<rect x="{70 + i * 92}" y="72" width="14" height="48" rx="7" transform="skewX(-12)"/>' for i in range(6))
    body = f"""
    <path d="M60 36 H578 Q612 36 612 70 V296 H28 V80 Q28 36 60 36 Z" fill="{Y}"/>
    <g fill="{B}">{up}{low}<rect x="48" y="214" width="78" height="82" rx="6"/></g>
    <g fill="{W}" opacity=".5">{shine}</g>
    <rect x="86" y="214" width="3" height="82" fill="{Y}"/>
    <rect x="40" y="142" width="262" height="56" rx="8" fill="{K}"/>
    <text x="58" y="181" font-family="Jost" font-weight="700" font-size="32" fill="{Y}">N2AM</text>
    <text x="170" y="166" font-family="Montserrat" font-weight="700" font-size="11" letter-spacing=".8" fill="{W}">HOME VIA THE</text>
    <text x="170" y="184" font-family="Montserrat" font-weight="700" font-size="11" letter-spacing=".8" fill="{W}">KEBAB SHOP</text>
    {wordmark(598, 182, 34, B, anchor="end")}
    {tagline(598, 203, 14, B, anchor="end")}
    <rect x="28" y="288" width="584" height="16" fill="{K}"/>
    <circle cx="150" cy="304" r="38" fill="{K}"/><circle cx="150" cy="304" r="15" fill="{Y}"/>
    <circle cx="500" cy="304" r="38" fill="{K}"/><circle cx="500" cy="304" r="15" fill="{Y}"/>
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
    <ellipse cx="175" cy="272" rx="90" ry="12" fill="#E9DA0C"/>
    <path d="M276 160 C338 156 336 236 262 232" fill="none" stroke="{B}" stroke-width="18" stroke-linecap="round"/>
    <path d="M68 132 H282 Q276 252 175 266 Q74 252 68 132 Z" fill="{B}"/>
    <ellipse cx="175" cy="132" rx="107" ry="18" fill="{B}"/>
    <ellipse cx="175" cy="132" rx="95" ry="12" fill="#B9792F"/>
    <path d="M226 130 L262 196" stroke="{K}" stroke-width="2.5"/>
    <g transform="rotate(14 262 214)"><rect x="244" y="196" width="36" height="36" rx="5" fill="{P}"/>
      <g fill="{W}"><rect x="258" y="203" width="8" height="22" rx="2"/><rect x="251" y="210" width="22" height="8" rx="2"/></g></g>
    <text x="172" y="198" text-anchor="middle" font-family="Jost" font-weight="700" font-size="31" fill="{W}">proper</text>
    <text x="172" y="228" text-anchor="middle" font-family="Jost" font-weight="300" font-size="31" fill="{W}">brew</text>
    """
    return sticker("proper-brew", 360, 322, body)


def heart():
    h = "M160 276 C96 226 24 170 24 106 C24 56 58 24 100 24 C130 24 150 44 160 70 C170 44 190 24 220 24 C262 24 296 56 296 106 C296 170 224 226 160 276 Z"
    body = f"""
    <clipPath id="heartClip"><path d="{h}"/></clipPath>
    <g clip-path="url(#heartClip)">
      <rect width="320" height="300" fill="{B}"/>
      <path d="M0 0L320 300M320 0L0 300" stroke="{W}" stroke-width="40"/>
      <path d="M0 0L320 300M320 0L0 300" stroke="{P}" stroke-width="13"/>
      <path d="M160 0V300M0 150H320" stroke="{W}" stroke-width="64"/>
      <path d="M160 0V300M0 150H320" stroke="{P}" stroke-width="36"/>
    </g>
    """
    return sticker("union-heart", 320, 300, body)


def cloud():
    drop = "M0 -20 C9 -7 13 0 13 7 A13 13 0 0 1 -13 7 C-13 0 -9 -7 0 -20 Z"
    drops = "".join(f'<path d="{drop}" transform="translate({x} {y})"/>'
                    for x, y in ((115, 232), (172, 262), (229, 236), (286, 266), (343, 238)))
    body = f"""
    <g fill="{B}"><circle cx="128" cy="124" r="62"/><circle cx="214" cy="96" r="78"/><circle cx="300" cy="128" r="60"/>
      <rect x="66" y="122" width="296" height="80" rx="40"/></g>
    <g fill="{Y}">{drops}</g>
    <text x="214" y="154" text-anchor="middle" font-family="Jost" font-weight="700" font-size="31" fill="{W}">it’s raining.</text>
    <text x="214" y="188" text-anchor="middle" font-family="Jost" font-weight="300" font-size="31" fill="{W}">you’re hangin’.</text>
    """
    return sticker("rain-cloud", 420, 300, body)


def sachet():
    # Cut out of the brand's own London Town artwork (assets/sachet-cutout.png, 182 x 1032).
    return sticker("hangin-sachet", 222, 1072,
                   '<image href="assets/sachet-cutout.png" x="20" y="20" width="182" height="1032"/>')


def ticket(sid, big, l1, l2, seed):
    lab = f'font-family="Montserrat" font-weight="700" font-size="11.5" letter-spacing="1.4" fill="{P}"'
    body = f"""
    <clipPath id="{sid}c"><rect x="20" y="20" width="350" height="150" rx="14"/></clipPath>
    <g clip-path="url(#{sid}c)"><rect x="20" y="20" width="350" height="150" fill="{W}"/>
      <rect x="342" y="20" width="28" height="150" fill="{B}"/></g>
    {barcode(36, 36, 52, 118, seed, vertical=True)}
    <text x="104" y="74" font-family="Jost" font-weight="700" font-size="28" fill="{K}">{big}</text>
    <line x1="104" y1="90" x2="326" y2="90" stroke="{B}" stroke-width="2"/>
    <text x="104" y="116" {lab}>{l1}</text>
    <text x="104" y="140" {lab}>{l2}</text>
    """
    return sticker(sid, 390, 190, body)


def mind_sign():
    body = f"""
    <rect x="20" y="20" width="500" height="104" rx="52" fill="{K}"/>
    <rect x="30" y="30" width="480" height="84" rx="42" fill="none" stroke="{Y}" stroke-width="3"/>
    <text x="270" y="84" text-anchor="middle" font-family="Jost" font-weight="700" font-size="34" letter-spacing="1.5" fill="{Y}">MIND THE HANGOVER</text>
    """
    return sticker("mind-the-hangover", 540, 144, body)


def street_sign():
    body = f"""
    <rect x="20" y="20" width="560" height="150" rx="14" fill="{W}"/>
    <rect x="32" y="32" width="536" height="126" rx="8" fill="none" stroke="{K}" stroke-width="4"/>
    <text x="300" y="66" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="13" letter-spacing="3" fill="{K}">CITY OF HANGIN’</text>
    <line x1="60" y1="80" x2="540" y2="80" stroke="{P}" stroke-width="4"/>
    <text x="300" y="132" text-anchor="middle" font-family="Jost" font-weight="700" font-size="44" letter-spacing="1" fill="{K}">RECOVERY STATION</text>
    <text x="548" y="68" text-anchor="end" font-family="Jost" font-weight="700" font-size="22" fill="{P}">SW1</text>
    """
    return sticker("recovery-station", 600, 190, body)


def logo_sticker():
    body = f"""
    <rect x="20" y="20" width="520" height="252" rx="32" fill="{B}"/>
    <clipPath id="logoClip"><rect x="20" y="20" width="520" height="252" rx="32"/></clipPath>
    <g clip-path="url(#logoClip)"><use href="#climber" x="22" y="40" width="170" height="232" style="color:{Y}"/></g>
    {wordmark(214, 130, 74, Y, stacked=True)}
    {tagline(218, 236, 24, W)}
    """
    return sticker("hangin-logo", 560, 292, body)


STICKERS = {
    "boarding-pass": boarding_pass(),
    "london-stamp": stamp(),
    "hangin-at-big-ben": tower_climber(),
    "hangin-logo": logo_sticker(),
    "hangin-sachet": sachet(),
    "rescue-phone-box": phone_box(),
    "night-bus": bus(),
    "proper-brew": teacup(),
    "union-heart": heart(),
    "rain-cloud": cloud(),
    "recovery-station": street_sign(),
    "mind-the-hangover": mind_sign(),
    "ticket-sofa": ticket("ticket-sofa", "LHR → SOFA", "CLASS: HUNGOVER", "PRIORITY: SNACKS", 3),
    "ticket-noon": ticket("ticket-noon", "GATE 2 · NOON", "PASSENGER: YOU, MATE", "STATUS: DELAYED (AGAIN)", 11),
}

# Composed sheet: id -> (centre x, centre y, width, rotation). Order = stacking order.
SHEET = [
    ("ticket-sofa", 245, 1265, 360, 12),
    ("hangin-at-big-ben", 1800, 1060, 240, 9),
    ("boarding-pass", 1000, 900, 1300, -2),
    ("hangin-logo", 520, 300, 540, -6),
    ("union-heart", 1090, 370, 260, 8),
    ("london-stamp", 1600, 330, 520, 8),
    ("proper-brew", 380, 650, 320, -10),
    ("rain-cloud", 1450, 1270, 360, 6),
    ("night-bus", 560, 1530, 660, -5),
    ("ticket-noon", 870, 1820, 360, -12),
    ("mind-the-hangover", 330, 1880, 430, 4),
    ("rescue-phone-box", 1170, 1490, 290, 9),
    ("recovery-station", 1470, 1870, 500, -3),
    ("hangin-sachet", 1790, 1500, 128, 14),
]

HEAD = """<!DOCTYPE html><html><head><meta charset="utf-8"><title>{title}</title><style>
@font-face{{font-family:Jost;font-weight:300;src:url(assets/fonts/jost-latin-300-normal.woff2)}}
@font-face{{font-family:Jost;font-weight:500;src:url(assets/fonts/jost-latin-500-normal.woff2)}}
@font-face{{font-family:Jost;font-weight:700;src:url(assets/fonts/jost-latin-700-normal.woff2)}}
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
           ".sticker{position:absolute;filter:drop-shadow(0 10px 12px rgba(0,40,70,.35))}")
    (HERE / "sheet.html").write_text(HEAD.format(title="Hangin’ Rescue+ London stickers", css=css, defs=DEFS,
                                                 body=f'<div id="sheet">{"".join(parts)}</div>'))

    singles = []
    for sid, svg in STICKERS.items():
        vw, vh = viewbox_size(svg)
        singles.append(svg.replace('class="sticker"', f'class="sticker" width="{vw}" height="{vh}"', 1))
    css = "body{display:flex;flex-wrap:wrap;align-items:flex-start;gap:30px;padding:30px;width:2000px;background:transparent} .sticker{display:block}"
    (HERE / "singles.html").write_text(HEAD.format(title="Hangin’ Rescue+ London stickers (singles)", css=css,
                                                   defs=DEFS, body="".join(singles)))


if __name__ == "__main__":
    build()
    print("wrote sheet.html and singles.html")
