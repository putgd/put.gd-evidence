#!/usr/bin/env python3
"""start.py RUN DISPLAY: a fresh two-monitor Omarchy overlay with my own key typed in on its desktop."""
import os, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent; sys.path.insert(0, str(ROOT))
from tools.lab.map_suite import login
run, n = ROOT/'work/lab-runs'/sys.argv[1], int(sys.argv[2]); out = ROOT/('out-'+sys.argv[1]); out.mkdir(mode=0o700)
g = Path.home()/'work/put.gd/work/lab-images/omarchy-hyprland-20261206'
host = next(' '.join(l.split()[1:3]) for l in (g/'known_hosts').read_text().splitlines() if ' ssh-ed25519 ' in l)
(out/'known_hosts').write_text(f'[127.0.0.1]:{22400+n} {host}\n'); key = login.new_key(out)
run.parent.mkdir(parents=True, exist_ok=True)
with login.typed_in(run, 'omarchy-hyprland-wayland', key):
    sys.exit(subprocess.run([sys.executable, 'tools/lab/lab.py', 'launch', '--profile', 'omarchy-hyprland', '--golden', str(g/'image.qcow2'), '--run', str(run),
        '--bootstrap-key', str(key), '--known-hosts', str(out/'known_hosts'), '--ssh-port', str(22400+n), '--vnc-display', str(n), '--memory-mib', '4096',
        '--timeout', '300', '--heads', '2', '--layout', '1280x800+0+0,1024x768+1280+0'], cwd=ROOT).returncode)
