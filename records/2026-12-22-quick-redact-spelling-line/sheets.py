"""sheets.py OUT SEED COUNT DISPLAY KIND   made-up LibreOffice sheets with red spelling lines, captured off screen.
KIND: mail (address columns), plain (no address anywhere: mentions, hosts, versions, prompts, words), mixed (addresses with a few harmless @ cells in the column)."""
import json, os, random, subprocess, sys, time
from pathlib import Path
import uno
from com.sun.star.beans import PropertyValue
from PIL import Image
out, seed, count, disp, kind = Path(sys.argv[1]), sys.argv[2], int(sys.argv[3]), sys.argv[4], sys.argv[5]
out.mkdir(parents=True, exist_ok=True)
FIRST = 'ada amara anneke beatriz bram corin dalia edda emil farid freya gideon hana ines ivo jonas juno kaja kenji lars lena linnea luca maren mei milo nadia noor oona otto petra quill rafi rosa saskia soren tamsin theo uma vera wim yara yusuf zora'.split()
LAST = 'ashgrove birchall calloway dunmore elderwood fenwick greyling hollis inkpen juniper kestrel larkspur marlowe northcott okoro pennyfeather quillfeather rosewater silverton thistledown umberfield vexley wetherby yarrow zelinski brightwater copperfield hawthorne merriweather'.split()
HOST = 'mail northmail harborpost wexley kelpmail brightmail larkmail papermoon tidewater quietriver stonebridge fernhollow lanternworks bluefinch oakandvine riverbend postbox officemail ravenmark moonharbor'.split()
END = 'example example example example.org example.com example.net example invalid example.edu test'.split()
CITY = 'Aarhus Bergen Cork Delft Evora Faro Ghent Halle Izmir Jena Kiel Lyon Malmo Nantes Odense Porto Riga Siena Turin Utrecht'.split()
WORDS = 'invoice paid pending window garden ladder copper pencil market quarter review shipped returned waiting approved draft sample weekly monthly budget supplier contract delivery warehouse'.split()
PKG = 'eslint react vite webpack prettier rollup lodash express typescript jest babel svelte'.split()
BOX = 'laptop thinkpad server desktop buildbox printer nas router planet station workbench'.split()
rnd = random.Random(seed)
def mail(r):
    a, b = r.choice(FIRST), r.choice(LAST)
    n = r.choice([a + '.' + b, a[0] + b, b, a + '_' + b, a + str(r.randrange(10, 99)), a + b, b + '.' + a[0], a + '-' + b])
    return n + '@' + r.choice(HOST) + '.' + r.choice(END)
def harmless(r):
    a = r.choice(FIRST)
    return r.choice([
        lambda: '@' + a + '.' + r.choice(LAST), lambda: a + '@' + r.choice(BOX), lambda: r.choice(PKG) + '@' + '.'.join(str(r.randrange(0, 30)) for _ in range(3)),
        lambda: r.choice(PKG) + '@' + r.choice(['latest', 'next', 'canary', 'beta', 'main']), lambda: a + '@' + r.choice(BOX) + ':~$ ls', lambda: '3 @ 4.50',
        lambda: 'git@' + r.choice(BOX) + ':' + r.choice(WORDS), lambda: r.choice(WORDS) + ' @ ' + r.choice(CITY), lambda: 'ask ' + a + '@' + r.choice(BOX) + ' first'])()
