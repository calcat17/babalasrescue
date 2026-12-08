import sys, math
sys.path.insert(0,'.')
from bottle import svg_path, width
W,H=2400,3200
CX,TOP,BH=1200,110,2700
BW=width(BH)
YEL='#FFF200'; PINK='#FA3A9C'; CYAN='#00B2EC'; BLUE='#1C5CC8'; CREAM='#FFF7D6'; LPINK='#FBC4DD'
bottle=svg_path(CX,TOP,BH,step=1)
HEART="M0,0.35 C-0.5,0 -0.56,-0.45 -0.26,-0.5 C-0.1,-0.53 0,-0.42 0,-0.3 C0,-0.42 0.1,-0.53 0.26,-0.5 C0.56,-0.45 0.5,0 0,0.35Z"
def heart(x,y,s,fill,rot=0): return f'<path d="{HEART}" transform="translate({x},{y}) rotate({rot}) scale({s})" fill="{fill}"/>'
def tile_img(i,x,y,w,h,href,pos='xMidYMid'):
    return (f'<clipPath id="c{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'
            f'<image href="{href}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="{pos} slice" clip-path="url(#c{i})"/>')
def pat_hearts(x,y,w,h,bg,fg1,fg2):
    out=[f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>']
    n=4; cw=w/n; rows=max(1,round(h/cw)); ch=h/rows
    for r in range(rows):
        for c in range(n):
            cx=x+cw*(c+.5); cy=y+ch*(r+.5)
            k=(r+c)%2
            if k: out.append(heart(cx,cy+ch*.05,cw*.78,fg1))
            else:
                out.append(f'<rect x="{cx-cw*.2}" y="{cy-cw*.2}" width="{cw*.4}" height="{cw*.4}" transform="rotate(45 {cx} {cy})" fill="{fg2}"/>')
    return ''.join(out)
def pat_flowers(x,y,w,h,bg,petal,center):
    out=[f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>']
    n=3; cw=w/n; rows=max(1,round(h/cw)); ch=h/rows
    for r in range(rows):
        for c in range(n):
            cx=x+cw*(c+.5); cy=y+ch*(r+.5); rr=min(cw,ch)*.2
            for a in range(4):
                ang=a*math.pi/2+math.pi/4
                out.append(f'<circle cx="{cx+math.cos(ang)*rr}" cy="{cy+math.sin(ang)*rr}" r="{rr}" fill="{petal}"/>')
            out.append(f'<circle cx="{cx}" cy="{cy}" r="{rr*.55}" fill="{center}"/>')
    # quarter circles in corners for Coke-like geometry
    return ''.join(out)
def pat_diamonds(x,y,w,h,bg,fg,step=120):
    out=[f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>']
    r=0; yy=y+step/2
    while yy<y+h+step:
        xx=x+(step/2 if r%2 else 0)
        while xx<x+w+step:
            out.append(f'<path d="M{xx},{yy-26} L{xx+18},{yy} L{xx},{yy+26} L{xx-18},{yy}Z" fill="{fg}"/>')
            xx+=step
        yy+=step*.6; r+=1
    return ''.join(out)
def pat_sun(x,y,w,h,bg,c1,c2):
    out=[f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>',f'<clipPath id="psun"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#psun)">']
    cx,cy=x+w/2,y+h+40
    for i,rad in enumerate([520,420,320,220,120]):
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="{[c1,c2][i%2]}"/>')
    out.append(heart(x+130,y+120,150,CREAM,-12)); out.append(heart(x+w-130,y+120,150,CREAM,12))
    out.append('</g>'); return ''.join(out)

parts=[]
# base background pattern (visible around the neck / top strip)
parts.append(pat_diamonds(0,0,W,H,BLUE,PINK,130))
# scene tiles
T=[('../illustrations/01-toast.png',0,0,1010,720,'xMidYMid'),('../illustrations/02-blow-a-kiss.png',1390,0,1010,720,'xMaxYMid'),
   ('../illustrations/03-shots.png',0,720,700,700,'xMidYMid'),('../illustrations/04-rose-proposal.png',1700,720,700,700,'xMidYMid'),
   ('../illustrations/05-headphones-dance.png',0,1800,700,980,'xMidYMid'),('../illustrations/06-slow-dance.png',1700,1800,700,980,'xMidYMid'),
   ('../illustrations/07-rooftop-picnic.png',0,2780,840,420,'xMidYMid')]
for i,(f,x,y,w,h,p) in enumerate(T): parts.append(tile_img(i,x,y,w,h,f,p))
parts.append(pat_hearts(0,1420,700,380,PINK,YEL,CREAM))
parts.append(pat_flowers(1700,1420,700,380,CYAN,YEL,PINK))
parts.append(pat_flowers(1560,2780,840,420,PINK,CREAM,YEL))
# bottom centre block
parts.append(f'<rect x="840" y="2780" width="720" height="420" fill="{BLUE}"/>')
parts.append(f'<text x="1200" y="3010" text-anchor="middle" class="b" font-size="74" fill="{YEL}">happy</text>')
parts.append(f'<text x="1200" y="3100" text-anchor="middle" class="b" font-size="74" fill="{YEL}">valentine’s day</text>')
parts.append(heart(1200,3150,60,PINK))

# the bottle
parts.append(f'<path d="{bottle}" fill="{YEL}"/>')
# subtle shading inside bottle (grain gradient like the references)
parts.append(f'<clipPath id="bclip"><path d="{bottle}"/></clipPath>')
parts.append(f'<g clip-path="url(#bclip)"><rect x="{CX-BW/2}" y="{TOP}" width="{BW*0.16}" height="{BH}" fill="url(#shadeL)"/>'
             f'<rect x="{CX+BW/2-BW*0.16}" y="{TOP}" width="{BW*0.16}" height="{BH}" fill="url(#shadeR)"/>'
             f'<rect x="{CX-BW/2}" y="{TOP}" width="{BW}" height="{BH}" filter="url(#grain)" opacity=".35"/></g>')
# headline
parts.append(f'<text x="{CX}" y="1235" text-anchor="middle" class="r" font-size="82" fill="{CYAN}">this valentine’s,</text>')
parts.append(f'<text id="l1" x="{CX}" y="1450" text-anchor="middle" class="b" font-size="210" fill="{PINK}">love hard.</text>')
parts.append(f'<text id="l2" x="{CX}" y="1625" text-anchor="middle" class="b" font-size="150" fill="{PINK}">party harder.</text>')
parts.append(f'<text x="{CX}" y="1745" text-anchor="middle" class="r" font-size="70" fill="{CYAN}">we won’t leave you hangin’</text>')
# logo
LW=980; LH=LW*240.543/477.348
parts.append(f'<image href="logo_cyan.svg" x="{CX-LW/2+20}" y="1850" width="{LW}" height="{LH}"/>')
# small hearts sprinkled in bottle
for (x,y,s,r) in [(830,1120,48,-15),(1575,1110,42,18),(1200,2400,56,0)]:
    parts.append(heart(x,y,s,PINK,r))
# cutout figures overlapping the bottle edge
parts.append(f'<image href="../illustrations/09-selfie-roses-cutout.png" x="520" y="2330" width="600" height="600" filter="url(#fig)"/>')
parts.append(f'<image href="../illustrations/08-guitar-serenade-cutout.png" x="1470" y="2290" width="660" height="660" filter="url(#fig)"/>')
# global grain
parts.append(f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity=".16" style="mix-blend-mode:multiply"/>')

defs=f'''<defs>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="7" result="n"/>
<feColorMatrix in="n" type="matrix" values="0 0 0 0 0.35  0 0 0 0 0.25  0 0 0 0 0.45  0 0 0 1.4 -0.45"/></filter>
<filter id="fig" x="-10%" y="-10%" width="120%" height="125%"><feDropShadow dx="-10" dy="12" stdDeviation="9" flood-color="#B86A00" flood-opacity=".45"/></filter>
<linearGradient id="shadeL" x1="0" x2="1"><stop offset="0" stop-color="#F2B600" stop-opacity=".55"/><stop offset="1" stop-color="#F2B600" stop-opacity="0"/></linearGradient>
<linearGradient id="shadeR" x1="1" x2="0"><stop offset="0" stop-color="#F2B600" stop-opacity=".45"/><stop offset="1" stop-color="#F2B600" stop-opacity="0"/></linearGradient>
</defs>'''
svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs}{"".join(parts)}</svg>'
html=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;padding:0;background:#fff}} svg{{display:block}}
.b{{font-family:'TeX Gyre Adventor';font-weight:700;letter-spacing:-2px}} .r{{font-family:'TeX Gyre Adventor';font-weight:400}}
</style></head><body>{svg}
<script>
// fit headline lines inside bottle width
for (const [id,max] of [['l1',960],['l2',960]]) {{ const t=document.getElementById(id); let fs=parseFloat(t.getAttribute('font-size'));
  while (t.getComputedTextLength()>max && fs>40) {{ fs-=2; t.setAttribute('font-size',fs); }} }}
document.body.dataset.ready='1';
</script></body></html>'''
open('poster.html','w').write(html)
print('bottle width',BW)
