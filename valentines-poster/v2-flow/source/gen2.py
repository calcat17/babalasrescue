import json, sys, subprocess, base64
PAL=[[255,236,0],[250,58,156],[0,178,236],[28,92,200],[255,247,214],[232,140,90],[150,80,50]]
COMMON=(" Modern textured flat vector illustration, smooth simplified stylised figures with elongated limbs, no outlines, "
        "soft gradient shading built from fine grain and stipple noise texture, risograph print feel, sunny vibrant palette of lemon yellow, hot pink, "
        "cyan and royal blue with cream highlights, warm glowing skin tones, mid-century travel poster aesthetic, full-bleed scene.")
NEG="text, letters, words, typography, title, caption, logo, signage, watermark, black outlines, line art, comic ink"
def gen(name, prompt, size, bg, n=1, substyle="grain"):
    body={"prompt":prompt+COMMON,"negative_prompt":NEG,"style":"digital_illustration","substyle":substyle,"model":"recraftv3",
          "size":size,"n":n,"response_format":"b64_json",
          "controls":{"colors":[{"rgb":c} for c in PAL],"background_color":{"rgb":bg}}}
    json.dump(body,open(f'{name}.req.json','w'))
    out=subprocess.run(['curl','-s','-X','POST','https://external.api.recraft.ai/v1/images/generations',
        '-H','Authorization: Bearer dummy','-H','Content-Type: application/json','-d','@'+f'{name}.req.json'],capture_output=True,text=True).stdout
    d=json.loads(out)
    if 'data' not in d: print(name, d); return []
    fns=[]
    for i,x in enumerate(d['data'],1):
        fn=f'{name}_{i}.png'; open(fn,'wb').write(base64.b64decode(x['b64_json'])); fns.append(fn)
    print(name,'credits',d.get('credits'),fns); return fns
if __name__=='__main__':
    for s in json.load(open(sys.argv[1])): gen(**s)
