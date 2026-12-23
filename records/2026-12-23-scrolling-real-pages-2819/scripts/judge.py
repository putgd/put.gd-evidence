"""Compare a saved picture with what the screen showed of the page. judge.py FOLDER... ; writes judge.json, wrong.png and small.png."""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
CH, CW = 16, 60                      # a cell
def grey(i): return np.asarray(i.convert('L').filter(ImageFilter.GaussianBlur(1)), np.int16)
def judge(d):
    r = json.loads((d/'result.json').read_text())
    if 'frames' not in r or not (d/'saved.png').exists(): return {'folder': d.name, 'error': r.get('error', 'nothing saved')}
    im = Image.open(d/'saved.png').convert('RGB'); S = grey(im); H, W = S.shape; vh = r['rect'][3]; F = r['frames']
    # A pane inside the page that takes the wheel first makes the picture longer by its own way: find that shift from the picture.
    shift = 0
    if r['page'] == 'keychron':
        votes = []
        for k in range(2, len(F)-1):
            y = round(F[k]['y']); R = grey(Image.open(d/f'ref/{k:03}.png'))[vh//4:vh*3//4:4, 100:-100:12]
            if R.std() < 12: continue
            best = min(((float((np.abs(S[y+s+vh//4:y+s+vh*3//4:4, 100:-100:12]-R) > 40).mean()), s) for s in range(0, 1800) if y+s+vh*3//4 <= H), default=None)
            if best: votes.append((round(best[0], 3), best[1], y))
        good = [s for q, s, _ in votes if q < .2]; shift = max(set(good), key=good.count) if good else 0
        print(d.name, 'shift', shift, votes, flush=True); r['votes'] = votes
        F = [dict(f, y=f['y']+shift) for f in F]
    cells = wrong = 0; bands = []; seen = np.zeros(H, bool); cols = np.zeros(-(-W//CW), int); colsall = cols.copy()
    for k, f in enumerate(F):
        R = grey(Image.open(d/f'ref/{k:03}.png')); y = round(f['y'])
        ok = np.ones((vh, W), bool)
        for _, _, l, t, w, h in f['pinned']:
            if min(w, W)*min(h, vh) > .6*W*vh: continue      # an empty layer over the whole page
            ok[max(0, t):max(0, t+h), max(0, l):max(0, l+w)] = False
        a, b = (0 if k == 0 else vh//4), (vh if k == len(F)-1 else vh*3//4)
        for t in range(a, b-CH+1, CH):
            if y+t+CH > H: break
            seen[y+t:y+t+CH] = True; bad = np.abs(S[y+t:y+t+CH]-R[t:t+CH]) > 40; line = []
            for c in range(0, W, CW):
                m = ok[t:t+CH, c:c+CW]
                if m.mean() < .9: continue
                cells += 1; colsall[c//CW] += 1
                if bad[:, c:c+CW][m].mean() > .06: wrong += 1; line.append(c); cols[c//CW] += 1
            if line: bands.append([y+t, k, t, len(line), min(line), max(line)+CW])
    # Runs of wrong rows, and where the picture has them instead.
    runs = []
    for q in bands:
        if runs and q[0]-runs[-1]['to'] <= CH*3 and q[1] - runs[-1]['k'] <= 1: runs[-1].update(to=q[0]+CH, k=q[1]); runs[-1]['n'] += q[3]; runs[-1]['l'] = min(runs[-1]['l'], q[4]); runs[-1]['r'] = max(runs[-1]['r'], q[5])
        else: runs.append({'from': q[0], 'to': q[0]+CH, 'k': q[1], 'n': q[3], 'l': q[4], 'r': q[5]})
    runs = [x for x in runs if x['n'] >= 3]
    for x in sorted(runs, key=lambda x: -x['n'])[:12]:
        k = x['k']; y = round(F[k]['y']); R = grey(Image.open(d/f'ref/{k:03}.png')); t = max(0, min(vh-96, x['from']-y)); piece = R[t:t+96, x['l']:x['r']][:, ::4]
        if piece.std() < 4: continue
        T = S[:, x['l']:x['r']][:, ::4]; best = min(((int(np.abs(T[s:s+96:4]-piece[::4]).mean()*10), s-(y+t)) for s in range(max(0, y+t-1500), min(H-96, y+t+1500))), default=None)
        x['found'] = best
    if runs:
        x = max(runs, key=lambda x: x['n']); k = x['k']; y = round(F[k]['y']); ref = Image.open(d/f'ref/{k:03}.png'); two = Image.new('RGB', (W*2+20, vh), 'red'); two.paste(ref, (0, 0)); two.paste(im.crop((0, y, W, y+vh)), (W+20, 0)); two.resize((W*2//2, vh//2)).save(d/'wrong.png')
    n = max(1, -(-H//4000)); small = Image.new('RGB', ((W//5+10)*n, 800), 'red')
    for i in range(n): p = im.crop((0, i*4000, W, min(H, i*4000+4000))); small.paste(p.resize((W//5, max(1, p.height//5))), (i*(W//5+10), 0))
    small.save(d/'small.png')
    end = r['end']; v = r['inspect']; v = v.get('result') or v; tall = r['after']['tall']; first = r['before']['tall']
    hs = sorted({h for _, _, h in r['log']})
    return {'folder': d.name, 'size': [W, H], 'expected': round(end['y'])+vh+shift, 'pageTall': [first, end['tall'], tall], 'heightsDuring': [hs[0], hs[-1], len(hs)] if hs else None,
            'shift': shift, 'cells': cells, 'wrong': wrong, 'share': round(100*wrong/max(1, cells), 2), 'unseen': int((~seen).sum()), 'runs': [[x['from'], x['to'], x['l'], x['r'], x['n'], x.get('found')] for x in runs][:14], 'nruns': len(runs),
            'end': {q: v.get(q) for q in ('endReason', 'mismatched', 'foundAgain', 'orderUnsure', 'endedLost', 'framesPlaced', 'framesSkipped', 'truncated', 'reachedEnd', 'hiddenRows', 'note')}, 'paused': r.get('paused')}
for d in map(Path, sys.argv[1:]):
    j = judge(d); (d/'judge.json').write_text(json.dumps(j)); print(json.dumps(j), flush=True)
