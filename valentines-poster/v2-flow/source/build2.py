import sys, math, json
sys.path.insert(0,'.')
from bottle import svg_path, width
W,H=2400,3200; CX,TOP,BH=1200,110,2700; BW=width(BH)
YEL='#FFF200'; PINK='#FA3A9C'; CYAN='#00B2EC'; BLUE='#1C5CC8'; CREAM='#FFF7D6'; LPINK='#FBC4DD'; DBLUE='#14409A'; PLUM='#3B1530'
SZ=json.load(open('sizes.json'))
bottle=svg_path(CX,TOP,BH,step=1)
HEART="M0,0.35 C-0.5,0 -0.56,-0.45 -0.26,-0.5 C-0.1,-0.53 0,-0.42 0,-0.3 C0,-0.42 0.1,-0.53 0.26,-0.5 C0.56,-0.45 0.5,0 0,0.35Z"
def heart(x,y,s,fill,rot=0,op=1): return f'<path d="{HEART}" transform="translate({x},{y}) rotate({rot}) scale({s})" fill="{fill}" opacity="{op}"/>'
def spark(x,y,s,fill): return f'<path d="M{x},{y-s} Q{x+s*.15},{y-s*.15} {x+s},{y} Q{x+s*.15},{y+s*.15} {x},{y+s} Q{x-s*.15},{y+s*.15} {x-s},{y} Q{x-s*.15},{y-s*.15} {x},{y-s}Z" fill="{fill}"/>'
def diamond(x,y,s,fill): return f'<path d="M{x},{y-s} L{x+s*.7},{y} L{x},{y+s} L{x-s*.7},{y}Z" fill="{fill}"/>'
def note(x,y,s,fill,rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" fill="{fill}"><ellipse cx="0" cy="0" rx="0.32" ry="0.24" transform="rotate(-20)"/>'
            f'<rect x="0.22" y="-1.2" width="0.1" height="1.2"/><path d="M0.22,-1.2 L0.85,-0.95 L0.85,-0.72 L0.32,-0.92Z"/></g>')
def fig(name,x,y,w,flip=False,shadow=True):
    iw,ih=SZ[name]; h=w*ih/iw
    tr=f' transform="translate({2*x+w},0) scale(-1,1)"' if flip else ''
    f=' filter="url(#fig)"' if shadow else ''
    return f'<g{f}><image href="../illustrations/{name}.png" x="{x}" y="{y}" width="{w}" height="{h:.1f}"{tr}/></g>'
P=[]
# ---------- background flowing shapes ----------
P.append(f'<rect width="{W}" height="{H}" fill="{CREAM}"/>')
# top-left: babalas cliff mass (echo of the logo cliff)
P.append(f'<path d="M0,0 L980,0 C960,40 930,60 940,110 C900,160 860,170 850,240 C800,300 760,330 770,420 C720,470 640,520 650,610 C600,680 520,700 470,790 C380,850 300,880 240,960 C160,1040 80,1060 0,1120 Z" fill="url(#gBlue)"/>')
# top-left sun behind the heart
P.append(f'<circle cx="430" cy="250" r="190" fill="url(#gPink)" opacity=".95"/>')
# ledge under the reclining woman
P.append(f'<path d="M0,880 L860,880 C900,880 920,905 920,935 C920,965 900,990 860,990 L0,990 Z" fill="{PINK}"/>')
# top-right: big cyan wave swooping down behind the rescue ring
P.append(f'<path d="M1420,0 L2400,0 L2400,1180 C2250,1100 2150,980 2020,1010 C1880,1040 1820,920 1700,900 C1600,880 1560,760 1520,640 C1480,500 1500,300 1420,0Z" fill="url(#gCyan)"/>')
P.append(f'<circle cx="2050" cy="470" r="470" fill="{LPINK}" opacity=".55"/>')
# middle flowing pink ribbon crossing behind the bottle (the "Coke wave")
P.append(f'<path d="M0,1560 C300,1500 520,1640 800,1640 C1100,1640 1300,1500 1600,1560 C1900,1620 2150,1780 2400,1740 L2400,2060 C2150,2100 1900,1930 1600,1880 C1300,1830 1100,1980 800,1960 C520,1945 300,1810 0,1880 Z" fill="url(#gPink)"/>')
P.append(f'<circle cx="330" cy="1330" r="300" fill="url(#gCyan)"/>')
# lower-left light pink blob behind the shots
P.append(f'<path d="M0,1980 C200,1940 420,2020 560,2120 C700,2220 700,2400 620,2520 C540,2640 300,2660 0,2600 Z" fill="{LPINK}"/>')
# right-middle royal blue swoosh behind the climber
P.append(f'<path d="M2400,1150 C2200,1180 2030,1280 1980,1450 C1930,1620 2050,1760 2400,1800 Z" fill="url(#gBlue)"/>')
# lower right cyan swoosh behind the guitarist
P.append(f'<path d="M1500,2380 C1700,2200 1980,2150 2400,2230 L2400,2900 L1500,2900 Z" fill="url(#gCyan)"/>')
# accents: hearts, sparkles, diamonds, notes, bubbles
for (x,y,s,c,r) in [(150,1290,90,PINK,-12),(560,1450,60,CREAM,10),(2300,1300,70,CREAM,14),(2190,2080,80,YEL,-8),(90,2700,70,PINK,-10),(2330,90,60,PINK,12),(1080,60,50,PINK,-10),(1330,40,40,CYAN,12)]:
    P.append(heart(x,y,s,c,r))
