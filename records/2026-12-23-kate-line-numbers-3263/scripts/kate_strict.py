"""Every line of a Kate picture against the window's own screenshots, in pieces 8 px wide: a piece is lost when the picture has less than 60% of its ink within one pixel. kate_strict.py RUN.."""
import sys, json
import numpy as np
from pathlib import Path
from PIL import Image
load = lambda p: np.asarray(Image.open(p).convert("RGB")).astype(int)
OFF = {1.0: [0, 432, 864, 1170], 1.25: [0, 540, 1080, 1620, 1733]}
def ink(a, bg): return np.abs(a-bg).max(2) > 45
def spans(v):
    o = []
    for i in v:
        if o and i == o[-1][1]+1: o[-1][1] = i
        else: o.append([i, i])
    return " ".join(f"{x}-{y}" if x != y else str(x) for x, y in o) or "none"
for r in sys.argv[1:]:
    d = Path(r); n = d.name.split("-")[-1]; sc = float(d.name.split("-")[1]); lh = 18*sc; top = round(152*sc); bot = 993 if sc == 1 else 971; h = int(lh)
    X0, G1, D0, D1, X1 = [round(v*sc) for v in (48, 80, 102, 111, 700)]
    st = [load(d/f"still-{i}.png") for i in range(len(OFF[sc]))]; a = load(d/n/"artifact.png"); lost = {"numbers": [], "first digit": [], "text": []}; pieces = 0; extra = []
    for i in range(1, 110):
        for s, o in enumerate(OFF[sc]):
            y = top+i*lh-o
            if y >= top and y+lh <= bot-2: break
        else: continue
        Y, y = round(top+i*lh), round(y); hit = set()
        for x in range(X0, X1, 8):
            if G1 <= x < D0-8: continue
            w = st[s][y:y+h, x:x+8]; g = a[max(0, Y-1):Y+h+1, x-1:x+9]; bg = np.median(st[s][y:y+h, (x if x >= D0-8 else X0):(x+8 if x >= D0-8 else G1)].reshape(-1, 3), 0) if x < D0-8 else np.array([255, 255, 255])
            wi = ink(w, bg)
            if wi.sum() < 4: continue
            gi = ink(g, bg)
            if gi.shape != (h+2, 10): continue
            near = np.zeros_like(wi)
            for dy in range(3):
                for dx in range(3): near |= gi[dy:dy+h, dx:dx+8]
            if (wi & near).sum() < .6*wi.sum(): pieces += 1; hit.add("numbers" if x < G1 else "first digit" if x+4 < D1 else "text")
        for q in hit: lost[q].append(i+1)
    print(d.name, a.shape[1::-1], "|", " | ".join(f"{q}: {len(v)} lines {spans(v)}" for q, v in lost.items()), "| pieces lost", pieces, flush=True)
