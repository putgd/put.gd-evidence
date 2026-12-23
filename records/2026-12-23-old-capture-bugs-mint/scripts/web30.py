"""#1558: Firefox scrolled by hand on a public page. web.py SITE START PACE RUNS..."""
import json, random, sys, time, subprocess
import numpy as np
from rt import *
from PIL import Image
import browser_probe as bp
from browser_protocol import Marionette, MARIONETTE
Image.MAX_IMAGE_PIXELS = None
site, start, pace, runs = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4:]
URL = {"github": "https://github.com/putgd/put.gd-desktop/pull/1398", "so": "https://stackoverflow.com/questions/11227809", "diagram": f"file://{ROOT}/diagram/index.html"}[site]
CAP = 30000
E.update(app_env()); E.pop("WAYLAND_DISPLAY", None)
root = ROOT/"runs"/f"web30br-{site}-{start}-{pace}-{runs[0]}"; prof = root/"profile"; prof.mkdir(parents=True, mode=0o700)
pref = {"marionette.port": MARIONETTE, "browser.aboutwelcome.enabled": False, "browser.shell.checkDefaultBrowser": False, "browser.startup.homepage_override.mstone": "ignore",
        "datareporting.policy.dataSubmissionEnabled": False, "termsofuse.bypassNotification": True, "browser.tabs.warnOnClose": False, "browser.translations.enable": False, "media.eme.enabled": False}
(prof/"user.js").write_text("".join(f"user_pref({json.dumps(k)},{json.dumps(v)});\n" for k, v in pref.items()))
view = RFB(5900)
ff = subprocess.Popen(["firefox", "--new-instance", "--no-remote", "--marionette", "--remote-allow-system-access", "--profile", str(prof), "about:blank"], env=dict(E, MOZ_ENABLE_WAYLAND="0"), stdout=(root/"ff.log").open("w"), stderr=subprocess.STDOUT)
b = bp.wait_browser("firefox", ff); wheel = None
Y = lambda: b.js("return Math.round(scrollY)")
PINS = "const l=[];for(const e of document.querySelectorAll('*')){const s=getComputedStyle(e);if(!['fixed','sticky'].includes(s.position)||s.visibility!=='visible')continue;const r=e.getBoundingClientRect();if(r.width<3||r.height<3)continue;l.push([r.x,r.width,r.height]);%s}return l"
def hold(run):
    """Stop and go my own capture process while the page rests, until put.gd has gone down to 30 frames a second."""
    import signal
    mine = [int(p) for p in subprocess.run(["pgrep", "-x", "putgd-record"], capture_output=True, text=True).stdout.split()
            if ("PUTGD_RECORD_DEBUG_LOG="+str(run)).encode() in open(f"/proc/{p}/environ", "rb").read()]
    assert len(mine) == 1, mine
    t = time.monotonic()+4
    while time.monotonic() < t: os.kill(mine[0], signal.SIGSTOP); time.sleep(.12); os.kill(mine[0], signal.SIGCONT); time.sleep(.05)
    time.sleep(1)
def reference(top, rows):
    """The page as the desktop shows it, screen by screen, middles only, at rest."""
    out = np.full((rows, VW-24, 3), -1, int); y = top; path = root/"tile.png"
    while y < top+rows:
        b.js(f"scrollTo({{top:{max(0,y-200)},behavior:'instant'}});return 1"); time.sleep(.3); got = Y()
        view.screenshot(str(path)); a = np.asarray(Image.open(path).convert("RGB")).astype(int)[VY:VY+VH, VX:VX+VW-24]
        lo, hi = (0 if got == 0 else 200), VH-(60 if site != 'so' else 140)
        end = got+hi >= DOC-VH+hi or got >= DOC-VH-2
        if end: hi = VH-4
        s, e = max(top, got+lo), min(top+rows, got+hi); out[s-top:e-top] = a[s-got:e-got]
        if end: break
        y = got+hi
    return out
def box(z):  # blur away antialiasing: 4x4 means
    h, w = z.shape[0]//4*4, z.shape[1]//4*4; return z[:h, :w].mean(2).reshape(h//4, 4, w//4, 4).mean((1, 3))
def judge(im, ref):
    """Bands of 64 rows: right in place, right elsewhere nearby (shifted), or different."""
    n = min(len(im), len(ref)); left, right = 330, im.shape[1]-40; res = dict(bands=0, right=0, shifted=[], different=[])
    if site == "github": left, right = 60, 1000
    elif site == "diagram": left, right = 60, 1500
    else: left, right = 590, 1230   # the text column: the sign-in card and the changing ads are beside it
    for y in range(0, n-64, 64):
        g = im[y:y+64, left:right]; r = ref[y:y+64, left:right]
        if (r < 0).any(): continue
        res["bands"] += 1; bg = box(g); share = lambda q: float((abs(bg-box(q)) > 30).mean())
        s0 = share(r)
        if s0 <= .02: res["right"] += 1; continue
        if len(res["shifted"])+len(res["different"]) >= 15: res["different"].append((y, None, round(s0, 3))); continue
        near = [(share(ref[y+d:y+d+64, left:right]), d) for d in range(-160, 161) if 0 <= y+d <= len(ref)-64 and d]
        m = min(near); (res["shifted"] if m[0] <= .02 and s0 > .05 else res["different"]).append((y, m[1], round(s0, 3)))
    res["nshifted"], res["ndifferent"] = len(res["shifted"]), len(res["different"])
    res["shifted"], res["different"] = res["shifted"][:6], res["different"][:12]; return res
