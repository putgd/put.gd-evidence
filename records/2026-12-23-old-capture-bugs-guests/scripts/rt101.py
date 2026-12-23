"""#2730: put.gd's own scrolling of a GTK 4 list of 500 rows, with nobody touching the mouse."""
import json, time
from pathlib import Path
import numpy as np
from PIL import Image
from tools.lab import lab
from tools.lab.map_suite.app import ready_to_use, start
from tools.lab.map_suite.guest import guest_check
HERE = Path(__file__).resolve().parents[4]
RUNS = 5

def rows_of(a, n=500):
    """The row number every line of the picture shows in its bar code, or -9."""
    q = a[:, [8+8*k+4 for k in range(15)]]; ok = ((q.min(2) > 200) | (q.max(2) < 60)).all(1); b = q.min(2) > 200
    v = (b[:, 2:13]*(1 << np.arange(10, -1, -1))).sum(1); frame = b[:, 0] & ~b[:, 1] & ~b[:, 13] & b[:, 14]
    return np.where(ok & frame, v, -9)

def judge(path):
    a = np.asarray(Image.open(path).convert('RGB')).astype(int); v = rows_of(a); y = np.arange(len(a)); want = y//40; inside = ((y % 40) >= 8) & ((y % 40) < 32)
    ticks = np.zeros(len(a), bool)
    for t in range(6):
        k = ((want.astype(np.uint64)+2698)*2654435761) & 0xFFFFFFFF
        c = np.stack([(k >> np.uint64(t*4)) & 255, (k >> np.uint64(t*3+5)) & 255, (want*37+t*53) & 255], 1).astype(int); ticks |= abs(a[:, 145+t*18+6]-c).max(1) > 6
    mid = ((y % 40) >= 10) & ((y % 40) < 30); bad = np.where(inside & (v != want))[0]
    return dict(size=[a.shape[1], a.shape[0]], rows=int(len(set(v[v >= 0]))), wrongLines=int(len(bad)), checkedLines=int(inside.sum()), firstWrong=bad[:5].tolist(), wrongColours=int((ticks & mid).sum()), lastRow=int(v[v >= 0][-1]) if (v >= 0).any() else None)

def content(g):
    """Where the list is on the screen: its first row's bar code starts 8 px from its left edge."""
    a = np.asarray(g.screen()).astype(int); bg = (abs(a-[33, 36, 48]).max(2) <= 3) | (abs(a-[48, 51, 69]).max(2) <= 3)
    ys, xs = np.where(bg); cols = np.bincount(xs, minlength=a.shape[1]); lines = np.bincount(ys, minlength=a.shape[0])
    c = np.where(cols > 250)[0]; r = np.where(lines > 500)[0]
    return int(c.min()), int(r.min()), int(np.ptp(c))+1, int(np.ptp(r))+1

@guest_check('rt101.scroll', packages=('deb', 'appimage'), timeout=1500, checks=())
def scroll(g):
    ready_to_use(g); start(g); g.put(HERE/'rt_scroll.py'); g.put(HERE/'gtk4_ruler.py')
    ask = lambda *w, t=300: json.loads(g.ssh('python3 "$HOME/map-check/rt_scroll.py" ' + ' '.join("'%s'" % x for x in w), t).strip().splitlines()[-1])
    g.keep('setup', ask('setup')); g.ask('quit_app'); time.sleep(2); start(g); time.sleep(3)   # its first start opens its own window; now settings are saved
    g.frame('ready'); g.keep('system', g.ssh('gnome-shell --version; . /etc/os-release; echo "$PRETTY_NAME"; uname -r; dpkg-query -W libgtk-4-1 putgd'))
    done = []
    for n in range(1, RUNS+1):
        g.ssh('systemd-run --user --quiet --collect --unit=rt-ruler-%d python3 "$HOME/map-check/gtk4_ruler.py" --rows 500 --size 1037,582 --log "$HOME/map-check/ruler-%d.jsonl"' % (n, n))
        time.sleep(4); g.leave_overview(); time.sleep(1); x, y, w, h = content(g); g.frame('run%d-start' % n)
        size = g.screen().size; lab.pointer(g.run, x+w//2, y+h//2, *size)
        for down in (True, False): lab.pointer(g.run, x+w//2, y+h//2, *size, down=down); time.sleep(.1)
        time.sleep(1); g.frame('run%d-start' % n)
        shown = rows_of(np.asarray(g.screen()).astype(int)[y:y+h, x:x+w]); g.expect_lab(set(range(10)) <= set(shown.tolist()), 'the list is covered')
        out = ask('capture', str(n), json.dumps([x, y, w, h]))
        if out['picture']: out['judge'] = judge(g.fetch(out['picture'], 'run%d.png' % n))
        g.fetch(g.home+'/map-check/ruler-%d.jsonl' % n, 'run%d-ruler.jsonl' % n); g.frame('run%d-end' % n); g.keep('run%d' % n, out); done.append(out)
        s = out['inspect']; print(n, [x, y, w, h], out['seconds'], 's', s.get('state'), s.get('endReason'), 'pauses', out.get('pauses'), 'skipped', s.get('framesSkipped'), out.get('judge'), flush=True)
        g.ssh('systemctl --user stop rt-ruler-%d; true' % n); time.sleep(1.5)
    return 'ran %d captures' % len(done)
