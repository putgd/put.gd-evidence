"""#3229, #2725 on a real Plasma desktop: a full-screen Qt text page that hangs now and then, driven by put.gd's own auto-scroll.
kt.py NAME PAUSE [top]   PAUSE = seconds the page hangs each time (0: never); top: begin in the middle, "start at the top" on.
Needs the desktop lock; rt.py says which put.gd runs. The page and put.gd are ours and end with the run."""
import json, random, re, signal, sys, threading, time
from rt import *
from dolphin_cards import clear
name, pause, top = sys.argv[1], float(sys.argv[2]), "top" in sys.argv[3:]
rows = 300; run = ROOT/"runs"/name; app = PutGD(run, {"scrollCaptureFromTop": top}); page = run/"page"; page.mkdir()
fix = ROOT/"tree/tools/lab/surface_driver/fixtures"; out = dict(run=name, pause=pause, top=top); going = True; host = view = None
def front(pid):
    f = run/"k.js"; f.write_text("for(const w of workspace.windowList()){if(w.pid==%d){workspace.activeWindow=w;workspace.raiseWindow(w)}}" % pid)
    q = lambda *a: subprocess.run(["qdbus-qt6" if os.path.exists("/usr/bin/qdbus-qt6") else "qdbus6", "org.kde.KWin", *a], capture_output=True, text=True, env=app_env()).stdout.strip()
    i = q("/Scripting", "org.kde.kwin.Scripting.loadScript", str(f), "as3229"); q(f"/Scripting/Script{i}", "org.kde.kwin.Script.run"); time.sleep(.4); q("/Scripting", "org.kde.kwin.Scripting.unloadScript", "as3229")
def state(): return json.loads((page/"state.json").read_text())
try:
    from PIL import Image
    view = RFB(5900); time.sleep(3); clear(view, run)
    src = (fix/"scroll_host.py").read_text(); (page/"scroll_ruler.py").write_text((fix/"scroll_ruler.py").read_text())
    if top:
        src, n = re.subn(r"^    timer\.start\(50\)$", "    timer.start(50); QTimer.singleShot(700, lambda: view.verticalScrollBar().setValue(view.verticalScrollBar().maximum() // 2))", src, flags=re.M); assert n == 1
    (page/"scroll_host.py").write_text(src)
    spec = dict(rows=rows, width=440, height=720, header=0, footer=0, left=200, top=120)
    host = subprocess.Popen([str(ROOT/"venv/bin/python"), str(page/"scroll_host.py"), "qt", str(page), json.dumps(spec)], env=dict(app_env(), QT_QPA_PLATFORM="wayland"), stdout=(run/"host.log").open("w"), stderr=subprocess.STDOUT)
    t = time.monotonic()+20
    while not ((page/"state.json").exists() and state().get("ready")): assert time.monotonic() < t, "no page"; time.sleep(.2)
    front(host.pid); view.pointer(5, 1000); time.sleep(1.5); s = state(); tall = int(s["tall"]); out.update(focus=s["focus"], window=s["size"], began=s["y"], want=int(s["max"])+tall)
    view.screenshot(str(run/"start.png")); im = Image.open(run/"start.png").convert("RGB")
    assert all(im.getpixel(q) == (194, 25, 160) for q in ((1000, 600), (700, 300), (100, 900))), "something covers the page"
    def hang():
        while going:
            os.kill(host.pid, signal.SIGSTOP); time.sleep(pause); os.kill(host.pid, signal.SIGCONT); time.sleep(random.randint(0, 8)/10)
    if pause: threading.Thread(target=hang, daemon=True).start()
    tok = app("scroll.prepare", {"rect": [200, 120, 440, tall], "maxHeight": 60000, "driver": "putgd"})["id"]; t = time.monotonic()+20
    while app("scroll.inspect", {"id": tok})["state"] != "ready": assert time.monotonic() < t, "not ready"; time.sleep(.2)
    time.sleep(.8); app("scroll.start", {"id": tok}); t0 = time.monotonic(); shot = False
    while (r := app("scroll.inspect", {"id": tok}))["state"] not in ("done", "failed", "cancelled"):
        if not shot and time.monotonic()-t0 > 4: view.screenshot(str(run/"during.png")); shot = True
        if r.get("paused"): out["paused"] = r.get("pausedBy"); app("scroll.stop", {"id": tok})
        assert time.monotonic()-t0 < 110, "too long"; time.sleep(.4)
    out["seconds"] = round(time.monotonic()-t0, 1); out["end"] = {k: r.get(k) for k in ("state", "endReason", "height", "framesPlaced", "framesSkipped", "recovered")}
    going = False; view.screenshot(str(run/"after.png")); (run/"inspect.json").write_text(json.dumps(r))
    f = app.saved(); (run/"artifact.png").hardlink_to(f); out["size"] = Image.open(f).size; out["whole"] = out["size"][1] == out["want"]
except Exception as e: out["error"] = repr(e)
finally:
    going = False; time.sleep(pause+.1)
    if host and host.poll() is None:
        try: os.kill(host.pid, signal.SIGCONT)
        except OSError: pass
        host.terminate(); host.wait(8)
    app.quit(); view and view.close(); (run/"result.json").write_text(json.dumps(out)); print(json.dumps(out), flush=True)
