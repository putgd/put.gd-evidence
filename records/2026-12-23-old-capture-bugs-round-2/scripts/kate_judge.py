"""Compare every line of each Kate picture with stills of the same window. kate_judge.py DIR SCALE"""
import sys, json, glob
import numpy as np
from pathlib import Path
from PIL import Image
d = Path(sys.argv[1]); sc = float(sys.argv[2]); lh = 18*sc; load = lambda p: np.asarray(Image.open(p).convert("RGB")).astype(int)
X0, G1, D1, X1 = [round(v*sc) for v in (50, 78, 111, 700)]      # line numbers | first digit | rest of the text (the caret line is line 1)
st = [load(d/f"still-{i}.png") for i in range(6)]
top = round(152*sc); W = st[0].shape[1]
bot = next(y for y in range(round(860*sc) if sc == 1 else 700, W) if (np.abs(st[0][y, 60:600]-[0xef, 0xf0, 0xf1]).max() < 12))   # start of the bottom tool bar
def dark(a): return a.min(2) < 215
def diff(a, b, t=90): return int((np.abs(a-b).max(2) > t).sum())
# where does every line stand in the stills? line i in still s at top + i*lh - off(s)
offs = []; ref = {}
for s, a in enumerate(st):
    if s == 0: offs.append(0.)
    else:
        p = st[s-1]; h = 6*round(lh)
        def cost(dy): n = min(h*3, bot-4-(top+4+dy)); return diff(p[top+4+dy:top+4+dy+n, X0:X1], a[top+4:top+4+n, X0:X1])/n if n > 3*lh else 10**9
        offs.append(offs[-1]+min(range(0, 640), key=cost))
last = offs[-1]
# the end of the page can stand on a part of a line: find it exactly
def cells(a, y): y = round(y); h = int(lh); return [a[y:y+h, X0:G1+round(4*sc)], a[y:y+h, round(101*sc):D1], a[y:y+h, D1:X1]]
for i in range(1, 110):
    for s, a in enumerate(st):
        y = top+i*lh-offs[s]
        if y >= top and y+lh <= bot-2: ref.setdefault(i, cells(a, y)); break
print("offsets", offs, "lines with a reference", len(ref), "bottom", bot, flush=True)
def ink(c): return np.abs(c-np.median(c.reshape(-1, 3), 0)).max(1 if c.ndim == 2 else 2) > 45
def there(got, want):      # the share of the reference's ink that the picture has within one pixel
    w, g = ink(want), ink(got); n = np.zeros_like(g)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1): n |= np.roll(np.roll(g, dy, 0), dx, 1)
    return (w & n).sum()/max(1, w.sum())
def spans(v):
    o = []
    for i in v:
        if o and i == o[-1][1]+1: o[-1][1] = i
        else: o.append([i, i])
    return " ".join(f"{x}-{y}" if x != y else str(x) for x, y in o) or "none"
for p in sorted(d.glob("*/artifact.png")):
    a = load(p); gone = [[], [], []]
    for i, r in ref.items():
        for c in range(3):
            q = cells(a, top+i*lh)[c]
            if q.shape != r[c].shape or there(q, r[c]) < (.85 if c else .6): gone[c].append(i+1)
    print(p.parent.name, "size", a.shape[1::-1], "expected height", st[0].shape[0]+round(last), "| line numbers missing:", len(gone[0]), "lines", spans(gone[0]), "| first digit missing or cut:", len(gone[1]), "lines", spans(gone[1]), "| rest of the line damaged:", len(gone[2]), "lines", spans(gone[2]), flush=True)
