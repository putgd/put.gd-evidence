"""In the guest. rt_scroll.py setup | capture RUN RECT_JSON: #2730's own steps with the GTK 4 ruler."""
import json, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, str(Path.home()/'map-check'))
import in_guest as i
W = Path.home()/'map-check'
def setup():
    a = i.call('settings.get')['document']['actions']
    for x in a.values():
        if isinstance(x, dict) and 'destination' in x: x.update(destination='local', profileId=None)
    (W/'archive').mkdir(exist_ok=True); i.patch({'actions': a, 'archive': {'keepUploads': True, 'root': str(W/'archive')}})
    return dict(build=i.call('diagnostics')['build'], capabilities=i.call('scroll.capabilities'))
def capture(run, rect):
    kept = set((W/'archive').rglob('*.png')); seen = []; t0 = time.monotonic(); out = dict(run=run, rect=rect, resumed=0)
    tok = i.call('scroll.prepare', {'rect': rect, 'maxHeight': 30000, 'driver': 'putgd'})['id']; i.call('scroll.start', {'id': tok}); stopped = False
    while True:
        s = i.call('scroll.inspect', {'id': tok}); at = round(time.monotonic()-t0, 1)
        seen.append([at] + [s.get(k) for k in ('state', 'activity', 'driver', 'paused', 'pausedBy', 'steps', 'framesPlaced', 'framesSkipped', 'height')])
        if s['state'] in ('done', 'failed', 'cancelled'): break
        if s.get('paused') and not stopped:
            out.setdefault('pauses', []).append([at, s.get('pausedBy'), s.get('steps'), s.get('height')])
            if out['resumed'] < 1: out['resumed'] += 1; i.call('scroll.resume', {'id': tok}); time.sleep(1); continue
            stopped = True; i.call('scroll.stop', {'id': tok})
        if at > 150 and not stopped: stopped = out['timeout'] = True; i.call('scroll.stop', {'id': tok})
        if at > 190: break
        time.sleep(1)
    out.update(seconds=at, inspect=s, seen=seen); end = time.monotonic()+20
    while time.monotonic() < end and not (new := set((W/'archive').rglob('*.png'))-kept): time.sleep(.3)
    out['picture'] = str(max(new, key=lambda p: p.stat().st_mtime)) if new else None
    return out
print(json.dumps(setup() if sys.argv[1] == 'setup' else capture(sys.argv[2], json.loads(sys.argv[3]))))
