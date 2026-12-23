#!/usr/bin/env bash
# dolall.sh ROUNDS: 9027 and 10101 in turn, with fresh and with old dates in every row. Needs the desktop lock.
cd ~/work/as3229; A=~/work/s9027/putgd-26.1221.9027-x86_64.AppImage; N=~/work/as3229/pkg/putgd-26.1223.10101-nightly-x86_64.AppImage
for r in $(seq ${1:-3}); do for d in fresh old; do ./doldates.sh $d
  RT_APP=$A RT_COUNT=9027 python3 dol.py $d-9027 $r; RT_APP=$N RT_COUNT=10101 python3 dol.py $d-10101 $r
done; done 2>&1 | tee -a dolall.log
systemctl --user stop as3229-dolphin; date -u; touch dolall.done
