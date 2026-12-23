import json, re
from pathlib import Path
print("""Header colour in a browser pane (#2706): n = nightly 26.1223.10659, m = 26.1223.10922 (nightly, #3611 and #3569 together).
The page has 240 rows and is 9718 px high. "The same steps" plays the capture's own steps through four trackers: nightly before both changes, #3569 alone, #3611 alone, and #3569 merged into nightly with #3611 as it was merged.

capture   rows      height   wrong pixels live   load   the same steps: before   #3569   #3611   merged""")
for n in ("n4","n5","n6","m4","m5","m6"):
    j=json.loads(Path(f"runs/pin-chromium-pane-{n}/result.json").read_text())
    f=[f"../live26/p2-{n}-b4.txt",f"../live26/p2-{n}-w3.txt",f"../join3/pane/nn-{n}.txt",f"../join3/pane/mm-{n}.txt"]
    t=[open(x).read() for x in f]; w=[int(re.search(r"wrong (\d+):",x)[1]) for x in t]
    print(f"{n:9} {j['rows']:9} {j['size'][1]:>6} {j['wrongPixels']:>21} {j['load']:>6.0f} {w[0]:>24} {w[1]:>7} {w[2]:>7} {w[3]:>8}   {'identical' if len(set(t))==1 else 'DIFFERENT'}")
print("""
n5 is 38 px short without a warning: that is #3416, on the old nightly. Its steps are replayed as logged, so the replay has the same gap.
m5 and m6 ran while the machine was busier. Fewer frames arrived (265 and 140, the others 429 to 521), and the wrong rows are in other places.""")
