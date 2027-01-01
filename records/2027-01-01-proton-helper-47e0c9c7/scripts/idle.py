"""Idle windows of the used put.gd: History opened and closed, helpers gone, settle, then windows. idle.py SETTLE WINDOW COUNT OUT"""
import json, os, subprocess, sys, time
sys.path.insert(0, '/run/user/1000/t')
sys.argv, a = [sys.argv[0], 'none'], sys.argv[1:]
settle, length, count, out = float(a[0]), float(a[1]), int(a[2]), a[3]
src = open('/run/user/1000/t/p6.py').read().split('\ntry: globals()')[0]; exec(compile(src, 'p6', 'exec'))
from rfb import RFB
pid = int(subprocess.run(['pgrep', '-x', 'putgd'], capture_output=True, text=True).stdout.split()[0]); R = dict(pid=pid, load=[], windows=[], passed=False)
def w(): open(out, 'w').write(json.dumps(R, indent=1))
def upd():
    try: ask('update.check')
    except Stop as e: return str(e)
    for _ in range(600):
        u = ask('update.status')
        if not u.get('checking'): return 'settled'
        time.sleep(.2)
    return 'still checking'
R['updateBeforeIdle'] = upd()
ask('ui.show', {'view': 'history'}); time.sleep(2.5); ask('ui.close') if 0 else None
def uipid(): return (ask('ui.snapshot').get('diagnostics', {}).get('ui', {}) or {}).get('pid', 0)
R['windowOpened'] = bool(uipid())
r = RFB(5900); r.key('alt', 'f4'); r.close()
t = time.monotonic()
while uipid():
    if time.monotonic() - t > 20: R['stopped'] = 'window did not close'; w(); sys.exit(2)
    time.sleep(.2)
R['windowClosed'] = True; w()
t = time.monotonic()
while helpers() or sum(counts()):
    if time.monotonic() - t > 120: R['stopped'] = 'helper still there'; w(); sys.exit(2)
    time.sleep(.5)
R['helperWait'] = round(time.monotonic() - t, 1); w(); time.sleep(settle); st = ticks(pid); hz = os.sysconf('SC_CLK_TCK')
def fam():
    f = {}
    for p in os.listdir('/proc'):
        if not p.isdigit(): continue
        try:
            if os.stat('/proc/' + p).st_uid != os.getuid() or not open(f'/proc/{p}/comm').read().startswith('putgd'): continue
            m = {k: int(v.split()[0]) for k, v in (l.split(':', 1) for l in open(f'/proc/{p}/smaps_rollup').read().splitlines()[1:]) if k in ('Rss', 'Pss', 'Swap')}
            s = open(f'/proc/{p}/stat').read().split(') ', 1)[1].split(); f[int(p)] = (m, int(s[11]) + int(s[12]), s[19])
        except OSError: pass
    return f
for n in range(count):
    t = time.monotonic(); rows = []
    while time.monotonic() - t < length: rows.append((time.monotonic(), os.getloadavg()[0], fam())); time.sleep(.2)
    e = rows[-1][0] - rows[0][0]; only = all(list(f) == [pid] and f[pid][2] == st for _, _, f in rows)
    x = dict(seconds=round(e, 1), samples=len(rows), oneProcess=only, loadMax=max(l for _, l, _ in rows), loadStart=rows[0][1])
    if only:
        pk = lambda k: max(f[pid][0][k] for _, _, f in rows) / 1024
        x.update(rssMiB=round(pk('Rss'), 3), pssMiB=round(pk('Pss'), 3), swapKiB=pk('Swap') * 1024, cpuPercent=round((rows[-1][2][pid][1] - rows[0][2][pid][1]) / hz / e * 100, 5))
        x['gates'] = dict(oneProcess=True, rss=x['rssMiB'] <= 40, pss=x['pssMiB'] <= 40, cpu=x['cpuPercent'] < .5, swap=x['swapKiB'] == 0, quiet=x['loadMax'] < 1)
    else: x['gates'] = dict(oneProcess=False)
    R['windows'].append(x); w()
R['passed'] = len(R['windows']) == count and all(all(x['gates'].values()) for x in R['windows']); w(); print(json.dumps(R))
