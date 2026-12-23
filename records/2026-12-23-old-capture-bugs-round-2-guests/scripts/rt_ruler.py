"""In the guest: rt_ruler.py setup | begin DRIVER RECT | end ID | go OFFSET | at   (the page is ruler.py in ~/map-check/page)"""
import json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path.home()/'map-check'))
import in_guest as i
W = Path.home()/'map-check'; P = W/'page'
def fx(): return json.loads((P/'fixture.json').read_text())
def go(y):
    (P/'reference-offset').write_text(str(y)); t = time.monotonic()+8
    while fx()['offset'] != y:
        if time.monotonic() > t: raise SystemExit('the page did not move')
        time.sleep(.05)
    (P/'reference-offset').unlink(); time.sleep(.6); return fx()
def setup():
    a = i.call('settings.get')['document']['actions']
    for x in a.values():
        if isinstance(x, dict) and 'destination' in x: x.update(destination='local', profileId=None)
    (W/'archive').mkdir(exist_ok=True); i.patch({'actions': a, 'archive': {'keepUploads': True, 'root': str(W/'archive')}}); return dict(build=i.call('diagnostics')['build'])
def begin(driver, rect):
    (W/'kept.json').write_text(json.dumps([str(p) for p in (W/'archive').rglob('*.png')]))
    t = i.call('scroll.prepare', {'rect': rect, 'maxHeight': 30000, 'driver': driver})['id']; i.call('scroll.start', {'id': t}); return dict(id=t)
def end(t, stop):
    if stop: i.call('scroll.stop', {'id': t})
    t0 = time.monotonic(); paused = None
    while (s := i.call('scroll.inspect', {'id': t}))['state'] not in ('done', 'failed', 'cancelled') and time.monotonic()-t0 < 120:
        if s.get('paused') and not stop: paused = s.get('pausedBy'); stop = True; i.call('scroll.stop', {'id': t})
        time.sleep(.4)
    kept = set(json.loads((W/'kept.json').read_text())); e = time.monotonic()+20; new = []
    while time.monotonic() < e and not (new := [p for p in (W/'archive').rglob('*.png') if str(p) not in kept]): time.sleep(.3)
    return dict(inspect=s, paused=paused, at=fx()['offset'], picture=str(max(new, key=lambda p: p.stat().st_mtime)) if new else None)
c, a = sys.argv[1], sys.argv[2:]
print(json.dumps(setup() if c == 'setup' else begin(a[0], json.loads(a[1])) if c == 'begin' else end(a[0], a[1] == 'stop') if c == 'end' else go(int(a[0])) if c == 'go' else fx()))
