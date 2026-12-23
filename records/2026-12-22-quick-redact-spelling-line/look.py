#!/usr/bin/env python3
"""look.py OUT BEFORE_ROOT AFTER_ROOT [SEED ...]   Quick redact on a LibreOffice sheet on a real X11 desktop.

BEFORE_ROOT and AFTER_ROOT are unpacked packages (dpkg-deb -x). For each seed it opens one made-up sheet in LibreOffice with a
private profile, and with each build: a private put.gd (own XDG folders, no upload) opens the desktop in its editor, marks
Email addresses and saves a copy. OUT gets the capture, both saved copies, the editor on screen, and result.json with the
share of every address that is still readable. DISPLAY and XAUTHORITY come from the environment. Hold the desktop lock first."""
import json, os, random, shutil, signal, subprocess, sys, time
from pathlib import Path
import uno
from com.sun.star.beans import PropertyValue
from PIL import Image
out = Path(sys.argv[1]).resolve(); roots = {'before': Path(sys.argv[2]).resolve(), 'after': Path(sys.argv[3]).resolve()}; seeds = sys.argv[4:] or ['m1', 'm2']
assert not out.exists(), 'give a new folder'
out.mkdir(parents=True, mode=0o700)
FIRST = 'ada amara anneke beatriz bram corin dalia edda emil farid freya gideon hana ines ivo jonas juno kaja kenji lars lena linnea luca maren mei milo nadia noor oona otto petra quill rafi rosa saskia soren tamsin theo uma vera wim yara yusuf zora'.split()
LAST = 'ashgrove birchall calloway dunmore elderwood fenwick greyling hollis inkpen juniper kestrel larkspur marlowe northcott okoro pennyfeather quillfeather rosewater silverton thistledown umberfield vexley wetherby yarrow zelinski'.split()
HOST = 'mail northmail harborpost kelpmail brightmail larkmail papermoon tidewater quietriver stonebridge fernhollow postbox officemail ravenmark'.split()
END = 'example example example example.org example.com example.net'.split()
CITY = 'Aarhus Bergen Cork Delft Evora Faro Ghent Halle Izmir Jena Kiel Lyon Malmo Nantes Odense Porto Riga Siena Turin Utrecht'.split()
WORDS = 'invoice paid pending window garden ladder copper market quarter review shipped returned approved draft sample weekly budget contract'.split()
rt = Path(f'/run/user/{os.getuid()}/pg3001'); rt.mkdir(mode=0o700, exist_ok=True)
left = []
def say(*a): print(time.strftime('%H:%M:%S', time.gmtime()), *a, flush=True)
def shot(name): subprocess.run(['import', '-window', 'root', '-depth', '8', str(out / name)], check=True)
def office():
    prof = out / 'office'; (prof / 'user').mkdir(parents=True)
    (prof / 'user/registrymodifications.xcu').write_text('''<?xml version="1.0" encoding="UTF-8"?><oor:items xmlns:oor="http://openoffice.org/2001/registry" xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
<item oor:path="/org.openoffice.Office.Linguistic/SpellChecking"><prop oor:name="IsSpellAuto" oor:op="fuse"><value>true</value></prop></item>
<item oor:path="/org.openoffice.Office.Common/Misc"><prop oor:name="ShowTipOfTheDay" oor:op="fuse"><value>false</value></prop><prop oor:name="FirstRun" oor:op="fuse"><value>false</value></prop></item>
<item oor:path="/org.openoffice.Setup/Product"><prop oor:name="ooSetupLastVersion" oor:op="fuse"><value>26.8</value></prop><prop oor:name="LastTimeDonateShown" oor:op="fuse"><value>4000000000</value></prop><prop oor:name="LastTimeGetInvolvedShown" oor:op="fuse"><value>4000000000</value></prop></item>
</oor:items>''')
    p = subprocess.Popen(['soffice', f'-env:UserInstallation=file://{prof}', '--norestore', '--nologo', '--calc', '--accept=pipe,name=look3001;urp;'], stderr=subprocess.DEVNULL, env=dict(os.environ, LANG='en_US.UTF-8'))
    lc = uno.getComponentContext(); res = lc.ServiceManager.createInstanceWithContext('com.sun.star.bridge.UnoUrlResolver', lc)
    for _ in range(120):
        try: ctx = res.resolve('uno:pipe,name=look3001;urp;StarOffice.ComponentContext'); return p, ctx.ServiceManager.createInstanceWithContext('com.sun.star.frame.Desktop', ctx)
        except Exception: time.sleep(.5)
    raise SystemExit('LibreOffice did not start')
