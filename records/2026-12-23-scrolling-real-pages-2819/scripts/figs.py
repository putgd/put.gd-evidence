"""Pictures for the report: figs.py makes labelled side-by-sides from saved pictures and the screen. """
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import glob
font = next(iter(glob.glob('/run/current-system/sw/share/X11/fonts/DejaVuSans.ttf')+glob.glob('/nix/store/*dejavu*/share/fonts/truetype/DejaVuSans.ttf')), None)
F = ImageFont.truetype(font, 20) if font else ImageFont.load_default(20)
def page(d, x0, x1, y0, y1, shift=0):
    d = Path(d); r = json.loads((d/'result.json').read_text()); vh = r['rect'][3]; f = r['frames']; o = Image.new('RGB', (x1-x0, y1-y0))
    for y in range(y0, y1, 20):
        k = min(range(len(f)), key=lambda i: abs(f[i]['y']+shift+vh*.55-y-10)); t = y-round(f[k]['y'])-shift
        o.paste(Image.open(d/f'ref/{k:03}.png').crop((x0, t, x1, t+20)), (0, y-y0))
    return o
def saved(d, x0, x1, y0, y1): return Image.open(Path(d)/'saved.png').convert('RGB').crop((x0, y0, x1, y1))
def fig(out, parts, scale=1.0):
    p = [(t, i.resize((round(i.width*scale), round(i.height*scale)), Image.LANCZOS) if scale != 1 else i) for t, i in parts]
    s = Image.new('RGB', (sum(i.width for _, i in p)+24*(len(p)-1), p[0][1].height+38), (240, 240, 240)); g = ImageDraw.Draw(s); x = 0
    for t, i in p: g.text((x+6, 7), t, (20, 20, 20), F); s.paste(i, (x, 38)); x += i.width+24
    s.save(out, optimize=True); print(out, s.size)
