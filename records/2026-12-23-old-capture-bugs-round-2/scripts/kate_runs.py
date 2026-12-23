wheel = Wheel(); px, py = int(1300/sc), int(600/sc); W, H = round(1920/sc), round(1080/sc)
def top():
    for _ in range(45): wheel.wheel(1); time.sleep(.02)
    time.sleep(.8)
view.pointer(px, py); time.sleep(.3); top()
for n in range(6):
    shot(root/f"still-{n}.png")
    for _ in range(8): wheel.wheel(-1); time.sleep(.06)
    time.sleep(.6)
for n in runs:
    run = ROOT/"runs"/f"kate-{sys.argv[1]}-{runs[0]}"/n; out = dict(run=n, load=os.getloadavg()[0]); app = PutGD(run)
    try:
        clear(view, run, sc); view.pointer(px, py); time.sleep(.3); top(); shot(run/"before.png")
        tok = app("scroll.prepare", {"rect": [0, 0, W, H], "maxHeight": 30000, "driver": "user" if n[0] == "h" else "putgd"})["id"]; app("scroll.start", {"id": tok}); t0 = time.monotonic()
        stopped = False
        if n[0] == "h":
            time.sleep(1.2)
            for _ in range(34): wheel.wheel(-1); time.sleep(.33)
            time.sleep(1); view.screenshot(str(run/"end.png")); app("scroll.stop", {"id": tok}); stopped = True
        while (s := app("scroll.inspect", {"id": tok}))["state"] not in ("done", "failed", "cancelled"):
            if s.get("paused") and not stopped: out["paused"] = s.get("pausedBy"); stopped = True; view.screenshot(str(run/"paused.png")); app("scroll.stop", {"id": tok})
            assert time.monotonic()-t0 < 90; time.sleep(.3)
        out["seconds"] = round(time.monotonic()-t0); (run/"inspect.json").write_text(json.dumps(s))
        out["end"] = {q: s.get(q) for q in ("state", "endReason", "endedLost", "framesPlaced", "framesSkipped", "recovered", "foundAgain", "pinnedRegions", "steps", "warnings", "warning")}
        f = app.saved(); (run/"artifact.png").hardlink_to(f); out["size"] = Image.open(f).size
    except Exception as e: out["error"] = repr(e); view.screenshot(str(run/"error.png"))
    finally: app.quit(); (run/"result.json").write_text(json.dumps(out)); print(json.dumps(out), flush=True)