try:
    VX, VY, VW, VH = bp.calibrate(b, view, root); VW = min(VW, b.js("return innerWidth"))
    b.navigate(URL); time.sleep(5); title = b.js("return document.title")
    for sel in ("#onetrust-reject-all-handler", ".js-reject-cookies"): b.js(f"const e=document.querySelector('{sel}');if(e)e.click();return 1")
    if site == "so":
        b.js("for(const e of document.querySelectorAll('button'))if(/necessary cookies only/i.test(e.textContent)){e.click();break}return 1"); time.sleep(3)
    for f in (.1, .25, .4, .55, .7, .85, 1, .5): b.js(f"scrollTo({{top:document.scrollingElement.scrollHeight*{f},behavior:'instant'}});return 1"); time.sleep(.7)
    time.sleep(2); DOC = b.js("return document.scrollingElement.scrollHeight")
    if site == "so": time.sleep(6)
    else: ref = reference(start, min(CAP, DOC-start))
    print(json.dumps(dict(page=title, doc=DOC, view=[VX, VY, VW, VH], signedout=b.js("return !document.querySelector('meta[name=user-login]')?.content"))), flush=True)
    wheel = Wheel()
    for n in runs:
        run = ROOT/"runs"/f"web30-{site}-{start}-{pace}-{n}"; out = dict(run=run.name, load=os.getloadavg()[0]); app = PutGD(run)
        try:
            b.js(f"scrollTo({{top:{start},behavior:'instant'}});return 1"); rect = [VX, VY, VW-24, VH-4]; view.pointer(VX+VW-60 if site != "so" else VX+12, VY+VH//2); time.sleep(1.5); y0 = Y()
            view.screenshot(str(run/"start.png")); a0 = np.asarray(Image.open(run/"start.png").convert("RGB")).astype(int)[VY:VY+VH, VX:VX+VW-24]
            if site == "so":   # its ads move the page, so the page is read again after each capture; here only: is the window in front?
                out["docBefore"] = b.js("return document.scrollingElement.scrollHeight"); assert subprocess.run(["xdotool", "getactivewindow", "getwindowname"], capture_output=True, text=True, env=E).stdout.count("Firefox"), "another window is in front"
            else: q0 = ref[y0-start+200:y0-start+VH-60, 60:1000]; g0 = a0[200:VH-60, 60:1000]; out["covered"] = round(float((abs(box(g0)-box(q0)) > 30).mean()), 3); assert out["covered"] < .1, "the window doesn't show the page"
            tok = app("scroll.prepare", {"rect": rect, "maxHeight": CAP, "driver": "user"})["id"]; app("scroll.start", {"id": tok}); time.sleep(.6)
            hold(run)   # before the page moves: the source goes down to 30 frames a second and stays there
            rng = random.Random(1558+int(n)); t0 = time.monotonic(); lost = None; last = far = y0; up = False; state = {}; losses = 0; endsince = None; check = 0
            while time.monotonic()-t0 < 300:
                if time.monotonic()-check > 1:
                    check = time.monotonic(); DOC = b.js("return document.scrollingElement.scrollHeight"); state = app("scroll.inspect", {"id": tok})
                    if state["state"] in ("done", "failed", "cancelled"): break
                    if state.get("activity") == "lost":
                        if not lost: lost = time.monotonic(); losses += 1; out.setdefault("lostAt", []).append(Y())
                        if time.monotonic()-lost > 12: out["gaveup"] = True; break
                    else: lost = None
                y = Y(); far = max(far, y)
                if y+VH >= DOC-3:
                    endsince = endsince or time.monotonic()
                    if time.monotonic()-endsince > 2: break
                    time.sleep(.3); continue
                if not up and y-y0 > (5000 if site == 'diagram' else 12000): up = True; [(wheel.wheel(1), time.sleep(.05)) for _ in range(5)]; time.sleep(1); continue
                k = 5 if pace == "fast" else rng.choice([1, 2, 3, 3, 4, 5])
                for _ in range(k): wheel.wheel(-1); time.sleep(.012)
                time.sleep(.19 if pace == "fast" else rng.uniform(1.2, 2.2) if rng.random() < .06 else rng.uniform(.15, .45))
            out["seconds"] = round(time.monotonic()-t0); far = max(far, Y())
            view.screenshot(str(run/"end.png"))
            if state.get("state") not in ("done", "failed", "cancelled"): app("scroll.stop", {"id": tok})
            t = time.monotonic()+90
            while (s := app("scroll.inspect", {"id": tok}))["state"] not in ("done", "failed", "cancelled"): assert time.monotonic() < t; time.sleep(.3)
            (run/"inspect.json").write_text(json.dumps(s))
            out["end"] = {k: s.get(k) for k in ("state", "endReason", "endedLost", "truncated", "framesPlaced", "framesSkipped", "recovered", "framesPerSecond", "frames")}; out["losses"] = losses; out["rate"] = s.get("stats", {}).get("sourceRate") or s["result"]["stats"].get("sourceRate")
            f = app.saved(); (run/"artifact.png").hardlink_to(f); im = np.asarray(Image.open(f).convert("RGB")).astype(int)
            out["size"] = im.shape[1::-1]; out["wantH"] = min(CAP, far-y0+rect[3]); out["doc"] = b.js("return document.scrollingElement.scrollHeight"); out["docAfter"] = DOC = b.js("return document.scrollingElement.scrollHeight")
            if site == "so": ref = reference(start, len(im))
            out["judge"] = judge(im, ref)
        except Exception as e: out["error"] = repr(e)
        finally: app.quit(); (run/"result.json").write_text(json.dumps(out)); print(json.dumps(out), flush=True)
finally:
    if wheel: wheel.close()
    try: b.cmd("Marionette:Quit", {"flags": ["eForceQuit"]})
    except Exception: pass
    try: ff.wait(8)
    except subprocess.TimeoutExpired: ff.terminate()
    view.close()
