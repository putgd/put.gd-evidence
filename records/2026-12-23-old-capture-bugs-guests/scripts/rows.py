import numpy as np, sys
from PIL import Image
for n in range(1,6):
    a=np.asarray(Image.open(f"run{n}.png").convert("L")).astype(int)
    icon=(a[:,125:168]>215).mean(1)>.6; e=np.flatnonzero(np.diff(np.r_[0,icon.astype(int),0])); s=[int(y) for y,z in zip(e[::2],e[1::2])]
    tops=[]
    for y in s:
        if not tops or y-tops[-1]>70: tops.append(y)
    lab=[a[t+58:t+104,60:393] for t in tops if t+104<=len(a)]; seen=[]; order=[]
    for l in lab:
        m=[k for k,o in enumerate(seen) if (abs(o-l)>60).mean()<.004]
        if m: order.append(m[0])
        else: seen.append(l); order.append(len(seen)-1)
    gaps=np.diff(tops); back=[(i,order[i-1],order[i]) for i in range(1,len(order)) if order[i]!=order[i-1]+1]
    print(n,a.shape[::-1],"rows",len(order),"different",len(seen),"odd gaps",[(i,int(g)) for i,g in enumerate(gaps) if abs(g-121)>1][:12],"jumps",back[:14])