def sheet(desk, seed):
    r = random.Random(f'look-{seed}'); doc = desk.loadComponentFromURL('private:factory/scalc', '_blank', 0, ())
    ctl = doc.CurrentController; win = ctl.Frame.ContainerWindow; win.IsMaximized = True; win.toFront()
    sh = doc.Sheets.getByIndex(0); rows = 30; font = r.choice(['Liberation Sans', 'DejaVu Sans', 'Liberation Sans']); cells = []
    rng = sh.getCellRangeByPosition(0, 0, 5, rows); rng.CharFontName = font; rng.CharHeight = 10
    def mail():
        a, b = r.choice(FIRST), r.choice(LAST)
        return r.choice([a + '.' + b, a[0] + b, b, a + '_' + b, a + str(r.randrange(10, 99)), a + b, b + '.' + a[0], a + '-' + b]) + '@' + r.choice(HOST) + '.' + r.choice(END)
    for c, k in enumerate(['Name', 'Email', 'City', 'Status', 'Second email', 'Orders']):
        for y in range(rows):
            t = k if y == 0 else r.choice(FIRST).title() + ' ' + r.choice(LAST).title() if c == 0 else mail() if c in (1, 4) else r.choice(CITY) if c == 2 else ' '.join(r.choice(WORDS) for _ in range(r.randrange(1, 3))) if c == 3 else str(r.randrange(1, 400))
            q = sh.getCellByPosition(c, y)
            if c == 5 and y: q.Value = int(t)
            else: q.String = t
            cells.append((c, y, t))
        sh.Columns.getByIndex(c).OptimalWidth = True; sh.Columns.getByIndex(c).Width += 250
    ctl.ZoomType = 3; ctl.ZoomValue = 100; ctl.select(sh.getCellByPosition(8, 32)); ctl.setFirstVisibleRow(0); ctl.setFirstVisibleColumn(0); time.sleep(4)
    s, v = ctl.VisibleAreaOnScreen, ctl.VisibleArea; fx, fy = s.Width / v.Width, s.Height / v.Height; truth = []
    for c, y, t in cells:
        q = sh.getCellByPosition(c, y); a, b = q.Position, q.Size
        truth.append(dict(mail='@' in t, text=t, box=[round(s.X + (a.X - v.X) * fx) + 1, round(s.Y + (a.Y - v.Y) * fy) + 1, round(s.X + (a.X + b.Width - v.X) * fx) - 2, round(s.Y + (a.Y + b.Height - v.Y) * fy) - 2]))
    return doc, dict(font=font, cells=truth)
def readable(original, saved, box):
    """The share of the cell's dark letter pixels in columns that the saved copy doesn't show as solid black."""
    x0, y0, x1, y1 = box; ink = seen = 0
    for x in range(x0, x1 + 1):
        dark = sum(sum(original.getpixel((x, y))) < 480 and original.getpixel((x, y))[0] - original.getpixel((x, y))[1] < 40 for y in range(y0, y1 + 1))
        ink += dark
        if not all(saved.getpixel((x, y)) == (0, 0, 0) for y in range(y0 + 4, y1 - 3)): seen += dark
    return round(seen / ink, 3) if ink else None
