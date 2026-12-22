"""Published pages through a driver: python3 measure.py OUT DRIVER HELPER ENGINE PAGESDIR [--crop] [--words WORDS.json]
Item left = any non-background pixel of its box (+1) outside every mark."""
import json, subprocess, sys, time
from pathlib import Path
from PIL import Image, ImageDraw
args=[a for a in sys.argv[1:] if not a.startswith('--')]
out,driver,helper,engine,pages=args[:5]
crop='--crop' in sys.argv
replay=next((a.split('=',1)[1] for a in sys.argv if a.startswith('--replay=')),None)
out=Path(out);out.mkdir(parents=True,exist_ok=True)
jobs=[]
old={}
if replay:
    for l in open(replay): r=json.loads(l);old[r['id']]=r['words']
for p in sorted(Path(pages).glob(next((a.split('=',1)[1] for a in sys.argv if a.startswith('--glob=')),'*.png'))):
    sizes=[None]
    if crop: sizes=[None,(1920,1080)]
    for s in sizes:
        i=p.stem+('-1920' if s else '')
        path=str(p)
        if s:
            path=str(out.parent/'crops'/(i+'.png'));Path(path).parent.mkdir(exist_ok=True)
            if not Path(path).exists(): Image.open(p).convert('RGB').crop((0,0,*s)).save(path)
        j=dict(id=i,image=path,login='',realName='',terms=[],profiles={'all':['email','phone','ip','card','key']})
        if replay: j['words']=old[i];j['oracleOnly']=True
        jobs.append((j,p))
cmd=[driver,'--helper',helper,'--data','/usr/share/tesseract-ocr/5/tessdata','--build-json','/w/pkg/usr/share/putgd/build-info.json','--engine',engine]
t=time.time()
r=subprocess.run(cmd,input='\n'.join(json.dumps(j) for j,_ in jobs)+'\n',capture_output=True,text=True)
if r.returncode: print('driver',r.returncode,r.stderr[-500:])
(out/'results.jsonl').write_text(r.stdout)
res={x['id']:x for x in map(json.loads,r.stdout.splitlines())}
key='oracle' if replay else 'ocr'
total=left=extra=ink=0;ms=0;detail=[]
for j,p in jobs:
    x=res[j['id']]
    if key not in x: print('NO RESULT',j['id'],x.get('error'));continue
    ms+=x.get('recognizeMs',0)
    im=Image.open(j['image']).convert('RGB');ground=im.getpixel((0,0))
    d=ImageDraw.Draw(im);marks=[m[0] for q in x[key]['all']['matches'] for m in q['marks']]
    words=[w for w in json.loads(p.with_suffix('.truth.json').read_text())['words']]
    good0=[w for w in words if w['category'] not in('clean','control')]
    o=im.copy();od=ImageDraw.Draw(o)
    for w in good0: od.rectangle((w['box'][0]-1,w['box'][1]-1,w['box'][2]+1,w['box'][3]+1),fill=ground)
    dark=lambda q:sum(k for k,v in q.getcolors(1<<24) if v!=ground)
    b0=dark(o)
    for a,b,w,h in marks: od.rectangle((a,b,a+w-1,b+h-1),fill=ground)
    ink+=b0-dark(o)
    for a,b,w,h in marks: d.rectangle((a,b,a+w-1,b+h-1),fill=ground)
    good=[w for w in words if w['category'] not in('clean','control')]
    for m in marks:
        if not any(m[0]<w['box'][2] and m[0]+m[2]>w['box'][0] and m[1]<w['box'][3] and m[1]+m[3]>w['box'][1] for w in good): extra+=1;detail.append(dict(page=j['id'],extra=m,match=[q['text'] for q in x[key]['all']['matches'] if any(k[0]==m for k in q['marks'])]))
    for w in good:
        x0,y0,x1,y1=map(int,w['box'])
        if x0>=im.width or y0>=im.height: continue
        total+=1
        c=im.crop((x0,y0,min(im.width,x1+1),min(im.height,y1+1)))
        n=sum(k for k,v in (c.getcolors(1<<20)) if v!=ground)
        if n:
            left+=1
            src=x.get('words') or j.get('words')
            near=[v for v in src if v[2]<y1 and v[2]+v[4]>y0 and v[1]<x1 and v[1]+v[3]>x0]
            full=sum(k for k,v in Image.open(j['image']).convert('RGB').crop((x0,y0,x1+1,y1+1)).getcolors(1<<20) if v!=ground)
            detail.append(dict(page=j['id'],kind=w['category'],truth=''.join(map(chr,w['text_codepoints'])),box=w['box'],left=round(n/full,2),read=near))
print(f'{out.name}: left {left}/{total}, marks off any item {extra}, ordinary ink covered {ink} px, recognize {ms/1000:.1f}s, wall {time.time()-t:.1f}s, truncated {sum(bool(x.get("truncated")) for x in res.values())}, match {sum(x[key]["all"]["matchMs"] for x in res.values() if key in x)/1000:.2f}s')
(out/'left.json').write_text(json.dumps(detail,indent=1))
