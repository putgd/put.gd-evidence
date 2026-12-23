"""The same rows of a page as the screen showed them (assembled from its frames) and in saved pictures. crop3.py OUT x0 x1 y0 y1 FOLDER..."""
import json, sys
from pathlib import Path
from PIL import Image
out, x0, x1, y0, y1, *dirs = sys.argv[1:]; x0, x1, y0, y1 = map(int, (x0, x1, y0, y1)); parts = []
for n, d in enumerate(map(Path, dirs)):
    r = json.loads((d/'result.json').read_text()); vh = r['rect'][3]; F = r['frames']
    if n == 0:
        page = Image.new('RGB', (x1-x0, y1-y0))
        for y in range(y0, y1, 40):
            k = min(range(len(F)), key=lambda i: abs(F[i]['y']+vh*.6-y-20)); t = y-round(F[k]['y'])
            page.paste(Image.open(d/f'ref/{k:03}.png').crop((x0, t, x1, t+40)), (0, y-y0))
        parts.append(page)
    parts.append(Image.open(d/'saved.png').convert('RGB').crop((x0, y0, x1, y1)))
w = x1-x0; s = Image.new('RGB', ((w+16)*len(parts)-16, y1-y0), 'red')
for i, p in enumerate(parts): s.paste(p, (i*(w+16), 0))
s.save(out)
