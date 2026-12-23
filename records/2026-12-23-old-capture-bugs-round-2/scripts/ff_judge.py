"""Where the saved Firefox pictures differ from the page. ff_judge.py sticky|full DIRS..."""
import sys, numpy as np
from pathlib import Path
from PIL import Image
sys.path.insert(0, str(Path(__file__).parent/"suite"))
from scroll_ruler import Layout, paint, HEADER, FOOTER
kind = sys.argv[1]; w, h = (1000, 40) if kind == "sticky" else (1920, 0)
lay = Layout(width=w, header=h, footer=h); page = np.asarray(paint(lay, ([HEADER] if h else [])+list(range(100))+([FOOTER] if h else []))).astype(int)
for d in sys.argv[2:]:
    for p in sorted(Path(d).glob("*/artifact.png")):
        a = np.asarray(Image.open(p).convert("RGB")).astype(int); k = min(len(a), len(page)); bad = np.abs(a[:k]-page[:k]).max(2) > int(__import__("os").environ.get("T", "16")); bad[:, :208] = False
        note = ""
        if kind == "full":   # the last screen's bottom right corner was under put.gd's own bar
            corner = bad[3000:, 1240:]; note = f" under the bar {int(bad[3900:, 1290:].sum())}"; bad[3900:, 1290:] = False
        else: bad[-40:] = bad[-40:]
        ys, xs = np.where(bad); c = bad.sum(0); r = bad.sum(1)
        rows = sorted({int((y-h)//40) for y in ys if h <= y < 4000+h}); cols = np.where(c > 100)[0]; groups = [] 
        for x in cols:
            if groups and x == groups[-1][1]+1: groups[-1][1] = int(x)
            else: groups.append([int(x), int(x)])
        print(p.parent.name, a.shape[1::-1], "wrong pixels", len(ys), "rows touched", len(rows), rows[:1], rows[-1:], "from y", int(ys.min()) if len(ys) else None, "to", int(ys.max()) if len(ys) else None, "columns", groups[:8], note, flush=True)
