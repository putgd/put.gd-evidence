"""Parts of saved pictures side by side. side.py OUT x0 x1 y0 y1 FOLDER..."""
import sys
from PIL import Image
out, x0, x1, y0, y1, *d = sys.argv[1:]; b = tuple(map(int, (x0, y0, x1, y1))); p = [Image.open(f'{q}/saved.png').convert('RGB').crop(b) for q in d]
w = b[2]-b[0]; s = Image.new('RGB', ((w+16)*len(p)-16, b[3]-b[1]), 'red')
for i, q in enumerate(p): s.paste(q, (i*(w+16), 0))
s.save(out)
