#!/bin/bash
# cases.sh RUN OUT: the monitor-2 recheck of 2026-12-03 with the 10101 package
cd ~/work/rt101/omarchy; r=work/lab-runs/$1; o=$2
python3 - $r <<'P'
import sys,os; sys.path.insert(0,'tools/lab'); import lab
print(lab.guest_session(os.path.abspath(sys.argv[1]), "printf '#!/bin/sh\\nexec putgd-cli \"$@\"\\n' > ~/pcli; chmod +x ~/pcli; hyprctl version | head -2; pacman -Q hyprland omarchy openssl qt6-base; uname -r\n", timeout=60))
P
d=early-driver@1500,300,1800,500 e=early-driver@2000,500,2200,700 q=1500,300,1800,500
python3 hedrive.py $r $o install start $d $d $d $e $e early-qmp-60-h1@60:16@$q early-qmp-60-h1b@60:16@$q early-qmp-250-h1@250:16@$q early-qmp-250-h1b@250:16@$q early-qmp-600-h1@600:16@$q early-qmp-600-h1b@600:16@$q early-driver early-qmp-250@250:16 early-escape log
python3 enters.py $o
