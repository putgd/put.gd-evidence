"""Compare saved Dolphin pictures with stills of the same folder. judge.py DIR   (DIR/stills/*.png, DIR/run*.png)"""
import sys, json
from pathlib import Path
import numpy as np
from PIL import Image
D = Path(sys.argv[1]); load = lambda p: np.asarray(Image.open(p).convert('L')).astype(int)
near = lambda a, b: float((np.abs(a-b) > 40).mean())      # the share of pixels that differ clearly
st = [load(p) for p in sorted((D/'stills').glob('*.png'))]; H = len(st[0])
ref = st[0]; pos = [0]
for a, b in zip(st, st[1:]):                              # how far did this notch move the folder?
    c = sorted((near(a[d:], b[:H-d]), d) for d in range(0, H-60)); d = 0 if (a == b).all() else c[0][1]
    if c[0][0] > .01: print('unsure step', len(pos), c[:3])
    pos.append(pos[-1]+d); new = pos[-1]+H-len(ref)
    if new > 0: ref = np.vstack([ref, b[H-new:]])
Image.fromarray(ref.astype('uint8')).save(D/'reference.png')
def rows(a):
    icon = (a[:, 125:168] > 215).mean(1) > .6; e = np.flatnonzero(np.diff(np.r_[0, icon.astype(int), 0])); t = []
    for y in e[::2]:
        if not t or y-t[-1] > 70: t.append(int(y))
    return t
R = rows(ref); cell = lambda a, t: a[t:t+100, 5:-5]
print('reference', ref.shape[::-1], 'steps', sorted(set(np.diff(pos).tolist())), 'rows of files', len(R), 'gaps', sorted(set(np.diff(R).tolist())))
want = [cell(ref, t) for t in R]
for p in sorted(D.glob('run*.png')):
    if p.stem.endswith(('-start', '-end')): continue
    a = load(p); got = []
    for t in rows(a):
        c = cell(a, t)
        if len(c) < 100: got.append(None); continue
        s = sorted((min(near(c[2+o:98+o], w[2:98]) for o in (-1, 0, 1)), i) for i, w in enumerate(want) if len(w) == 100)
        got.append(s[0][1] if s[0][0] < .01 else None)
    known = [g for g in got if g is not None]; rep = {i: known.count(i) for i in set(known) if known.count(i) > 1}
    back = [(k, x, y) for k, (x, y) in enumerate(zip(known, known[1:])) if y != x+1]
    off = json.loads((D/(p.stem+'.json')).read_text())['rect'][1]-json.loads((D/'stills.json').read_text())['rect'][1]; r = ref[off:]     # this capture's area began OFF lines lower
    k = min(len(a), len(r)); d = np.abs(a[:k]-r[:k]) > 40; bad = d.sum(1) > 3; e = np.flatnonzero(np.diff(np.r_[0, bad.astype(int), 0])); runs = []
    for x, y in zip(e[::2].tolist(), e[1::2].tolist()):
        if runs and x-runs[-1][1] < 25: runs[-1][1] = y
        else: runs.append([x, y])
    print(p.stem, 'height', len(a), 'of', len(r), '| area starts', off, 'lower | rows', len(got), 'of', len(R), '| damaged or cut', got.count(None), '| more than once', len(rep), 'rows,', sum(rep.values())-len(rep), 'extra', rep, '| not found whole', sorted(set(range(len(R)))-set(known)), '| breaks', len(back), '| lines that differ', int(bad.sum()), 'in', len(runs), 'places', runs[:12], flush=True)
