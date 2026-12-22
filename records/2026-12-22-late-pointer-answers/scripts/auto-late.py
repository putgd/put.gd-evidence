"""auto-late.py RUN PACKAGE SHA COMMIT MODE : one auto-scroll capture of the #3036 ruler page in Chromium with Hyprland's answers about the pointer held back (relay.py, MODE).
Where auto-scroll stops before the end of the page, Done follows three seconds later, as a user would press it."""
import hashlib, json, os, re, shutil, subprocess, sys, time
from pathlib import Path
from PIL import Image

run, package, sha, commit = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(strict=True), sys.argv[3], sys.argv[4]
W, H, TOP, N, ROW, FIRST = 1280, 800, 280, 123, 40, 7   # the page has rows 0 to 129, the capture starts at row 7
mode = sys.argv[5]
os.umask(0o077); run.mkdir(mode=0o700)
for name in ("config", "state", "cache", "archive", "chrome"): (run/name).mkdir()
runtime = Path(os.environ["XDG_RUNTIME_DIR"]); socket = runtime/"putgd/session.sock"
assert not socket.exists(), "put.gd is already running"
assert hashlib.sha256(package.read_bytes()).hexdigest() == sha
env = dict(os.environ, XDG_CONFIG_HOME=str(run/"config"), XDG_STATE_HOME=str(run/"state"), XDG_CACHE_HOME=str(run/"cache"),
           PUTGD_RECORD_DEBUG_LOG=str(run/"trace.log"), PUTGD_VERSION_COUNT="0")

level = lambda row, col: ((row*571+col*941+row*col*47) % 997)/997
def html():
    out = [f"<!doctype html><meta charset=utf-8><title>loading</title><style>html{{scrollbar-width:none}}body{{margin:0;background:#fff;position:relative;"
           f"height:{(FIRST+N)*ROW}px}}div{{position:absolute;left:0;width:{W}px;height:{ROW}px;font:20px/{ROW}px 'Liberation Sans',Arial,sans-serif;color:#0a0f1c}}"
           "b{position:absolute;top:3px;width:52px;height:34px}i{position:absolute;top:0;width:16px;height:40px}span{position:absolute;left:24px}</style>"]
    for row in range(FIRST+N):
        out.append(f"<div style='top:{row*ROW}px;background:{'#ecd4f7' if row % 2 else '#c2d4f8'}'><span>Synthetic row {row:03}</span>")
        out += [f"<b style='left:{324+56*b}px;background:{'#141414' if row >> b & 1 else '#f7f7f7'}'></b>" for b in range(10)]
        out += [f"<i style='left:{884+16*c}px;background:rgb({round(level(row, c)*255)},{round((1-level(row, c))*255)},79)'></i>" for c in range(19)]
        out.append("</div>")
    out.append("<script>document.fonts.ready.then(()=>requestAnimationFrame(()=>requestAnimationFrame(()=>{document.title='ruler ready'})))</script>")
    return "".join(out)

def call(method, params=None):
    done = subprocess.run([str(package), "--cli", method, json.dumps(params or {})], env=env, capture_output=True, text=True, timeout=40)
    reply = json.loads(done.stdout)
    if not reply.get("ok"): raise RuntimeError(f"{method}: {reply.get('error')}")
    return reply.get("result") or {}

def wait_for(probe, seconds=30, pause=.3):
    limit = time.monotonic()+seconds
    while time.monotonic() < limit:
        value = probe()
        if value: return value
        time.sleep(pause)
    raise RuntimeError("timed out: "+probe.__name__)

