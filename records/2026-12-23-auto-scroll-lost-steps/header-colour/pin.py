"""#2706: pinned header and footer. pin.py BROWSER SELECTION RUNS   (one browser window, several captures)"""
import json, sys, time, subprocess
import numpy as np
from pathlib import Path
from rt import *
from PIL import Image
import browser_probe as bp
from dolphin_cards import clear
kind, sel, runs = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
E.update(app_env())
view = RFB(5900); root = ROOT/"runs"/f"pinbr-{kind}-{sel}-{runs[0]}"; root.mkdir(mode=0o700, parents=True)
import shutil
for f in ("chat.html", "motion.gif"): shutil.copy(ROOT/"chat"/f, root/f)   # the browser's sandbox sees only this folder
url = f"file://{root}/chat.html?ruler&n=240"
proc, old, name = bp.browser_open(root, kind); b = bp.wait_browser(kind, proc)
def kwin(js):
    f = root/"k.js"; f.write_text(js)
    q = lambda *a: subprocess.run(["qdbus-qt6" if os.path.exists("/usr/bin/qdbus-qt6") else "qdbus6", "org.kde.KWin", *a], capture_output=True, text=True, env=app_env()).stdout.strip()
    i = q("/Scripting", "org.kde.kwin.Scripting.loadScript", str(f), "as3229"); print("kwin script", repr(i), file=sys.stderr); q(f"/Scripting/Script{i}", "org.kde.kwin.Script.run"); time.sleep(.4); q("/Scripting", "org.kde.kwin.Scripting.unloadScript", "as3229")
cls = "chromium" if kind == "chromium" else "firefox"
def shot(p): view.screenshot(str(p)); return np.asarray(Image.open(p).convert("RGB")).astype(int)
def yy(v): b.js(f"document.querySelector('section').scrollTop={v};return 1")
FRONT = "for(const w of workspace.windowList()){if(String(w.resourceClass).toLowerCase().includes('%s')){console.info('as3229 raise '+w.resourceClass);workspace.activeWindow=w;workspace.raiseWindow(w)}}" % cls
try:
    time.sleep(3)
    kwin("for(const w of workspace.windowList()){console.info('as3229 '+w.resourceClass+' '+JSON.stringify(w.frameGeometry));if(String(w.resourceClass).toLowerCase().includes('%s')){w.setMaximize(false,false);w.frameGeometry={x:120,y:26,width:1620,height:980};workspace.activeWindow=w}}" % cls)
    b.navigate("about:blank"); time.sleep(.5)
    b.js("document.documentElement.style.background='#ff00fe';return 1"); view.pointer(5, 1000); time.sleep(.7)
    a = shot(root/"cal.png"); ys, xs = np.where((a[:, :, 0] > 249) & (a[:, :, 1] < 6) & (a[:, :, 2] > 249))
    X, Y, W, H = int(xs.min()), int(ys.min()), int(np.ptp(xs))+1, int(np.ptp(ys))+1
    b.navigate(url); time.sleep(1.2)
    q = b.js("const s=document.querySelector('section').getBoundingClientRect(),e=document.querySelector('section');return {x:s.x,y:s.y,w:s.width,h:s.height,sh:e.scrollHeight,ch:e.clientHeight,cw:e.clientWidth,dpr:devicePixelRatio}")
    sx, sy, sh, ch, cw = map(int, (q["x"], q["y"], q["sh"], q["ch"], q["cw"]))
    # what the desktop shows of the page, screen by screen
    page = np.zeros((sh, cw, 3), int); top = 0
    while True:
        yy(top); time.sleep(.35); got = int(b.js("return document.querySelector('section').scrollTop"))
        a = shot(root/"ref.png"); page[got:got+ch] = a[Y+sy:Y+sy+ch, X+sx:X+sx+cw]
        if got+ch >= sh: break
        top += ch-40
    Image.fromarray(page.astype("uint8")).save(root/"reference.png")
    pane0 = None
    for n in runs:
        run = ROOT/"runs"/f"pin-{kind}-{sel}-{n}"; out = dict(run=run.name, rect0=[X, Y, W, H], dom=q, load=os.getloadavg()[0])
        app = PutGD(run)
        try:
            clear(view, run); time.sleep(1); yy(0)
            for _ in range(5):
                kwin(FRONT); view.pointer(700, 540); time.sleep(.6); a = shot(run/"start.png")
                seen = int((abs(a[Y+sy:Y+sy+ch, X+sx:X+sx+cw]-page[:ch]).max(2) > 24).sum())
                if seen < 400: break
            assert seen < 400, f"something covers the page: {seen} pixels"
            rect = [X, Y, W, H] if sel == "pane" else [X+sx, Y+sy, cw, ch]
            tok = app("scroll.prepare", {"rect": rect, "maxHeight": 30000, "driver": "putgd"})["id"]; app("scroll.start", {"id": tok})
            t = time.monotonic()+100
            while (s := app("scroll.inspect", {"id": tok}))["state"] not in ("done", "failed", "cancelled"):
                if s.get("paused"): out["paused"] = s.get("pausedBy"); app("scroll.stop", {"id": tok})
                assert time.monotonic() < t, "too long"; time.sleep(.5)
            out["end"] = {k: s.get(k) for k in ("state", "endReason", "truncated", "framesPlaced", "framesSkipped", "recovered", "pinnedRegions")}
            (run/"inspect.json").write_text(json.dumps(s)); f = app.saved(); (run/"artifact.png").hardlink_to(f)
            im = np.asarray(Image.open(f).convert("RGB")).astype(int); out["size"] = im.shape[1::-1]
            ox, oy = (sx, sy) if sel == "pane" else (0, 0)
            body = im[oy:oy+sh, ox:ox+cw]; h = min(len(body), sh); body = body[:h]; want = page[:h]
            out["wantH"] = sh+(H-ch if sel == "pane" else 0)
            pin = (abs(body-np.array([0x16, 0x1b, 0x26])).max(2) <= 3); wpin = (abs(want-np.array([0x16, 0x1b, 0x26])).max(2) <= 3)
            bad = pin & ~wpin; r = np.where(bad.sum(1) > 10)[0]
            out["pinRows"], out["pinPixels"] = len(r), int(bad.sum()); out["pinAt"] = r[:8].tolist()
            far = abs(body-want).max(2) > 24; r = np.where(far.sum(1) > 4)[0]; out["wrongRows"], out["wrongPixels"], out["wrongAt"] = len(r), int(far.sum()), [r[:5].tolist(), r[-5:].tolist()]
            code = lambda z: [sum(1 << i for i in range(16) if z[y, 14+12*i].sum() < 380) for y in range(20, len(z), 40)]
            ids = code(body); out["rows"] = f"{sum(a == b for a, b in zip(ids, range(240)))}/240"; out["badRows"] = [i for i, a in enumerate(ids) if a != i][:10]
            if sel == "pane":
                first = a[Y:Y+H, X:X+W]
                out["headerWrong"] = int((abs(im[:sy, sx:sx+cw]-first[:sy, sx:sx+cw]).max(2) > 24).sum()); g = H-sy-ch
                out["footerWrong"] = int((abs(im[-g:, sx:sx+cw]-first[-g:, sx:sx+cw]).max(2) > 24).sum())
        except Exception as e: out["error"] = repr(e)
        finally: app.quit(); (run/"result.json").write_text(json.dumps(out)); print(json.dumps(out), flush=True)
finally: bp.browser_close(proc, old, name, b, kind); view.close()
