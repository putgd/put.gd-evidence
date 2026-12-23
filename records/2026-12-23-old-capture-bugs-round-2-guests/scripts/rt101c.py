"""#2821, #2828, #2819 in a guest with the issues' own GTK 4 list, turned by hand (wheel notches of the machine's own mouse)."""
import json, time
from pathlib import Path
import numpy as np
from tools.lab import lab
from tools.lab.map_suite.app import install_file, start, with_companion
from tools.lab.map_suite.guest import guest_check
from PIL import Image
HERE = Path(__file__).resolve().parents[4]
CASES = {'plain60': (1024, 720, 60, 128, 32, 6), 'plain100': (1280, 800, 100, 0, 0, 6), 'sticky60': (1152, 720, 60, 64, 32, 6)}

def run_case(g, case, ask):
    w, h, rows, x, y, runs = CASES[case]; bar = 40 if case.startswith('sticky') else 0; body = h-2*bar; end = rows*40-body; unit = 'rt-'+case
    g.ssh('rm -f ~/map-check/page/*; mkdir -p ~/map-check/page; systemd-run --user --quiet --collect --unit=%s --setenv=GDK_BACKEND=wayland --setenv=S9027_X=%d --setenv=S9027_Y=%d --setenv=S9027_CASE=%s python3 "$HOME/map-check/ruler.py" "$HOME/map-check/page" %d %d %d 80' % (unit, x, y, 'sticky' if bar else 'x', w, h, rows))
    time.sleep(4); g.leave_overview(); time.sleep(1); size = g.screen().size; lab.pointer(g.run, size[0]-4, size[1]-4, *size); time.sleep(.5)
    tall = rows*40+2*bar; ref = np.full((tall, w, 3), -1)
    for o in [*range(0, end, 560), end]:
        ask('go', str(o)); a = np.asarray(g.screen().convert('RGB')).astype(int)[y:y+h, x:x+w]; ref[bar+o:bar+o+body] = a[bar:bar+body]
        if o == 0 and bar: ref[:bar] = a[:bar]
        if o == end and bar: ref[-bar:] = a[-bar:]
    Image.fromarray(ref.clip(0, 255).astype('uint8')).save(g.check_out/(case+'-reference.png')); done = []
    for n in range(1, runs+1):
        name = '%s-%d' % (case, n); ask('go', '0'); lab.pointer(g.run, x+w//2, y+h//2, *size); time.sleep(6 if n > 1 else 1); g.frame(name+'-start')
        a = np.asarray(g.screen().convert('RGB')).astype(int)[y:y+h, x:x+w]; far = int((np.abs(a[:bar+body]-ref[:bar+body]).max(2) > 16).sum())
        t = ask('begin', 'user', json.dumps([x, y, w, h]))['id']; time.sleep(1.5)
        for s in [-1]*6+[1]*2+[-1]*(end//80+8):
            b = 'wheel-down' if s < 0 else 'wheel-up'
            for d in (True, False): lab.input_events(g.run, [{'type': 'btn', 'data': {'button': b, 'down': d}}])
            time.sleep(.22)
        time.sleep(1.5); g.frame(name+'-end'); out = ask('end', t, 'stop'); s = out['inspect']; out.update(coveredAtStart=far, wanted=[w, tall], pageEnd=end)
        if out['picture']:
            im = np.asarray(Image.open(g.fetch(out['picture'], name+'.png')).convert('RGB')).astype(int); k = min(len(im), tall); bad = np.abs(im[:k]-ref[:k]).max(2) > 16
            ys, xs = np.where(bad); c = bad.sum(0); far_rows = [r for r in range(rows) if bar+(r+1)*40 > k or bad[bar+r*40:bar+(r+1)*40].any()]
            out.update(size=[im.shape[1], im.shape[0]], wrongPixels=len(ys), box=[int(v) for v in (xs.min(), ys.min(), xs.max(), ys.max())] if len(ys) else None, rowsWrong=len(far_rows), firstWrong=far_rows[:3], columns=[int(q) for q in np.where(c > k*.1)[0]][:1]+[int(q) for q in np.where(c > k*.1)[0]][-1:])
        g.keep(name, out); done.append(out); g.frame(name+'-after')
        print(name, 'covered', far, 'page', out['at'], '/', end, {q: s.get(q) for q in ('endReason', 'endedLost', 'frames', 'framesPlaced', 'framesSkipped', 'mismatched', 'orderUnsure', 'pinnedRegions')}, {q: out.get(q) for q in ('size', 'wanted', 'rowsWrong', 'firstWrong', 'wrongPixels', 'box', 'columns')}, flush=True)
    g.ssh('systemctl --user stop %s; true' % unit); time.sleep(1); return len(done)

def prepare(g):
    install_file(g); with_companion(g); start(g)
    for f in ('rt_ruler.py', 'ruler.py'): g.put(HERE/f)
    ask = lambda *w, t=200: json.loads(g.ssh('python3 "$HOME/map-check/rt_ruler.py" ' + ' '.join("'%s'" % q for q in w), t).strip().splitlines()[-1])
    g.keep('setup', ask('setup')); g.ask('quit'); time.sleep(2); start(g); time.sleep(3); g.frame('ready')
    g.keep('system', g.ssh('. /etc/os-release; echo "$PRETTY_NAME"; uname -r; python3 -c "import gi; gi.require_version(\\"Gtk\\",\\"4.0\\"); from gi.repository import Gtk; print(Gtk.get_minor_version())"; labwc --version 2>/dev/null; hyprctl version 2>/dev/null | head -1; true'))
    return ask

@guest_check('rt101c.lists', packages=('deb', 'rpm', 'arch', 'appimage'), timeout=1500, checks=())
def lists(g):
    ask = prepare(g); return 'ran %d captures' % sum(run_case(g, c, ask) for c in CASES)
