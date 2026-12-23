"""The GTK 4 list of #2828, #2819 and #2821 (the issues' own ruler.py). gtkr.py CASE SCALE RUNS...  CASE: plain100 | sticky60 | plain60"""
import json, sys, time, subprocess
import numpy as np
from rt import *
from PIL import Image
from dolphin_cards import clear
case, sc, runs = sys.argv[1], float(sys.argv[2]), sys.argv[3:]
w, h, rows = {"plain100": (1280, 800, 100), "sticky60": (1152, 720, 60), "plain60": (1024, 720, 60)}[case]
bar = 40 if case.startswith("sticky") else 0; body = h-2*bar; end = rows*40-body; out_name = E.get("RT_OUTPUT", "HDMI-A-1")
root = ROOT/"runs"/f"{case}-{sys.argv[2]}-{runs[0]}"; root.mkdir(parents=True); px = lambda v: round(v*sc)
def scale(v): subprocess.run(["kscreen-doctor", f"output.{out_name}.scale.{v}"], env=app_env(), check=True, capture_output=True); time.sleep(2.5)
unit = f"rt101-{case}-{runs[0]}-{int(sc*100)}"
if sc != 1: subprocess.run(["systemd-run", "--user", "--quiet", "--collect", "--on-active=900", f"--unit={unit}", "--setenv=WAYLAND_DISPLAY="+E["RT_WL"], "--setenv=QT_QPA_PLATFORM=wayland", "kscreen-doctor", f"output.{out_name}.scale.1"], check=True, env=app_env())
g = wheel = None
def fx(): return json.loads((root/"fixture.json").read_text())
def go(y):
    (root/"reference-offset").write_text(str(y)); t = time.monotonic()+5
    while fx()["offset"] != y: assert time.monotonic() < t; time.sleep(.05)
    (root/"reference-offset").unlink(); time.sleep(.5)
try:
    if sc != 1: scale(sys.argv[2])
    view = RFB(5900); shot = lambda p: (view.screenshot(str(p)), np.asarray(Image.open(p).convert("RGB")).astype(int))[1]
    g = subprocess.Popen([sys.executable, str(ROOT/"suite/ruler.py"), str(root), str(w), str(h), str(rows), "80"], env=dict(app_env(), GDK_BACKEND="wayland", S9027_CASE="sticky" if bar else ""), stdout=(root/"fixture.jsonl").open("w"), stderr=(root/"fixture.err").open("w"))
    time.sleep(2.5); wheel = Wheel(); view.pointer(128+w+40, 32+h+4); time.sleep(.5)
    # the page as the desktop shows it, in pieces
    X, Y, W, H = px(128), px(32), px(w), px(h); tall = px(rows*40+2*bar); ref = np.full((tall, W, 3), -1)
    for y in [*range(0, end, 560), end]:
        go(y); a = shot(root/"ref.png")[Y:Y+H, X:X+W]
        ref[px(bar+y):px(bar+y)+px(body)] = a[px(bar):px(bar)+px(body)]
        if y == 0 and bar: ref[:px(bar)] = a[:px(bar)]
        if y == end and bar: ref[-px(bar):] = a[-px(bar):]
    Image.fromarray(ref.clip(0, 255).astype("uint8")).save(root/"reference.png"); assert (ref >= 0).all()
    for n in runs:
        run = root/n; out = dict(run=f"{case}-{sys.argv[2]}-{n}", load=os.getloadavg()[0]); app = PutGD(run)
        try:
            go(0); clear(view, run, sc); view.pointer(128+w//2, 32+h//2); time.sleep(.5)
            a = shot(run/"before.png")[Y:Y+H, X:X+W]; d = np.abs(a[:px(bar)+px(body)]-ref[:px(bar)+px(body)]).max(2) > 16; out["pageVisible"] = int(d.sum()) < 1200*sc*sc; assert out["pageVisible"], int(d.sum())
            if n[0] == "c":   # an old warning card of put.gd's own kind lies over the region at the start, as in #2828
                card = subprocess.run(["notify-send", "-p", "-a", "put.gd", "-u", "critical", "Scrolling capture may have gaps", "Parts of this image may be missing or repeated, so check it against the page. (test card)"], env=app_env(), capture_output=True, text=True, check=True).stdout.strip(); time.sleep(1.2); shot(run/"card.png")
            tok = app("scroll.prepare", {"rect": [128, 32, w, h], "maxHeight": 30000, "driver": "user" if n[0] in "hc" else "putgd"})["id"]; app("scroll.start", {"id": tok}); t0 = time.monotonic(); stopped = False
            if n[0] in "hc":
                time.sleep(1.2)
                for s in [-1]*6+[1]*2+[-1]*(end//80+8): wheel.wheel(s); time.sleep(.22)
                time.sleep(1.2); view.screenshot(str(run/"end.png")); app("scroll.stop", {"id": tok}); stopped = True
            while (s := app("scroll.inspect", {"id": tok}))["state"] not in ("done", "failed", "cancelled"):
                if s.get("paused") and not stopped: out["paused"] = s.get("pausedBy"); stopped = True; view.screenshot(str(run/"paused.png")); app("scroll.stop", {"id": tok})
                assert time.monotonic()-t0 < 80; time.sleep(.3)
            out["seconds"] = round(time.monotonic()-t0); (run/"inspect.json").write_text(json.dumps(s)); out["pageAt"] = [fx()["offset"], end]
            out["end"] = {q: s.get(q) for q in ("endReason", "endedLost", "frames", "framesPlaced", "framesSkipped", "foundAgain", "pinnedRegions", "mismatched", "orderUnsure")}
            f = app.saved(); (run/"artifact.png").hardlink_to(f); im = np.asarray(Image.open(f).convert("RGB")).astype(int); out["size"] = im.shape[1::-1]; out["wanted"] = [W, tall]
            k = min(len(im), tall); bad = np.abs(im[:k]-ref[:k]).max(2) > 16; step = px(40); rb = [r for r in range(rows) if px(bar)+r*step+step > k or bad[px(bar)+r*step:px(bar)+(r+1)*step].any()]
            out["rowsWrong"] = len(rb); out["firstWrong"] = rb[:3]; ys, xs = np.where(bad); out["wrongPixels"] = len(ys); out["box"] = [int(v) for v in (xs.min(), ys.min(), xs.max(), ys.max())] if len(ys) else None
            c = np.bincount(xs, minlength=W); out["badColumns"] = [int(np.where(c > 0)[0].size), [int(q) for q in np.where(c > k*.2)[0][[0, -1]]] if (c > k*.2).any() else None]
        except Exception as e: out["error"] = repr(e); view.screenshot(str(run/"error.png"))
        finally:
            if n[0] == "c": subprocess.run(["gdbus", "call", "--session", "-d", "org.freedesktop.Notifications", "-o", "/org/freedesktop/Notifications", "-m", "org.freedesktop.Notifications.CloseNotification", card], env=app_env(), capture_output=True)
            time.sleep(2); view.screenshot(str(run/"after.png")); app.quit(); (run/"result.json").write_text(json.dumps(out)); print(json.dumps(out), flush=True)
finally:
    if wheel: wheel.close()
    if g: g.terminate(); g.wait(8)
    if sc != 1: scale(1); subprocess.run(["systemctl", "--user", "stop", unit+".timer"], env=app_env())
