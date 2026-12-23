"""The biggest differences of a capture, screen on the left and saved picture on the right. pairs.py OUT FOLDER..."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw
out, *dirs = sys.argv[1:]; rows = []
for d in map(Path, dirs):
    j, r = json.loads((d/'judge.json').read_text()), json.loads((d/'result.json').read_text())
    if 'runs' not in j: continue
    im = Image.open(d/'saved.png').convert('RGB'); vh = r['rect'][3]; F = r['frames']
    for a, b, l, rr, n, found in sorted(j['runs'], key=lambda x: -x[4])[:4]:
        top, bot = max(0, a-60), min(im.height, max(b+60, a+200), a+600)
        k = min(range(len(F)), key=lambda i: abs(F[i]['y']+vh/2-(top+bot)/2)); y = round(F[k]['y']); ref = Image.open(d/f'ref/{k:03}.png')
        x0, x1 = max(0, l-60), min(im.width, max(rr+60, l+500)); p = Image.new('RGB', ((x1-x0)*2+20, bot-top+24), 'red')
        p.paste(ref.crop((x0, top-y, x1, bot-y)), (0, 24)); p.paste(im.crop((x0, top, x1, bot)), (x1-x0+20, 24))
        ImageDraw.Draw(p).text((4, 6), f'{d.name} rows {a}-{b} columns {l}-{rr} n={n} found={found}   LEFT screen   RIGHT saved', fill='white')
        s = min(1, 1900/p.width); rows.append(p.resize((round(p.width*s), round(p.height*s))))
if rows:
    t = Image.new('RGB', (1900, sum(p.height+8 for p in rows))); y = 0
    for p in rows: t.paste(p, (0, y)); y += p.height+8
    t.save(out); print(t.size)
else: print('nothing differs')
