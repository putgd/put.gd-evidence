"""#3447: put.gd's own scrolling of the issue's Dolphin folder on Budgie, with two versions in turns and the version it was found with at the end."""
import json, time
from pathlib import Path
import numpy as np
from PIL import Image
from tools.lab import lab
from tools.lab.map_suite.app import install_file, start, with_companion
from tools.lab.map_suite.guest import guest_check
HERE = Path(__file__).resolve().parents[4]
TAGS = {'10437': 'v26.1223.10437-nightly', '9027': 'v26.1221.9027', '10101': 'v26.1223.10101-nightly'}
ORDER = ['10437', '9027']*5 + ['10101']
RECT = [576, 176, 393, 443]     # the issue's own area: the files, without Dolphin's side bar, scrollbar and status line
MAKE = r'''mkdir -p "$HOME/rt101-files"; cd "$HOME/rt101-files"; python3 - <<'P'
import random
r = random.Random(2730); a = 'amber birch cedar delta ember fjord grove heron ivory jade kelp lilac maple north olive pearl quartz river slate tidal umber velvet willow yarrow zinc'.split()
n = set()
while len(n) < 240: n.add('%s %s %s' % (r.choice(a), r.choice(a), r.choice(a)))
for x in n: open(x + '.txt', 'w').write(x + '\n')
P
ls | wc -l; command -v dolphin; rpm -q dolphin labwc budgie-desktop; . /etc/os-release; echo "$PRETTY_NAME"'''

def arr(im): return np.asarray(im.convert('RGB')).astype(int)

@guest_check('rt101f.dolphin', packages=('appimage',), timeout=2000, checks=())
def dolphin(g):
    install_file(g); with_companion(g); start(g); g.ask('quit'); g.put(HERE/'rt_scroll.py'); g.keep('system', g.ssh(MAKE)); done = []
    ask = lambda *w, t=300: json.loads(g.ssh('python3 "$HOME/map-check/rt_scroll.py" ' + ' '.join("'%s'" % x for x in w), t).strip().splitlines()[-1])
    def begin(v, log='first'):
        home = '%s/rt-%s' % (g.home, v); g.ssh('mkdir -p %s/config %s/data %s/cache %s/state' % ((home,)*4))
        env = {'XDG_%s_HOME' % k.upper(): '%s/%s' % (home, k) for k in ('config', 'data', 'cache', 'state')}
        return g.ask('start', program='%s/rt-%s.AppImage' % (g.home, v), environment=dict(env, PUTGD_RECORD_DEBUG_LOG='%s/map-check/trace-%s.log' % (g.home, log)))
    for v, tag in TAGS.items():
        p = g.artifact(tag); g.put(p, 'rt-%s.AppImage' % v); g.ssh('mv "$HOME/map-check/rt-%s.AppImage" "$HOME/" && chmod 755 "$HOME/rt-%s.AppImage"' % (v, v))
        begin(v); g.keep('setup-' + v, ask('setup')); g.ask('quit')
    def look(unit, first=None):
        g.ssh('for i in $(seq 1 150); do busctl --user call org.freedesktop.Notifications /org/freedesktop/Notifications org.freedesktop.Notifications CloseNotification u $i >/dev/null 2>&1; done; true')
        g.ssh('systemd-run --user --quiet --collect --unit=%s dolphin --new-window "$HOME/rt101-files"' % unit); time.sleep(6); x, y, w, h = RECT; lab.pointer(g.run, x+w//2, y+h//2, 1280, 800); time.sleep(1)
        for _ in range(20):       # nothing may lie over the area: it has to look exactly like the first still
            im = g.screen(); a = arr(im)[y:y+h, x:x+w]; wrong = 0 if first is None else int((abs(a-first).max(2) > 12).sum())
            if not wrong: break
            time.sleep(2)
        return im, wrong
    # the folder as Dolphin itself shows it, one notch at a time, for the comparison afterwards
    time.sleep(2); look('rt-dolphin-ref'); rect = RECT; x, y, w, h = rect; same = 0; stills = []
    while same < 3 and len(stills) < 150:
        q = g.screen().crop((x, y, x+w, y+h)); same = same+1 if stills and (arr(q) == arr(stills[-1])).all() else 0; stills.append(q)
        for down in (True, False): lab.input_events(g.run, [{'type': 'btn', 'data': {'button': 'wheel-down', 'down': down}}])
        time.sleep(.45)
    (g.check_out/'stills').mkdir()
    for k, q in enumerate(stills): q.save(g.check_out/'stills'/('%03d.png' % k))
    g.keep('stills', dict(count=len(stills), rect=rect)); print('reference', len(stills), 'stills', rect, flush=True)
    g.ssh('systemctl --user stop rt-dolphin-ref; true'); time.sleep(2)
    for n, v in enumerate(ORDER, 1):
        name = 'run%02d-%s' % (n, v); build = begin(v, name)['build']; time.sleep(2)
        im, wrong = look('rt-dolphin-%d' % n, arr(stills[0])); im.save(g.check_out/(name+'-start.png'))
        g.expect_lab(not wrong, 'something lies over the files: %d pixels' % wrong); out = ask('capture', name, json.dumps(rect)); out.update(build=build); g.frame(name+'-end')
        if out['picture']: out['size'] = list(Image.open(g.fetch(out['picture'], name+'.png')).size)
        g.keep(name, out); done.append(out); s = out['inspect']
        try: g.fetch('%s/map-check/trace-%s.log' % (g.home, name), name+'.log')
        except lab.LabError: print('no log')
        print(name, build.get('commitCount'), rect, out['seconds'], 's', out.get('size'), {q: s.get(q) for q in ('note', 'recovered', 'state', 'endReason', 'reachedEnd', 'endedLost', 'truncated', 'framesPlaced', 'framesSkipped', 'foundAgain', 'mismatched', 'orderUnsure')}, 'pauses', out.get('pauses'), flush=True)
        g.ssh('systemctl --user stop rt-dolphin-%d; true' % n); g.ask('quit'); time.sleep(1)
    return 'ran %d captures' % len(done)
