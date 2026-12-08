import json
P=json.load(open('bottle_profile.json'))
def polygon(cx, top, height, step=1):
    s=height/P['h']
    pts=P['pts'][::step]
    right=[(cx+w*s, top+y*s) for y,w in pts]
    left=[(cx-w*s, top+y*s) for y,w in reversed(pts)]
    return right+left
def width(height):
    return max(w for _,w in P['pts'])*2*height/P['h']
def svg_path(cx, top, height, step=2):
    pts=polygon(cx,top,height,step)
    return 'M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in pts)+' Z'
