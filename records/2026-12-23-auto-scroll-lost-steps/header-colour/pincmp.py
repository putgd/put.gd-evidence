"""pincmp.py: per #2706 run: stray rows, frames, cells no frame gave, and how long the pointer stayed on the page after each wheel step"""
import re, json
from pathlib import Path
for d in sorted(Path("runs").glob("pin-*"), key=lambda p: (p.name.rsplit("-",1)[0], int(p.name.rsplit("-",1)[1]))):
    try: r = json.loads((d/"result.json").read_text())
    except OSError: continue
    t = (d/"trace.log").read_text(); b = json.loads((d/"build.json").read_text())["commitCount"]
    ev = [(int(a), k, x) for a, k, x in re.findall(r"scroll inject: t=(\d+) (wheel|pointer) (\S+)", t)]
    stay = []
    for i, (a, k, x) in enumerate(ev):
        if k == "wheel": stay.append(next((c-a for c, q, _ in ev[i+1:] if q == "pointer"), None))
    long = [(i+1, s) for i, s in enumerate(stay) if s and s > 45]
    m = re.search(r"wrong one, (?:\d+ may be in the wrong order, )?(\d+) cells", t); s = re.search(r"source (\d+) frames in \d+ ms \(([\d.]+) per second\), slowest response (\d+)", t)
    pin = r.get("pinAt") or []
    print(f"{d.name:23} {b} stray {r.get(chr(112)+chr(105)+chr(110)+chr(82)+chr(111)+chr(119)+chr(115))} placed {r[chr(101)+chr(110)+chr(100)][chr(102)+chr(114)+chr(97)+chr(109)+chr(101)+chr(115)+chr(80)+chr(108)+chr(97)+chr(99)+chr(101)+chr(100)]} cells-not-given {m and m[1]} fps {s and s[2]} slowest {s and s[3]} steps {len(stay)} longer stays {long} at {pin[:4]}")
