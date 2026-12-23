"""rescore.py OUT SEED ...   score saved copies with the sheet's cells moved onto the gridlines of the capture"""
import json,sys
from pathlib import Path
from PIL import Image
o=Path(sys.argv[1])
def light(p): return 180<=p[0]<=235 and max(p)-min(p)<=6
for s in sys.argv[2:]:
    T=json.load(open(o/f'{s}-truth.json'))['cells'];A=Image.open(o/f'{s}-before-capture.png').convert('RGB');a=A.load()
    ys=sorted({c['box'][3] for c in T});x0=min(c['box'][0] for c in T);xe=sorted({c['box'][2] for c in T});y0=min(c['box'][1] for c in T)
    H=[sum(light(a[x,y]) for x in range(max(c['box'][2] for c in T)+30,max(c['box'][2] for c in T)+330)) for y in range(A.height)]
    V=[sum(light(a[x,y]) for y in range(ys[-1]+60,ys[-1]+160)) for x in range(A.width)]
    dy=max(range(-60,61),key=lambda d:sum(H[y+2+d] for y in ys));dx=max(range(-60,61),key=lambda d:sum(V[x+2+d] for x in xe))
    print(s,'shift',dx,dy)
    for n in ('before','after'):
        A=Image.open(o/f'{s}-{n}-capture.png').convert('RGB').load();B=Image.open(o/f'{s}-{n}-saved.png').convert('RGB').load();r=[]
        for c in T:
            if not c['mail']: continue
            l,t,R,b=c['box'];l+=dx;R+=dx;t+=dy;b+=dy;ink=seen=0
            for x in range(l,R+1):
                d=sum(sum(A[x,y])<480 and A[x,y][0]-A[x,y][1]<40 for y in range(t,b+1));ink+=d
                if not all(B[x,y]==(0,0,0) for y in range(t+4,b-3)): seen+=d
            r.append((c['text'],round(seen/ink,2) if ink else None))
        print(' ',n,len(r),'mostly readable',sum(v>.5 for _,v in r),'partly',sum(.02<v<=.5 for _,v in r),[(t,v) for t,v in r if v>.02])
