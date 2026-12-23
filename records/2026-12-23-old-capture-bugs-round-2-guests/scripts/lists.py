"""Where do the saved lists differ from the page? lists.py DIR   (any difference over 4 of 255; the bar's corner and the pointer are named separately)"""
import sys, re, glob, numpy as np
from pathlib import Path
from PIL import Image
d=Path(sys.argv[1]); load=lambda p: np.asarray(Image.open(p).convert('RGB')).astype(int)
for p in sorted(d.glob('*.png')):
    m=re.fullmatch(r'(plain60|plain100|sticky60)-\d+|card(\d+)-\d+', p.stem)
    if not m: continue
    case=m[1] or 'plain100'; r=load(d/(case+'-reference.png')); a=load(p); k=min(len(a),len(r)); bad=np.abs(a[:k]-r[:k]).max(2)>4
    corner=np.zeros_like(bad); 
    if len(a)==len(r) and case!='sticky60': corner[len(r)-90:, a.shape[1]*2//5:]=1
    pt=np.zeros_like(bad); cy,cx=(800 if case=='plain100' else 720)//2, a.shape[1]//2; pt[cy-4:cy+30, cx-6:cx+24]=1
    rest=bad&~corner&~pt; ys,xs=np.where(rest); rows=sorted(set(((ys-(40 if case=='sticky60' else 0))//40).tolist())); cols=np.flatnonzero(rest.sum(0)>20)
    print(p.stem, a.shape[1::-1], 'of', r.shape[1::-1], '| under the bar', int((bad&corner).sum()), '| at the pointer', int((bad&pt&~corner).sum()), '| elsewhere', len(ys), 'rows', len(rows), (rows[0], rows[-1]) if rows else '', 'columns', (int(cols[0]), int(cols[-1])) if len(cols) else '', 'lines', (int(ys.min()), int(ys.max())) if len(ys) else '')
