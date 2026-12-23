"""One disposable Kubuntu guest for issue #2819. It stays while OUT/keep exists, at most LIMIT minutes."""
import datetime as dt, sys, time, uuid
from pathlib import Path
HERE = Path.home()/'work/s2819'
sys.path.insert(0, str(HERE/'tree'))
from tools.lab import lab
from tools.lab.map_suite import guest, guard
TAG, LIMIT = 'v26.1223.10743-nightly', 200
guest.MEMORY_MIB = 6144
out = HERE/'out'
row = dict(guest.rows()['kubuntu-kde-wayland'], package='appimage', asset='x86_64.AppImage')
run = guest.ROOT/'work/lab-runs'/('s'+uuid.uuid4().hex[:6])
with guard.job('scroll-2819', need_disk_gib=18, need_ram_gib=6.4, timeout=LIMIT*60, output=out, max_output_gib=6, guest=True) as job:
    guest.launch(row, run, out, job)
    g = guest.Guest(run, row, TAG, out, job); g.check_out = out
    guest.clean(g)
    (out/'keep').write_text(str(run)); print('ready', run, flush=True)
    end = time.monotonic()+LIMIT*60-120
    while (out/'keep').exists() and time.monotonic() < end:
        time.sleep(2); job.check()
print('gone', flush=True)
