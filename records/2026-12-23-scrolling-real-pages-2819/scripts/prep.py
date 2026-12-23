import sys, subprocess, json, time
from pathlib import Path
HERE = Path.home()/'work/s2819'; sys.path.insert(0, str(HERE/'tree'))
from tools.lab import lab
RUN = Path((HERE/'out/keep').read_text()); M = Path.home()/'work/map-suite'
deb = M/'builds/v26.1223.10743-nightly/ubuntu26.04-x86_64.deb/putgd-26.1223.10743-nightly-ubuntu26.04-x86_64.deb'
import hashlib; d = hashlib.sha256(deb.read_bytes()).hexdigest(); assert f'{d}  {deb.name}' in (deb.parent/'SHA256SUMS').read_text(); print(deb.name, d)
def ssh(s, t=600): r = lab.command([*lab.ssh_args(RUN), 'sh', '-s'], timeout=t, input='export XDG_RUNTIME_DIR=/run/user/$(id -u) DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/$(id -u)/bus WAYLAND_DISPLAY=wayland-0\n'+s, check=False); print(r.returncode, (r.stdout+r.stderr)[-1500:], flush=True)
ssh('mkdir -p ~/s2819 ~/chrome')
for f, t in ((deb, 's2819/put.deb'), (M/'chrome-for-guests.tar.xz', 's2819/chrome.tar.xz'), (HERE/'agent.py', 's2819/agent.py')):
    a, e = lab.scp_connection(RUN); lab.command(a+[str(f), e+t], timeout=300)
ssh('sudo -n apt-get install -y ~/s2819/put.deb 2>&1 | tail -3; dpkg-query -W putgd; tar xJf ~/s2819/chrome.tar.xz -C ~/chrome; ~/chrome/opt/google/chrome/google-chrome --version; which firefox; snap list 2>/dev/null | head; ls /run/user/1000 | head -30')
ssh('ls /run/user/1000/wayland-*; kscreen-doctor -o | head -20; kscreen-doctor output.Virtual-1.mode.1920x1080@60; sleep 3; kscreen-doctor -o | grep -i -E "geometry|scale"; free -m | head -2; nproc')
