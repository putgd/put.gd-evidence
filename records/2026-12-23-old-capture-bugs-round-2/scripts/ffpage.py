"""#2819 and #2821 in Firefox at 100%, the map suite's own page. ffpage.py sticky|full RUNS...  (h = by hand, a = auto-scroll)"""
import json, shutil, sys, time, subprocess
from rt import *
from PIL import Image
from dolphin_cards import clear
sys.path.insert(0, str(ROOT/"suite"))
from scroll_ruler import Layout, score
from browser_protocol import Marionette, MARIONETTE
kind, runs = sys.argv[1], sys.argv[2:]
spec = dict(rows=100, width=1000, height=720, header=40, footer=40, left=200, top=120) if kind == "sticky" else dict(rows=100, width=1920, height=1080, header=0, footer=0, left=0, top=0, bare=True)
root = ROOT/"runs"/f"{kind}-{runs[0]}"; prof = Path.home()/"snap/firefox/common"/f"rt101-{kind}-{runs[0]}"; prof.mkdir(parents=True, mode=0o700); root.mkdir()
view = RFB(5900); srv = ff = wheel = b = None
def state(): return json.loads((root/"state.json").read_text())
BURSTS = (6, 2, 5, 4, 6, 5, 4, 3, 2)
def turn(sign, n):
    for _ in range(n): wheel.wheel(sign); time.sleep(.09)
    time.sleep(.45)
try:
    srv = subprocess.Popen([sys.executable, str(ROOT/"suite/scroll_host.py"), "page", str(root), json.dumps(spec)])
    while not (root/"address.json").exists(): time.sleep(.1)
    url = json.loads((root/"address.json").read_text())["url"]
    pref = {"marionette.port": MARIONETTE, "browser.shell.checkDefaultBrowser": False, "browser.startup.homepage_override.mstone": "ignore", "datareporting.policy.dataSubmissionEnabled": False, "widget.gtk.overlay-scrollbars.enabled": False, "termsofuse.bypassNotification": True, "browser.aboutwelcome.enabled": False}
    (prof/"user.js").write_text("".join(f"user_pref({json.dumps(k)},{json.dumps(v)});\n" for k, v in pref.items()))
    ff = subprocess.Popen(["/snap/bin/firefox", "--marionette", "-no-remote", "-profile", str(prof), "--kiosk", url], env=dict(app_env(), MOZ_ENABLE_WAYLAND="1", PATH=E["PATH"]+":/snap/bin"), stdout=(root/"ff.log").open("w"), stderr=subprocess.STDOUT, start_new_session=True)
    t = time.monotonic()+60
    while not b:
        try: b = Marionette()
        except OSError: assert time.monotonic() < t; time.sleep(.5)
    while not ((root/"state.json").exists() and state()["ready"] and state()["size"] == [1920, 1080]): assert time.monotonic() < t; time.sleep(.3)
    wheel = Wheel(); rect = [spec["left"], spec["top"], spec["width"], spec["height"]]; px, py = 700, 480
    lay = Layout(width=spec["width"], header=spec["header"], footer=spec["footer"]); tall = 100*40+spec["header"]+spec["footer"]
    for n in runs:
        run = root/n; out = dict(run=f"{kind}-{n}", load=os.getloadavg()[0]); app = PutGD(run)
        try:
            b.js("scrollTo({top:0,behavior:'instant'});return 1"); clear(view, run); view.pointer(px, py); time.sleep(.7); view.screenshot(str(run/"before.png"))
            p = Image.open(run/"before.png").convert("RGB").crop((rect[0], rect[1], rect[0]+rect[2], rect[1]+min(rect[3], 680))); out["pageVisible"] = str(score(p, Layout(width=lay.width, header=lay.header), height=p.height))[:200]
            tok = app("scroll.prepare", {"rect": rect, "maxHeight": 30000, "driver": "user" if n[0] == "h" else "putgd"})["id"]; app("scroll.start", {"id": tok}); t0 = time.monotonic(); stopped = False
            if n[0] == "h":
                time.sleep(1); i = 0
                while state()["y"] < state()["max"]-1:
                    turn(-1, BURSTS[i % 9]); i += 1
                    if i == 3: turn(1, 2)
                    assert i < 60
                time.sleep(1); view.screenshot(str(run/"end.png")); app("scroll.stop", {"id": tok}); stopped = True
            while (s := app("scroll.inspect", {"id": tok}))["state"] not in ("done", "failed", "cancelled"):
                if s.get("paused") and not stopped: out["paused"] = s.get("pausedBy"); stopped = True; view.screenshot(str(run/"paused.png")); app("scroll.stop", {"id": tok})
                assert time.monotonic()-t0 < 90; time.sleep(.3)
            out["seconds"] = round(time.monotonic()-t0); (run/"inspect.json").write_text(json.dumps(s)); out["pageAt"] = [state()["y"], state()["max"]]
            out["end"] = {q: s.get(q) for q in ("endReason", "endedLost", "framesPlaced", "framesSkipped", "foundAgain", "pinnedRegions")}
            f = app.saved(); (run/"artifact.png").hardlink_to(f); im = Image.open(f).convert("RGB"); out["size"] = im.size
            r = score(im, lay, height=tall); out["ok"] = r.ok; out["score"] = str(r); out["cards"] = [x for x in (run/"trace.log").read_text(errors="replace").splitlines() if "missing or repeated" in x or "Lost track" in x][:2]
        except Exception as e: out["error"] = repr(e); view.screenshot(str(run/"error.png"))
        finally:
            time.sleep(.6); view.screenshot(str(run/"after.png")); app.quit(); (run/"result.json").write_text(json.dumps(out)); print(json.dumps(out), flush=True)
finally:
    if wheel: wheel.close()
    try: b and b.cmd("Marionette:Quit", {"flags": ["eForceQuit"]})
    except Exception: pass
    if ff:
        try: ff.wait(8)
        except subprocess.TimeoutExpired: ff.terminate()
    if srv: srv.terminate()
