"""pinrows.py: where the stray header rows of the #2706 captures are: on the last screen (all my change can touch) or before it"""
import json, re, numpy as np
from pathlib import Path
from PIL import Image
P = np.array([0x16, 0x1b, 0x26])
W = {"1":"1","2":"1","3":"3","11":"11","12":"11","13":"13","22":"21","23":"23","25":"25","26":"25","31":"31","32":"31","33":"33","34":"33"}
for k in ("chromium", "firefox"):
    for n in W:
        d = Path(f"runs/pin-{k}-pane-{n}")
        if not (d/"result.json").exists(): continue
        r = json.loads((d/"result.json").read_text()); q = r["dom"]; b = json.loads((d/"build.json").read_text())["commitCount"]
        sx, sy, sh, cw, ch = (int(q[i]) for i in ("x", "y", "sh", "cw", "ch"))
        want = np.asarray(Image.open(f"runs/pinbr-{k}-pane-{W[n]}/reference.png").convert("RGB")).astype(np.int16); im = np.asarray(Image.open(d/"artifact.png").convert("RGB")).astype(np.int16)[sy:sy+sh, sx:sx+cw]
        bad = (abs(im-P).max(2) <= 3) & ~(abs(want-P).max(2) <= 3); rows = np.where(bad.sum(1) > 10)[0]; g = []
        for y in rows:
            if g and y-g[-1][1] <= 4: g[-1][1] = int(y); g[-1][2] += 1
            else: g.append([int(y), int(y), 1])
        print(f"{k:8} {b} run {n:2} all {len(rows):2} | last screen {int((rows >= sh-ch).sum()):2} | before it {int((rows < sh-ch).sum()):2} | {[f'{a}-{z} ({c})' for a, z, c in g]}")