def run(name, root, seed, truth):
    home = out / f'{seed}-{name}-xdg'; env = dict(os.environ, XDG_RUNTIME_DIR=str(rt), LD_LIBRARY_PATH=str(root / 'usr/lib/x86_64-linux-gnu/putgd'))
    for k in ('CONFIG', 'DATA', 'STATE', 'CACHE'): (home / k.lower()).mkdir(parents=True); env[f'XDG_{k}_HOME'] = str(home / k.lower())
    b = root / 'usr/bin'
    def cli(method, params=None, wait=120):
        q = subprocess.run([str(b / 'putgd-cli'), '--params-stdin', method], input=json.dumps(params or {}), capture_output=True, text=True, env=env, timeout=wait)
        try: return json.loads(q.stdout)
        except ValueError: return dict(ok=False, error=(q.stdout + q.stderr)[:300])
    app = subprocess.Popen([str(b / 'putgd'), '--background'], env=env, stdout=open(home / 'log', 'w'), stderr=subprocess.STDOUT); left.append(app)
    try:
        for _ in range(100):
            c = cli('capabilities')
            if c.get('ok'): break
            time.sleep(.3)
        else: raise SystemExit(f'{name}: put.gd did not start: {c}')
        say(name, 'text engine', c['result'].get('text', {}).get('engine'), cli('text.status')['result'].get('engine'))
        # Nothing is uploaded: the private put.gd has no destination, and its captures would stay in OUT.
        k = cli('settings.patch', dict(patch=dict(archive=dict(keepUploads=True)), expectedRevision=cli('settings.get')['result']['metadata']['observedRevision'])); assert k.get('ok'), k
        time.sleep(4); close_own(app.pid); time.sleep(1.5); o = cli('editor.open', dict(source='desktop')); say(name, 'editor.open', json.dumps(o)[:200]); assert o.get('ok'), o
        i = o['result'].get('operationId') or o['result'].get('id')
        a = str(out / f'{seed}-{name}-capture.png'); m = str(out / f'{seed}-{name}-saved.png')
        for _ in range(100):
            s = cli('editor.saveCopy', dict(id=i, path=a))
            if s.get('ok'): break
            time.sleep(.3)
        else: raise SystemExit(f'{name}: no capture: {s}')
        t = time.time(); d = cli('editor.apply', dict(id=i, commands=[dict(op='redactText', categories=['email'])])); say(name, 'Quick redact', json.dumps(d)[:220], round(time.time() - t, 1), 's'); assert d.get('ok'), d
        time.sleep(1.5); shot(f'{seed}-{name}-editor.png')
        s = cli('editor.saveCopy', dict(id=i, path=m)); assert s.get('ok'), s
        say(name, 'cancel', cli('editor.cancel', dict(id=i)).get('ok')); cli('ui.quit')
        A, B = Image.open(a).convert('RGB'), Image.open(m).convert('RGB')
        rows = [dict(text=c['text'], readable=readable(A, B, c['box'])) for c in truth['cells'] if c['mail']]
        return dict(addresses=len(rows), mostlyReadable=sum(r['readable'] > .5 for r in rows), partly=sum(.02 < r['readable'] <= .5 for r in rows), left=[r for r in rows if r['readable'] > .02])
    finally:
        try: app.wait(10)
        except subprocess.TimeoutExpired: app.terminate(); app.wait(10)
def close_own(pid):
    """Close the windows this run's own put.gd opened by itself (it opens Settings where there is no tray)."""
    parent = {int(d.name): int((d / 'stat').read_text().rsplit(')', 1)[1].split()[1]) for d in Path('/proc').iterdir() if d.name.isdigit() and (d / 'stat').exists()}
    own = {pid}
    while more := {c for c, q in parent.items() if q in own} - own: own |= more
    if shutil.which('wmctrl'):
        for l in subprocess.run(['wmctrl', '-lp'], capture_output=True, text=True).stdout.splitlines():
            if int(l.split()[2]) in own: say('closing', l.split(None, 4)[-1]); subprocess.run(['wmctrl', '-ic', l.split()[0]])
    else:
        for c in own - {pid}:
            if 'putgd-ui' in Path(f'/proc/{c}/cmdline').read_text(): os.kill(c, signal.SIGTERM)
result = {}; so, desk = office()
try:
    for seed in seeds:
        doc, truth = sheet(desk, seed); (out / f'{seed}-truth.json').write_text(json.dumps(truth))
        result[seed] = dict(font=truth['font'], **{n: run(n, r, seed, truth) for n, r in roots.items()}); doc.close(True)
        say(seed, truth['font'], {n: {k: v for k, v in result[seed][n].items() if k != 'left'} for n in roots})
finally:
    (out / 'result.json').write_text(json.dumps(result, indent=1))
    try: desk.terminate()
    except Exception: pass
    try: so.wait(10)
    except subprocess.TimeoutExpired: so.terminate()
