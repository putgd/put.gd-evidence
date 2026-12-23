"""#2710 and #2721: Firefox at 125%, 120-row chat page, auto-scroll. ff125.py W H RUNS..."""
import http.server, json, sys, threading, time, subprocess, functools
import numpy as np
from rt import *
from PIL import Image
from browser_protocol import Marionette, MARIONETTE
from dolphin_cards import clear
w, h, runs = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3:]
root = ROOT/"runs"/f"ffbr-{w}-{runs[0]}"; prof = root/"profile"; prof.mkdir(parents=True, mode=0o700)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
web = root/"web"; web.mkdir(); (web/"fixture.html").write_bytes((ROOT/"fixture.html").read_bytes()); (web/"cal.html").write_text('<!doctype html><body style="margin:0;background:#ff00ff;overflow:hidden"></body>')
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(web))); threading.Thread(target=srv.serve_forever, daemon=True).start()
base_url = f"http://127.0.0.1:{srv.server_port}"
def scale(v): subprocess.run(["kscreen-doctor", f"output.HDMI-A-1.scale.{v}"], env=app_env(), check=True, capture_output=True); time.sleep(2.5)
def now():
    o = json.loads(subprocess.run(["kscreen-doctor", "-j"], env=app_env(), capture_output=True, text=True).stdout)["outputs"]; return [x["scale"] for x in o if x["connected"] and x["enabled"]]
