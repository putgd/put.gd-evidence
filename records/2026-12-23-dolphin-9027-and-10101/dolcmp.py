"""dolcmp.py: per Dolphin run, how often frames came while the list moved, and where the place was lost first"""
import re, sys, json, statistics as st
from pathlib import Path
for d in sorted(Path("runs").glob("dol-*"), key=lambda p: (p.name.rsplit("-",1)[0], int(p.name.rsplit("-",1)[1]))):
    t = (d/"trace.log").read_text()
    if not (d/"result.json").exists(): continue
    r = json.loads((d/"result.json").read_text())
    tr = [(int(a), b, int(c), int(e)) for a, b, c, e in re.findall(r"scroll track: t=(\d+) (placed|no_movement|skipped \w+) offset (-?\d+) position (-?\d+)", t)]
    placed = [x for x in tr if x[1] == "placed"]; amb = [i for i, x in enumerate(tr) if x[1].startswith("skipped")]
    if not amb or len(placed) < 2: print(d.name, "no loss"); continue
    first = next(x[0] for x in placed if x[2])
    win = [x[0] for x in tr if first <= x[0] <= first+3000]; gaps = [b-a for a, b in zip(win, win[1:])]
    steps = [x[2] for x in tr[:amb[0]] if x[1] == "placed" and x[2]]
    src = re.search(r"source (\d+) frames in (\d+) ms \(([\d.]+) per second\)", t)
    print(f"{d.name:20} files {r[chr(114)+chr(101)+chr(97)+chr(100)]:3} load {r[chr(108)+chr(111)+chr(97)+chr(100)]:5.1f} frames in 3 s: {len(win):3}, middle gap {st.median(gaps):3.0f} ms | lost first at {tr[amb[0]][3]:4} px after {tr[amb[0]][0]-first:5} ms, steps {steps[-6:]} | skipped {len(amb)}/{len(tr)} | {src.group(0) if src else None}")
