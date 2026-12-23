"""m.py read ENGINE PAGES OUT          recognize + match with b0's driver, keep the words
m.py replay DRIVER WORDS OUT         match saved words with another driver
m.py score PAGES RESULTS             sheets: addresses left readable, harmless cells touched
m.py diff PAGES A B                  cells whose state differs; for pictures without a truth, the matches that differ"""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
R = Path(os.environ.get('R3001', Path.home() / 'work/r3001')); P = {'all': ['email', 'phone', 'ip', 'card', 'key'], 'email': ['email']}
if os.environ.get('P_EMAIL'): P = {'email': ['email']}
def drive(driver, engine, jobs, out, n):
    cmd = ['nice', str(driver), '--helper', str(R/'pkg/root/usr/bin/putgd-ocr'), '--data', os.environ.get('TD', '/usr/share/tesseract/tessdata'), '--build-json', str(R/'pkg/root/usr/share/putgd/build-info.json'), '--engine', engine]
    def one(k):
        q = subprocess.run(cmd, input=''.join(json.dumps(j) + '\n' for j in jobs[k::n]), capture_output=True, text=True)
        if q.returncode: print('driver', q.returncode, q.stderr[-400:])
        return q.stdout
    with ThreadPoolExecutor(n) as ex: t = ''.join(ex.map(one, range(n)))
    assert not Path(out).exists(), 'results exist already'
    Path(out).write_text(t); return [json.loads(l) for l in t.splitlines()]
def job(i, image): return dict(id=i, image=str(image), login='', realName='', terms=[], profiles=P)
def load(p):
    d = {}
    for l in open(p):
        r = json.loads(l); k = 'oracle' if 'oracle' in r else 'ocr'
        d[r['id']] = dict(r, m=r.get(k) or {})
    base = Path(p).with_name('-'.join(Path(p).stem.split('-')[:2]) + '.jsonl')
    if base != Path(p) and base.exists():
        for l in open(base):
            r = json.loads(l)
            if r['id'] in d: d[r['id']]['words'] = r.get('words', [])
    return d
def rects(r, prof='email'): return [b[0] for q in r['m'][prof]['matches'] for b in q['marks']]
def cells(pages, res, prof='email'):
    from PIL import Image
    import numpy as np
    for f in sorted(Path(pages).glob('*.truth.json')):
        i = f.name[:-11]
        if i not in res: continue
        a = np.asarray(Image.open(f.with_name(i + '.png')).convert('RGB')).astype(int)
        red = (a[..., 0] - a[..., 1] > 40) & (a[..., 0] - a[..., 2] > 40)
        ink = (a.sum(2) < 480) & ~red; seen = ink.copy()
        for x, y, w, h in rects(res[i], prof): seen[max(0, y):y + h, max(0, x):x + w] = False
        for c in json.loads(f.read_text())['cells']:
            x0, y0, x1, y1 = c['box']; t = ink[y0:y1, x0:x1].sum()
            if t: yield i, c, seen[y0:y1, x0:x1].sum() / t
def near(r, box):
    x0, y0, x1, y1 = box
    return ' '.join(w[0] for w in r.get('words', []) if w[2] < y1 - 3 and w[2] + w[4] > y0 + 3 and w[1] < x1 and w[1] + w[3] > x0)
if __name__ == '__main__':
    c, a = sys.argv[1], sys.argv[2:]
    if c == 'read':
        im = sorted(Path(a[1]).glob('*.png')); r = drive(R/'b0/driver', a[0], [job(p.stem, p) for p in im], a[2], int(os.environ.get('N', '1')))
        print(len(r), 'of', len(im), 'errors', sum('ocr' not in x for x in r))
    if c == 'replay':
        old = [json.loads(l) for l in open(a[1])]
        jobs = [dict(job(r['id'], r['image']), words=r['words'], oracleOnly=True) for r in old if r.get('words')]
        r = drive(a[0], 'paddle', jobs, a[2], 1); print(len(r), 'of', len(jobs))
    if c == 'score':
        res = load(a[1]); n = left = part = 0; bad = {}; tot = {}
        for i, q, s in cells(a[0], res):
            if q['kind'] == 'email':
                n += 1; left += s > .5; part += .02 < s <= .5
                if s > .02 and '-v' in a: print(i, round(s, 2), q['text'], '|', near(res[i], q['box']))
            else:
                tot[q['kind']] = tot.get(q['kind'], 0) + 1
                if s < .98:
                    bad[q['kind']] = bad.get(q['kind'], 0) + 1
                    if '-h' in a: print('  touched', i, round(1 - s, 2), q['text'], '|', near(res[i], q['box']))
        print(f'{a[1]}: addresses {n}, mostly readable {left}, partly {part}; harmless touched {bad} of {tot}')