assert now() == [1], now()
unit = f"rt101-scale-{runs[0]}-{w}"
subprocess.run(["systemd-run", "--user", "--quiet", "--collect", "--on-active=1500", f"--unit={unit}", "--setenv=WAYLAND_DISPLAY="+E["RT_WL"], "--setenv=QT_QPA_PLATFORM=wayland", "kscreen-doctor", "output.HDMI-A-1.scale.1"], check=True, env=app_env())
ff = b = None
try:
    scale(1.25); view = RFB(5900); shot = lambda p: (view.screenshot(str(p)), np.asarray(Image.open(p).convert("RGB")).astype(int))[1]
    pref = {"marionette.port": MARIONETTE, "browser.shell.checkDefaultBrowser": False, "browser.startup.homepage_override.mstone": "ignore", "datareporting.policy.dataSubmissionEnabled": False, "browser.tabs.warnOnClose": False, "widget.gtk.overlay-scrollbars.enabled": False, "termsofuse.bypassNotification": True, "browser.aboutwelcome.enabled": False}
    (prof/"user.js").write_text("".join(f"user_pref({json.dumps(k)},{json.dumps(v)});\n" for k, v in pref.items()))
    ff = subprocess.Popen(["/snap/bin/firefox", "--marionette", "-no-remote", "-profile", str(prof), "--width", str(w), "--height", str(h), base_url+"/cal.html"], env=dict(app_env(), MOZ_ENABLE_WAYLAND="1", PATH=E["PATH"]+":/snap/bin"), stdout=(root/"ff.log").open("w"), stderr=subprocess.STDOUT, start_new_session=True)
    t = time.monotonic()+30
    while not b:
        try: b = Marionette()
        except OSError: assert time.monotonic() < t; time.sleep(.5)
    b.cmd("WebDriver:SetWindowRect", {"width": w, "height": h}); time.sleep(1.5); view.pointer(5, 5); time.sleep(.5)
    a = shot(root/"cal.png"); ys, xs = np.where((a[:, :, 0] >= 245) & (a[:, :, 1] <= 10) & (a[:, :, 2] >= 245)); full = [int(xs.min()), int(ys.min()), int(np.ptp(xs))+1, int(np.ptp(ys))+1]
    rx, ry, rw, rh = [round(v/1.25) for v in full]; rect = [rx, ry, rw-24, rh-4]; dx, dy, dw, dh = [round(v*1.25) for v in rect]
    b.navigate(base_url+"/fixture.html?mode=chat&seed=2698&n=120"); time.sleep(1.2)
    m = b.js("return {dpr:devicePixelRatio,w:innerWidth,h:innerHeight,doc:document.documentElement.scrollHeight}")
    # the page as the desktop shows it
    ref = np.full((6000, dw, 3), -1, int); y = 0
    while True:
        b.js(f"scrollTo({{top:{y},behavior:'instant'}});return 1"); time.sleep(.35); g = b.js("return scrollY"); a = shot(root/"ref.png")[dy:dy+dh, dx:dx+dw]; p = round(g*1.25); n = min(dh, 6000-p); ref[p:p+n] = a[:n]
        if g+1 < y: break
        y += 320
    Image.fromarray(ref.clip(0, 255).astype("uint8")).save(root/"reference.png")
    def ids(z):
        xs = [int((8*k+4)*1.25) for k in range(18)]; q = z[:, xs]; mn, mx = q.min(2), q.max(2); v = ((mn > 170)*(1 << np.arange(18))).sum(1)-65536; return np.where(((mn > 170) | (mx < 85)).all(1), v, -9)
    print(json.dumps(dict(full=full, rect=rect, dev=[dx, dy, dw, dh], m=m, refRight=int((ids(ref) == np.arange(6000)//50).sum()))), flush=True)
    for n in runs:
        run = ROOT/"runs"/f"ff-{w}-{n}"; out = dict(run=run.name, load=os.getloadavg()[0]); app = PutGD(run)
        try:
            b.js("scrollTo(0,0);return 1"); clear(view, run, 1.25); time.sleep(.4); view.click(rx+rw//2 if E.get("RT_LOGICAL") else dx+dw//2, ry+rh//2 if E.get("RT_LOGICAL") else dy+dh//2); time.sleep(.4)
            tok = app("scroll.prepare", {"rect": rect, "maxHeight": 30000, "driver": "putgd"})["id"]; app("scroll.start", {"id": tok}); t0 = time.monotonic(); stopped = False
            while (s := app("scroll.inspect", {"id": tok}))["state"] not in ("done", "failed", "cancelled"):
                if s.get("paused") and not stopped: out["paused"] = s.get("pausedBy"); stopped = True; view.screenshot(str(run/"paused.png")); app("scroll.stop", {"id": tok})
                if time.monotonic()-t0 > 100 and not stopped: stopped = out["timeout"] = True; app("scroll.stop", {"id": tok})
                assert time.monotonic()-t0 < 150; time.sleep(.4)
            out["seconds"] = round(time.monotonic()-t0); (run/"inspect.json").write_text(json.dumps(s))
            out["end"] = {k: s.get(k) for k in ("state", "endReason", "endedLost", "truncated", "framesPlaced", "framesSkipped", "recovered", "foundAgain", "pinnedRegions", "steps", "framesPerSecond")}
            f = app.saved(); (run/"artifact.png").hardlink_to(f); im = np.asarray(Image.open(f).convert("RGB")).astype(int); out["size"] = im.shape[1::-1]
            v = ids(im); want = np.arange(len(im))//50; bad = np.where(v != want)[0]; rows = v[25::50][:120]
            out["wrongLines"] = len(bad); out["wrongAt"] = bad[:6].tolist(); out["badRows"] = [[i, int(q)] for i, q in enumerate(rows) if q != i][:8]; out["last"] = int(v[-10])
            k = min(len(im), 6000); far = (abs(im[:k]-ref[:k]).max(2) > 48) & (ref[:k, :, 0] >= 0); out["wrongPixels"] = int(far.sum()); out["wrongShare"] = round(float(far.mean()), 5); r = np.where(far.sum(1) > 40)[0]; out["wrongPixelRows"] = [len(r), r[:5].tolist()]
            lg = (run/"trace.log").read_text(errors="replace"); out["lostFrames"] = lg.count("state lost")
        except Exception as e: out["error"] = repr(e); view.screenshot(str(run/"error.png"))
        finally: app.quit(); (run/"result.json").write_text(json.dumps(out)); print(json.dumps(out), flush=True)
finally:
    try: b and b.cmd("Marionette:Quit", {"flags": ["eForceQuit"]})
    except Exception: pass
    if ff:
        try: ff.wait(8)
        except subprocess.TimeoutExpired: ff.terminate()
    scale(1); print("scale", now(), flush=True); subprocess.run(["systemctl", "--user", "stop", unit+".timer"], env=app_env()); srv.shutdown()
