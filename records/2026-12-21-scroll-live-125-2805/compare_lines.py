# Line by line, full width, nothing skipped: where does a saved image differ from a complete capture of the
# same page at the same height? 40 column blocks per line; a line differs if any block's mean is off by more than 25.
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
EV="/home/patrick/work/rv2805/ev"
def F(p):
    a=np.asarray(Image.open(p).convert("L"),dtype=np.float32); w=a.shape[1]//40*40; return a[:,:w].reshape(a.shape[0],40,-1).mean(2)
for page in ("firefox_rows","chromium_rows","papers","sidebar"):
    ref=F(f"{EV}/head/{page}_auto_1/capture.png")
    for b in ("base","head","n8990"):
        for m in ("auto","hand"):
            for i in (1,2):
                a=F(f"{EV}/{b}/{page}_{m}_{i}/capture.png"); n=min(len(a),len(ref)); d=np.abs(a[:n]-ref[:n])
                bad=(d>25).any(1); idx=np.flatnonzero(bad); r=[]
                for y in idx:
                    if r and y-r[-1][1]<=45: r[-1][1]=int(y)
                    else: r.append([int(y),int(y)])
                r=[(s,e,"cols",sorted(set(np.flatnonzero((d[s:e+1]>25).any(0)).tolist()))) for s,e in r]
                print(f"{b:6}{page}_{m}_{i} h={len(a)} lines differing {len(idx)}: {str(r[:6])[:420]}")
