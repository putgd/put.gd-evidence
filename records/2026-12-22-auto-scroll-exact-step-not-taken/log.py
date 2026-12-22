# log.py : page.raw from the right picture, and frames.txt from the log: t sum hint uncertainty status offset position
import re
from PIL import Image
i = Image.open('saved-right.png').convert('RGBA'); r, g, b, a = i.split()
open('page.raw', 'wb').write(b'%d %d\n' % i.size + Image.merge('RGBA', (b, g, r, a)).tobytes())
sums = {}; out = open('frames.txt', 'w')
for l in open('trace.log'):
    if m := re.search(r'tap buffer: t=(\d+) sum=(\d+)', l): sums[m[1]] = m[2]
    if m := re.search(r'scroll track: t=(\d+) (\w+) offset (-?\d+) position (-?\d+) .*hint (?:(-?\d+)±(\d+)|none)', l):
        out.write(f"{m[1]} {sums.get(m[1], -1)} {m[5] or 0} {m[6] or -1} {m[2]} {m[3]} {m[4]}\n")
