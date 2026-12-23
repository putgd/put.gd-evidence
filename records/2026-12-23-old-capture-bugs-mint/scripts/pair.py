"""pair.py A B Y: where picture B holds what A holds, 64-row strips of the text column, and how the offset moves"""
import sys; import numpy as np; from PIL import Image
Image.MAX_IMAGE_PIXELS=None
f=lambda p: np.asarray(Image.open(p).convert("L")).astype(np.int16)[:,590:1230]
a,b=f(sys.argv[1]),f(sys.argv[2]); q=lambda z:z[::1,::4]
A,B=q(a),q(b); last=0; out=[]
for y in range(0,len(A)-64,64):
    g=A[y:y+64]
    if g.std()<8: continue
    best=None
    for d in sorted(set([last]+list(range(last-8,last+9))),key=lambda v:abs(v-last)):
        if 0<=y+d<=len(B)-64:
            s=float((abs(g-B[y+d:y+d+64])>40).mean())
            if best is None or s<best[0]: best=(s,d)
            if s<.002: break
    if best[0]>.02:
        for d in range(-700,701):
            if 0<=y+d<=len(B)-64 and (abs(g[::8]-B[y+d:y+d+64:8])>40).mean()<.03:
                s=float((abs(g-B[y+d:y+d+64])>40).mean())
                if s<best[0]: best=(s,d)
    if best[0]<=.02:
        if not out or out[-1][1]!=best[1]: out.append([y,best[1],y])
        out[-1][2]=y; last=best[1]
    else: out.append([y,"differs",y]) if not out or out[-1][1]!="differs" else out[-1].__setitem__(2,y)
print(sys.argv[1].split("/")[-2],"in",sys.argv[2].split("/")[-2],[(o[0],o[2],o[1]) for o in out])
