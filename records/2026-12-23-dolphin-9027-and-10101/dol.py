"""#2822: hand-scrolled Dolphin. dol.py KIND N"""
import json, re, sys, time, subprocess
from pathlib import Path
from rt import *
from PIL import Image, ImageOps
from dolphin_cards import clear
kind, n = sys.argv[1], sys.argv[2]
run = ROOT/"runs"/f"dol-{kind}-{n}"
rect = [300, 101, 1418, 905]
view = RFB(5900)
def digits(path, full):
    with Image.open(path) as im:
        x = 413 if full else 413-rect[0]
        bw = ImageOps.invert(im.crop((x, 0, x+124, im.height)).convert("L").point(lambda v: 255 if v >= 115 else 0))
        bw = bw.resize((bw.width*3, bw.height*3)); f = run/(Path(path).stem+"-digits.png"); bw.save(f)
    o = subprocess.run(["tesseract", str(f), "stdout", "--psm", "6", "tsv"], capture_output=True, text=True).stdout
    out = []
    for l in o.splitlines()[1:]:
        c = l.split("\t")
        if re.fullmatch(r"\d{4}", c[11].strip()): out.append((int(c[11]) % 1000, (int(c[7])+int(c[9])/2)/3))
    return out
app = PutGD(run); wheel = None; out = dict(run=run.name, load=os.getloadavg()[0])
try:
    out["cap"] = app("scroll.capabilities"); clear(view, run)
    view.click(960, 40); view.click(800, 155); view.pointer(1000, 465); view.key("ctrl", "home"); time.sleep(.8)
    view.screenshot(str(run/"start.png")); wheel = Wheel()
    tok = app("scroll.prepare", {"rect": rect, "maxHeight": 20000, "driver": "user"})["id"]
    app("scroll.start", {"id": tok})
    t0 = time.monotonic()+.35; late = 0
    for at, sign in json.loads((ROOT/"dolphin-wheel-replay.json").read_text()):
        time.sleep(max(0, t0+at-time.monotonic())); late = max(late, time.monotonic()-t0-at); wheel.wheel(sign)
    out["late"] = round(late, 4); time.sleep(.55)
    b = app("scroll.inspect", {"id": tok}); view.screenshot(str(run/"end.png"))
    out["bottom"] = [d for d, _ in digits(run/"end.png", True)][-3:]
    app("scroll.stop", {"id": tok})
    t = time.monotonic()+90
    while (s := app("scroll.inspect", {"id": tok}))["state"] not in ("done", "failed", "cancelled"):
        assert time.monotonic() < t; time.sleep(.25)
    time.sleep(.6); view.screenshot(str(run/"after.png"))
    out["end"] = {k: s.get(k) for k in ("state", "endReason", "endedLost", "foundAgain", "truncated", "framesPlaced", "framesSkipped", "recovered")}
    f = app.saved(); (run/"artifact.png").hardlink_to(f); im = Image.open(f); out["size"] = im.size
    import hashlib as h
    out["pixels"] = h.sha256(im.convert("RGB").tobytes()).hexdigest()[:12]
    d = digits(f, False); nums = [a for a, _ in d]; off = [y-52*a for a, y in d]; mid = sorted(off)[len(off)//2]
    out["read"] = len(d); out["inorder"] = nums == list(range(200)); out["missing"] = sorted(set(range(200))-set(nums))[:12]
    out["offgrid"] = [(a, round(y-52*a-mid, 1)) for a, y in d if abs(y-52*a-mid) > 3][:12]
    (run/"inspect.json").write_text(json.dumps(s))
except Exception as e: out["error"] = repr(e)
finally:
    if wheel: wheel.close()
    app.quit(); view.close(); (run/"result.json").write_text(json.dumps(out)); print(json.dumps(out), flush=True)
