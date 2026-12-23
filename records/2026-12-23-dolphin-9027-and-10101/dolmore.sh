#!/usr/bin/env bash
# dolmore.sh FROM TO: 9027 and 10101 with the old date in every row, the order swapped each round. Needs the desktop lock.
cd ~/work/as3229; A=~/work/s9027/putgd-26.1221.9027-x86_64.AppImage; N=~/work/as3229/pkg/putgd-26.1223.10101-nightly-x86_64.AppImage
a() { ./doldates.sh old; RT_APP=$A RT_COUNT=9027 python3 dol.py old-9027 $1; }; n() { ./doldates.sh old; RT_APP=$N RT_COUNT=10101 python3 dol.py old-10101 $1; }
for r in $(seq $1 6); do if [ $((r%2)) = 0 ]; then n $r; a $r; else a $r; n $r; fi; done 2>&1 | tee -a dolmore.log
systemctl --user stop as3229-dolphin; date -u; touch dolmore.done