for (x,y,s,c) in [(820,1180,34,CREAM),(1640,1210,30,CREAM),(2290,1960,36,CREAM),(80,1460,30,YEL),(1580,90,28,BLUE),(950,180,26,CREAM)]:
    P.append(spark(x,y,s,c))
for (x,y,s,c) in [(2330,2580,44,CREAM),(2240,2700,30,PINK),(60,2150,34,BLUE),(140,2250,22,PINK)]:
    P.append(diamond(x,y,s,c))
P.append(note(1600,1080,95,BLUE,-8)); P.append(note(2280,2320,80,BLUE,10)); P.append(note(760,1880,80,CREAM,-10))
for (x,y,r,c) in [(1540,1300,22,PINK),(1590,1360,12,PINK),(2350,1050,26,CREAM),(300,1720,18,CREAM),(340,1765,10,CREAM),(1880,2150,16,PINK)]:
    P.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
# ---------- figures behind bottle ----------
P.append(fig('recline',-30,320,860,shadow=False))
P.append(fig('ring',1560,40,860))
# ---------- bottom band (wavy) with logo ----------
P.append(f'<path d="M0,2860 C300,2800 520,2900 800,2860 C1000,2830 1100,2830 1200,2840 C1300,2830 1400,2830 1600,2860 C1880,2900 2100,2800 2400,2860 L2400,3200 L0,3200Z" fill="url(#gBlue)"/>')
LW=700; LH=LW*240.543/477.348
P.append(f'<image href="logo_yellow.svg" x="{CX-LW/2+10}" y="2890" width="{LW}" height="{LH:.1f}"/>')
for (x,y,s,c,r) in [(300,3060,70,PINK,-10),(2100,3070,70,PINK,12),(520,3150,40,CYAN,8),(1880,3150,40,CYAN,-8)]:
    P.append(heart(x,y,s,c,r))
# ---------- the bottle ----------
P.append(f'<path d="{bottle}" fill="{YEL}"/>')
P.append(f'<clipPath id="bclip"><path d="{bottle}"/></clipPath>')
P.append(f'<g clip-path="url(#bclip)"><rect x="{CX-BW/2}" y="{TOP}" width="{BW*0.16}" height="{BH}" fill="url(#shadeL)"/>'
         f'<rect x="{CX+BW/2-BW*0.16}" y="{TOP}" width="{BW*0.16}" height="{BH}" fill="url(#shadeR)"/></g>')
