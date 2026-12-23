#!/usr/bin/env bash
# doldates.sh fresh|old: gives all 200 files the same date and shows the folder in a new Dolphin of ours
cd ~/work/as3229; U=as3229-dolphin; systemctl --user stop $U 2>/dev/null
for i in $(seq 40); do systemctl --user is-active -q $U || break; sleep .1; done
if [ "$1" = fresh ]; then touch -d "-12 minutes" dolphin/files/*.txt; else touch -d "2026-12-21 12:42:39" dolphin/files/*.txt; fi
python3 - <<'P'
from rt import *
d = str(ROOT/"dolphin"); e = app_env()
subprocess.run(["systemd-run", "--user", "--quiet", "--collect", "--unit=as3229-dolphin", *[f"--setenv={k}={e[k]}" for k in ("WAYLAND_DISPLAY", "DISPLAY", "XDG_CURRENT_DESKTOP", "XDG_SESSION_TYPE", "KDE_SESSION_VERSION")], f"--setenv=XDG_CONFIG_HOME={d}/config", f"--setenv=XDG_DATA_HOME={d}/data", "dolphin", "--new-window", d+"/files"], check=True)
time.sleep(3)
P
systemctl --user is-active $U