def wrong_rows(im):
    """Every row of the picture, looked at in three lines: the number its bars spell, and its colours."""
    bad = []
    for line in range(im.height//ROW):
        row = FIRST+line; seen = [sum((im.getpixel((350+56*b, line*ROW+dy))[0] < 125) << b for b in range(10)) for dy in (6, 20, 33)]
        off = [c for c in range(19) for dy in (4, 20, 36) if abs(im.getpixel((892+16*c, line*ROW+dy))[0]-level(row, c)*255) > 6]
        if seen != [row]*3 or off: bad.append(dict(row=row, bars=seen, colours=len(off)))
    return bad

result = dict(commit=commit, packageSha256=sha, mode=mode, cpus=os.cpu_count())
resident = browser = session = relay = None; busy = []
hypr = runtime/"hypr"; stand_in = hypr/f"late-{run.name}"
def pointer():
    p = json.loads(subprocess.run(["hyprctl", "-j", "cursorpos"], capture_output=True, text=True, check=True).stdout); return [p["x"], p["y"]]
def mark(what): open(run.parent/"marks.log", "a").write(f"{what} {run.name}\n")
try:
    relay = subprocess.Popen([sys.executable, str(Path(__file__).with_name("relay.py")), str(hypr/os.environ["HYPRLAND_INSTANCE_SIGNATURE"]/".socket.sock"), str(stand_in), mode, str(run)])
    wait_for((run/"relay.ready").exists, 10)
    env["HYPRLAND_INSTANCE_SIGNATURE"] = stand_in.name   # put.gd only; this script and the browser use the real one
    resident = subprocess.Popen([str(package), "--background"], env=env, stdin=subprocess.DEVNULL, stdout=(run/"putgd.log").open("w"), stderr=subprocess.STDOUT)
    wait_for(socket.exists, 40)
    result["build"] = call("diagnostics")["build"]; assert result["build"]["gitCommit"] == commit, result["build"]
    settings = call("settings.get"); actions = settings["document"]["actions"]
    for action in actions.values():
        if isinstance(action, dict) and "destination" in action: action.update(destination="local", profileId=None)
    call("settings.patch", dict(patch=dict(actions=actions, archive=dict(keepUploads=True, root=str(run/"archive"))), expectedRevision=settings["metadata"]["observedRevision"]))
    (run/"page.html").write_text(html())
    # The browser has to stand on the whole screen before anything counts. Where it doesn't, it is put there or started again.
    def clients(): return json.loads(subprocess.run(["hyprctl", "-j", "clients"], capture_output=True, text=True).stdout or "[]")
    def page_shown():
        for c in clients():
            if c["title"].startswith("ruler ready") and c["size"] == [1920, 1080] and c["at"] == [0, 0]: return c
    result["starts"] = []
    for attempt in range(4):
        browser = subprocess.Popen(["chromium", "--user-data-dir="+str(run/f"chrome{attempt}"), "--no-first-run", "--no-default-browser-check", "--password-store=basic",
                                    "--disable-session-crashed-bubble", "--disable-features=Translate", "--disable-component-update", "--disable-sync",
                                    "--kiosk", (run/"page.html").as_uri()], stdin=subprocess.DEVNULL, stdout=(run/f"chrome{attempt}.log").open("w"), stderr=subprocess.STDOUT)
        limit = time.monotonic()+45; asked = 0
        while time.monotonic() < limit and not page_shown():
            mine = [c for c in clients() if "hrom" in c.get("class", "")]
            if mine and time.monotonic() > limit-30 and asked < 2 and mine[0]["size"] != [1920, 1080]:
                subprocess.run(["hyprctl", "dispatch", "focuswindow", "address:"+mine[0]["address"]], capture_output=True)
                subprocess.run(["hyprctl", "dispatch", "fullscreen", "0"], capture_output=True); asked += 1; time.sleep(3)
            time.sleep(.3)
        seen = [dict(title=c["title"][:40], size=c["size"], at=c["at"], cls=c.get("class"), workspace=(c.get("workspace") or {}).get("name")) for c in clients()]
        result["starts"].append(dict(ok=bool(page_shown()), seconds=round(time.monotonic()-limit+45, 1), askedFullscreen=asked, windows=seen))
        if result["starts"][-1]["ok"]: break
        browser.terminate()
        try: browser.wait(10)
        except subprocess.TimeoutExpired: browser.kill(); browser.wait(10)
        time.sleep(2)
    assert result["starts"][-1]["ok"], "the page never stood on the whole screen"
    time.sleep(2.5)
    session = call("scroll.prepare", dict(rect=[0, TOP, W, H], driver="putgd", maxHeight=30000))["id"]
    wait_for(lambda: call("scroll.inspect", dict(id=session))["state"] == "ready", 20)
    call("scroll.start", dict(id=session)); (run/"armed").touch(); began = time.monotonic()
    def finished():
        state = call("scroll.inspect", dict(id=session)); return state if state["state"] in ("done", "failed", "cancelled") or state.get("paused") else None
    state = wait_for(finished, 150, .2); result["seconds"] = round(time.monotonic()-began, 1)
    if state.get("paused"):
        at = [pointer()]; mark("SHOT"); result["pausedAt"] = round(time.time(), 3)
        time.sleep(3); at.append(pointer())
        result.update(pausedBy=state.get("pausedBy"), activity=state.get("activity"), heightAtPause=state.get("height"), pointerAfterPause=at)
        state = call("scroll.stop", dict(id=session))
    result["observed"] = state
    def saved():
        found = list((run/"archive").rglob("*.png")); return found[0] if len(found) == 1 else None
    try: picture = wait_for(saved, 20)
    except RuntimeError: picture = None
    result["saved"] = bool(picture)
    if picture:
        time.sleep(.5); shutil.copyfile(picture, run/"artifact.png")
        im = Image.open(picture).convert("RGB"); bad = wrong_rows(im)
        result.update(imageSize=list(im.size), wrong=bad[:12], wrongRows=len(bad), pixels=hashlib.sha256(im.tobytes()).hexdigest()[:16])
        # a stopped capture is right when it holds the page's rows from the first on, none wrong
        result["complete"] = im.size == (W, N*ROW) and not bad
        result["rightAsFar"] = im.size[0] == W and im.height >= H and not bad
    text = (run/"trace.log").read_text(errors="replace")
    result["slowChecks"] = [int(v) for v in re.findall(r"the pointer check took (\d+) ms", text)]
    result.update(warned=bool(result["observed"].get("mismatched") or result["observed"].get("note")), status="observed")
except BaseException as error:
    result.update(status="invalid", error=f"{type(error).__name__}: {error}"); raise
finally:
    (run/"result.json").write_text(json.dumps(result, indent=1)+"\n")
    for p in busy:
        try: os.killpg(p.pid, 15)
        except ProcessLookupError: pass
        p.wait(10)
    if session and result["status"] != "observed":
        try: call("scroll.cancel", dict(id=session))
        except Exception: pass
    if browser:
        browser.terminate()
        try: browser.wait(10)
        except subprocess.TimeoutExpired: browser.kill(); browser.wait(10)
    if resident:
        try: call("ui.quit")
        except Exception: pass
        try: resident.wait(15)
        except subprocess.TimeoutExpired: resident.terminate(); resident.wait(10)
    if relay: relay.terminate(); relay.wait(10)
    if stand_in.exists():
        for name in (".socket.sock", ".socket2.sock"): (stand_in/name).unlink(missing_ok=True)
        stand_in.rmdir()
    print(json.dumps({k: result.get(k) for k in ("status", "mode", "saved", "complete", "rightAsFar", "imageSize", "wrongRows", "pausedBy", "pointerAfterPause", "warned", "seconds", "pixels", "error")}))
