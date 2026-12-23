"""#2730, second half: put.gd's own scrolling of Dolphin with 240 files on Budgie, with nobody touching the mouse."""
import json, time
from pathlib import Path
import numpy as np
from PIL import Image
from tools.lab import lab
from tools.lab.map_suite.app import ready_to_use, start
from tools.lab.map_suite.guest import guest_check
HERE = Path(__file__).resolve().parents[4]
MAKE = r'''mkdir -p "$HOME/rt101-files"; cd "$HOME/rt101-files"; python3 - <<'P'
import random
r = random.Random(2730); a = 'amber birch cedar delta ember fjord grove heron ivory jade kelp lilac maple north olive pearl quartz river slate tidal umber velvet willow yarrow zinc'.split()
n = set()
while len(n) < 240: n.add('%s %s %s' % (r.choice(a), r.choice(a), r.choice(a)))
for x in n: open(x + '.txt', 'w').write(x + '\n')
P
ls | wc -l; command -v dolphin; rpm -q dolphin labwc budgie-desktop; . /etc/os-release; echo "$PRETTY_NAME"'''

def arr(im): return np.asarray(im.convert('RGB')).astype(int)

@guest_check('rt101b.dolphin', packages=('appimage',), timeout=900, checks=())
def dolphin(g):
    ready_to_use(g); start(g); g.put(HERE/'rt_scroll.py'); g.keep('system', g.ssh(MAKE))
    ask = lambda *w, t=300: json.loads(g.ssh('python3 "$HOME/map-check/rt_scroll.py" ' + ' '.join("'%s'" % x for x in w), t).strip().splitlines()[-1])
    g.keep('setup', ask('setup')); g.ask('quit_app'); time.sleep(2); start(g); time.sleep(3)   # its first start opens its own window; now settings are saved
    g.frame('ready'); done = []
    for n in range(1, 6):
        empty = arr(g.screen())
        g.ssh('systemd-run --user --quiet --collect --unit=rt-dolphin-%d dolphin --new-window "$HOME/rt101-files"' % n); time.sleep(7)
        im = g.screen(); a = arr(im); d = abs(a-empty).max(2) > 12; d[:40] = d[-40:] = False
        c = np.where(d.sum(0) > 150)[0]; r = np.where(d.sum(1) > 200)[0]; x0, x1, y0, y1 = int(c.min()), int(c.max()), int(r.min()), int(r.max()); im.save(g.check_out/('run%d-start.png' % n))
        w, h = x1-x0, y1-y0; x, y = x0+int(w*.42), y0+130; rect = [x, y, int(w*.5), h-130-60]
        lab.pointer(g.run, x+rect[2]//2, y+rect[3]//2, *im.size); time.sleep(1)
        out = ask('capture', str(n), json.dumps(rect)); out['window'] = [x0, y0, w, h]; end = arr(g.screen()); g.frame('run%d-end' % n)
        if out['picture']:
            p = arr(Image.open(g.fetch(out['picture'], 'run%d.png' % n))); first = a[y:y+rect[3], x:x+rect[2]]; last = end[y:y+rect[3], x:x+rect[2]]; k = min(rect[3], len(p)); out['size'] = [p.shape[1], len(p)]
            out['topDiff'] = round(float((abs(p[:k]-first[:k]).max(2) > 40).mean()), 4); out['bottomDiff'] = round(float((abs(p[-k:]-last[-k:]).max(2) > 40).mean()), 4)
        g.keep('run%d' % n, out); done.append(out); s = out['inspect']
        print(n, out['window'], rect, out['seconds'], 's', s.get('state'), s.get('endReason'), 'pauses', out.get('pauses'), 'skipped', s.get('framesSkipped'), out.get('size'), out.get('topDiff'), out.get('bottomDiff'), flush=True)
        g.ssh('systemctl --user stop rt-dolphin-%d; true' % n); time.sleep(2)
    return 'ran %d captures' % len(done)