# headline
P.append(f'<text x="{CX}" y="1530" text-anchor="middle" class="r" font-size="86" fill="{CYAN}">this valentine’s,</text>')
P.append(f'<text id="l1" x="{CX}" y="1760" text-anchor="middle" class="b" font-size="220" fill="{PINK}">love hard.</text>')
P.append(f'<text id="l2" x="{CX}" y="1945" text-anchor="middle" class="b" font-size="160" fill="{PINK}">party harder.</text>')
P.append(f'<text x="{CX}" y="2080" text-anchor="middle" class="r" font-size="74" fill="{CYAN}">we won’t leave you hangin’</text>')
for (x,y,s,r) in [(860,1400,52,-15),(1545,1390,44,18),(1200,2210,60,0)]:
    P.append(heart(x,y,s,PINK,r))
# ---------- rope + abseiling climber off the bottle ----------
ROPE="M1462,612 C1600,640 1720,700 1820,820 C1910,930 1950,1050 1966,1260"
P.append(f'<path d="{ROPE}" stroke="#7A3A12" stroke-width="22" fill="none" stroke-linecap="round"/>')
P.append(f'<path d="{ROPE}" stroke="#F4C37A" stroke-width="14" fill="none" stroke-linecap="round" stroke-dasharray="18 12"/>')
for yy in (588,618):
    P.append(f'<path d="M{CX-262},{yy} Q{CX},{yy+40} {CX+262},{yy}" stroke="#7A3A12" stroke-width="22" fill="none" stroke-linecap="round"/>')
    P.append(f'<path d="M{CX-262},{yy} Q{CX},{yy+40} {CX+262},{yy}" stroke="#F4C37A" stroke-width="14" fill="none" stroke-linecap="round" stroke-dasharray="18 12"/>')
P.append(fig('hang',1700,1060,460))
# ---------- front figures ----------
P.append(fig('glass',40,960,670))
P.append(fig('shots',1830,1790,500))
P.append(fig('sip',10,1960,560))
P.append(fig('selfie',300,2190,700))
P.append(fig('guitar',1490,2290,690))
# global grain
P.append(f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity=".18" style="mix-blend-mode:multiply"/>')
defs=f'''<defs>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="7" result="n"/>
<feColorMatrix in="n" type="matrix" values="0 0 0 0 0.35  0 0 0 0 0.25  0 0 0 0 0.45  0 0 0 1.4 -0.45"/></filter>
<filter id="fig" x="-10%" y="-10%" width="120%" height="125%"><feDropShadow dx="-10" dy="12" stdDeviation="9" flood-color="#5A2A50" flood-opacity=".28"/></filter>
<linearGradient id="shadeL" x1="0" x2="1"><stop offset="0" stop-color="#F2B600" stop-opacity=".55"/><stop offset="1" stop-color="#F2B600" stop-opacity="0"/></linearGradient>
<linearGradient id="shadeR" x1="1" x2="0"><stop offset="0" stop-color="#F2B600" stop-opacity=".45"/><stop offset="1" stop-color="#F2B600" stop-opacity="0"/></linearGradient>
<linearGradient id="gBlue" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BLUE}"/><stop offset="1" stop-color="{DBLUE}"/></linearGradient>
<linearGradient id="gPink" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF62B4"/><stop offset="1" stop-color="#E52587"/></linearGradient>
<linearGradient id="gCyan" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2BC3F2"/><stop offset="1" stop-color="#0096D6"/></linearGradient>
</defs>'''
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs}{"".join(P)}</svg>'
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;padding:0}} svg{{display:block}}
.b{{font-family:'TeX Gyre Adventor';font-weight:700;letter-spacing:-2px}} .r{{font-family:'TeX Gyre Adventor';font-weight:400}}
</style></head><body>{svg}<script>
for (const [id,max] of [['l1',980],['l2',980]]) {{ const t=document.getElementById(id); let fs=parseFloat(t.getAttribute('font-size'));
  while (t.getComputedTextLength()>max && fs>40) {{ fs-=2; t.setAttribute('font-size',fs); }} }}
document.body.dataset.ready='1';</script></body></html>'''
open('poster.html','w').write(html)