def phrase(r): return ' '.join(r.choice(WORDS) for _ in range(r.randrange(1, 4)))
def prop(n, v): p = PropertyValue(); p.Name = n; p.Value = v; return p
env = dict(os.environ, DISPLAY=disp, SAL_USE_VCLPLUGIN='gen', LANG='en_US.UTF-8'); env.pop('WAYLAND_DISPLAY', None)
prof = out.resolve() / 'profile'; (prof / 'user').mkdir(parents=True, exist_ok=True)
(prof / 'user/registrymodifications.xcu').write_text('''<?xml version="1.0" encoding="UTF-8"?><oor:items xmlns:oor="http://openoffice.org/2001/registry" xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
<item oor:path="/org.openoffice.Office.Linguistic/SpellChecking"><prop oor:name="IsSpellAuto" oor:op="fuse"><value>true</value></prop></item>
<item oor:path="/org.openoffice.Office.Common/Misc"><prop oor:name="ShowTipOfTheDay" oor:op="fuse"><value>false</value></prop><prop oor:name="FirstRun" oor:op="fuse"><value>false</value></prop></item>
<item oor:path="/org.openoffice.Setup/Product"><prop oor:name="ooSetupLastVersion" oor:op="fuse"><value>26.8</value></prop><prop oor:name="LastTimeDonateShown" oor:op="fuse"><value>4000000000</value></prop><prop oor:name="LastTimeGetInvolvedShown" oor:op="fuse"><value>4000000000</value></prop></item>
</oor:items>''')
xs = subprocess.Popen(['Xvfb', disp, '-screen', '0', '1920x1080x24', '-dpi', '96'], stderr=subprocess.DEVNULL); time.sleep(1)
pipe = 'r3001' + disp.strip(':')
so = subprocess.Popen(['soffice', f'-env:UserInstallation=file://{prof}', '--norestore', '--nologo', '--calc', f'--accept=pipe,name={pipe};urp;'], env=env, stderr=subprocess.DEVNULL)
try:
    lc = uno.getComponentContext(); res = lc.ServiceManager.createInstanceWithContext('com.sun.star.bridge.UnoUrlResolver', lc)
    for _ in range(120):
        try: ctx = res.resolve(f'uno:pipe,name={pipe};urp;StarOffice.ComponentContext'); break
        except Exception: time.sleep(.5)
    desk = ctx.ServiceManager.createInstanceWithContext('com.sun.star.frame.Desktop', ctx)
    fonts = ['Liberation Sans', 'Liberation Sans', 'DejaVu Sans', 'Liberation Serif', 'DejaVu Sans Mono', 'Liberation Mono', 'Liberation Sans Narrow']
    for n in range(count):
        r = random.Random(f'{seed}-{n}')
        doc = desk.loadComponentFromURL('private:factory/scalc', '_blank', 0, ())
        ctl = doc.CurrentController; win = ctl.Frame.ContainerWindow; win.setPosSize(0, 0, 1920, 1080, 15)
        sh = doc.Sheets.getByIndex(0); font = r.choice(fonts); size = r.choice([9, 10, 10, 10, 11, 12]); rows = r.randrange(22, 34)
        order = ['name', 'at', 'city', 'at' if r.random() < .3 else 'note', 'count', 'note']; r.shuffle(order)
        header = {'name': 'Name', 'at': 'Email' if kind != 'plain' else 'Handle', 'city': 'City', 'note': 'Status', 'count': 'Orders'}
        cells = []
        rng = sh.getCellRangeByPosition(0, 0, len(order), rows); rng.CharFontName = font; rng.CharHeight = size
        for c, k in enumerate(order):
            for y in range(rows):
                if y == 0: t = header[k]
                elif k == 'name': t = r.choice(FIRST).title() + ' ' + r.choice(LAST).title()
                elif k == 'city': t = r.choice(CITY)
                elif k == 'note': t = phrase(r)
                elif k == 'count': t = str(r.randrange(1, 400))
                elif kind == 'plain': t = harmless(r)
                elif kind == 'mixed' and r.random() < .15: t = harmless(r)
                elif kind == 'mixed' and r.random() < .1: t = phrase(r)
                else: t = mail(r)
                cell = sh.getCellByPosition(c, y)
                if k == 'count' and y: cell.Value = int(t)
                else: cell.String = t
                cells.append((c, y, k, t))
            sh.Columns.getByIndex(c).OptimalWidth = True
            sh.Columns.getByIndex(c).Width += 250
        ctl.ZoomType = 3; ctl.ZoomValue = r.choice([100, 100, 100, 110, 120])
        ctl.select(sh.getCellByPosition(12, 38))
        ctl.setFirstVisibleRow(0); ctl.setFirstVisibleColumn(0)
        time.sleep(2.2)
        p = out / f'{kind}-{seed}-{n:03d}.png'
        subprocess.run(['import', '-window', 'root', '-depth', '8', str(p)], env=env, check=True)
        s, v = ctl.VisibleAreaOnScreen, ctl.VisibleArea
        fx, fy = s.Width / v.Width, s.Height / v.Height
        im = Image.open(p).convert('RGB'); truth = []
        for c, y, k, t in cells:
            q = sh.getCellByPosition(c, y); a, b = q.Position, q.Size
            x0, y0 = round(s.X + (a.X - v.X) * fx) + 1, round(s.Y + (a.Y - v.Y) * fy) + 1
            x1, y1 = round(s.X + (a.X + b.Width - v.X) * fx) - 2, round(s.Y + (a.Y + b.Height - v.Y) * fy) - 2
            if y1 > 1035 or x1 > 1870: continue
            truth.append(dict(col=c, row=y, kind='email' if '@' in t and k == 'at' and kind != 'plain' and t.split('@')[-1].split('.')[-1] in ('example', 'org', 'com', 'net', 'invalid', 'edu', 'test') and '.' in t.split('@')[-1] and not t.startswith('@') and ' ' not in t else ('head' if y == 0 else 'at' if k == 'at' else k), text=t, box=[x0, y0, x1, y1]))
        p.with_suffix('.truth.json').write_text(json.dumps(dict(font=font, size=size, zoom=ctl.ZoomValue, cells=truth)))
        doc.close(True)
finally:
    try: desk.terminate()
    except Exception: pass
    time.sleep(1); so.terminate(); xs.terminate()
