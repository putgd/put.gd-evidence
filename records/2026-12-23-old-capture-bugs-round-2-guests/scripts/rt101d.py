"""#3447: put.gd's own scrolling of the issue's Dolphin folder on Budgie, with two versions in turns and the version it was found with at the end."""
import json, time
from pathlib import Path
import numpy as np
from PIL import Image
from tools.lab import lab
from tools.lab.map_suite.app import ready_to_use, start
from tools.lab.map_suite.guest import guest_check
HERE = Path(__file__).resolve().parents[4]
TAGS = {'10437': 'v26.1223.10437-nightly', '9027': 'v26.1221.9027', '10101': 'v26.1223.10101-nightly'}
ORDER = ['10437', '9027']*5 + ['10101']*3
MAKE = r'''mkdir -p "$HOME/rt101-files"; cd "$HOME/rt101-files"; python3 - <<'P'
import random
r = random.Random(2730); a = 'amber birch cedar delta ember fjord grove heron ivory jade kelp lilac maple north olive pearl quartz river slate tidal umber velvet willow yarrow zinc'.split()
n = set()
while len(n) < 240: n.add('%s %s %s' % (r.choice(a), r.choice(a), r.choice(a)))
for x in n: open(x + '.txt', 'w').write(x + '\n')
P
ls | wc -l; command -v dolphin; rpm -q dolphin labwc budgie-desktop; . /etc/os-release; echo "$PRETTY_NAME"'''

def arr(im): return np.asarray(im.convert('RGB')).astype(int)

@guest_check('rt101d.dolphin', packages=('appimage',), timeout=2000, checks=())
def dolphin(g):
    ready_to_use(g); start(g); g.ask('quit'); g.put(HERE/'rt_scroll.py'); g.keep('system', g.ssh(MAKE)); done = []
    ask = lambda *w, t=300: json.loads(g.ssh('python3 "$HOME/map-check/rt_scroll.py" ' + ' '.join("'%s'" % x for x in w), t).strip().splitlines()[-1])
    def begin(v, log='first'):
        home = '%s/rt-%s' % (g.home, v); g.ssh('mkdir -p %s/config %s/data %s/cache %s/state' % ((home,)*4))
        env = {'XDG_%s_HOME' % k.upper(): '%s/%s' % (home, k) for k in ('config', 'data', 'cache', 'state')}
        return g.ask('start', program='%s/rt-%s.AppImage' % (g.home, v), environment=dict(env, PUTGD_RECORD_DEBUG_LOG='%s/map-check/trace-%s.log' % (g.home, log)))
    for v, tag in TAGS.items():
        p = g.artifact(tag); g.put(p, 'rt-%s.AppImage' % v); g.ssh('mv "$HOME/map-check/rt-%s.AppImage" "$HOME/" && chmod 755 "$HOME/rt-%s.AppImage"' % (v, v))
        begin(v); g.keep('setup-' + v, ask('setup')); g.ask('quit')
    def look(unit, empty):
        g.ssh('systemd-run --user --quiet --collect --unit=%s dolphin --new-window "$HOME/rt101-files"' % unit); time.sleep(7)
        im = g.screen(); a = arr(im); d = abs(a-empty).max(2) > 12; d[:40] = d[-40:] = False
        c = np.where(d.sum(0) > 150)[0]; r = np.where(d.sum(1) > 200)[0]; x0, x1, y0, y1 = int(c.min()), int(c.max()), int(r.min()), int(r.max())
        w, h = x1-x0, y1-y0; x, y = x0+int(w*.42), y0+130; rect = [x, y, int(w*.5), h-130-60]
        lab.pointer(g.run, x+rect[2]//2, y+rect[3]//2, *im.size); time.sleep(1); return im, a, rect, [x0, y0, w, h]
    # the folder as Dolphin itself shows it, one notch at a time, for the comparison afterwards
    time.sleep(2); im, a, rect, window = look('rt-dolphin-ref', arr(g.screen())); x, y, w, h = rect; same = 0; stills = []
    while same < 3 and len(stills) < 150:
        q = g.screen().crop((x, y, x+w, y+h)); same = same+1 if stills and (arr(q) == arr(stills[-1])).all() else 0; stills.append(q)
        for down in (True, False): lab.input_events(g.run, [{'type': 'btn', 'data': {'button': 'wheel-down', 'down': down}}])
        time.sleep(.45)
    (g.check_out/'stills').mkdir()
    for k, q in enumerate(stills): q.save(g.check_out/'stills'/('%03d.png' % k))
    g.keep('stills', dict(count=len(stills), rect=rect)); print('reference', len(stills), 'stills', rect, flush=True)
    g.ssh('systemctl --user stop rt-dolphin-ref; true'); time.sleep(2)
    for n, v in enumerate(ORDER, 1):
        name = 'run%02d-%s' % (n, v); build = begin(v, name)['build']; time.sleep(2); empty = arr(g.screen())
        im, a, rect, window = look('rt-dolphin-%d' % n, empty); im.save(g.check_out/(name+'-start.png'))
        out = ask('capture', name, json.dumps(rect)); out.update(window=window, build=build); g.frame(name+'-end')
        if out['picture']: out['size'] = list(Image.open(g.fetch(out['picture'], name+'.png')).size)
        g.keep(name, out); done.append(out); s = out['inspect']
        try: g.fetch('%s/map-check/trace-%s.log' % (g.home, name), name+'.log')
        except lab.LabError: print('no log')
        print(name, build.get('commitCount'), rect, out['seconds'], 's', out.get('size'), {q: s.get(q) for q in ('state', 'endReason', 'reachedEnd', 'endedLost', 'truncated', 'framesPlaced', 'framesSkipped', 'foundAgain', 'mismatched', 'orderUnsure')}, 'pauses', out.get('pauses'), flush=True)
        g.ssh('systemctl --user stop rt-dolphin-%d; true' % n); g.ask('quit'); time.sleep(1)
    return 'ran %d captures' % len(done)
