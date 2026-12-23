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
root = ROOT/"runs"/f"nomouse-{site}-{start}-{pace}-{runs[0]}"; prof = root/"profile"; prof.mkdir(parents=True, mode=0o700)
pref = {"marionette.port": MARIONETTE, "browser.aboutwelcome.enabled": False, "browser.shell.checkDefaultBrowser": False, "browser.startup.homepage_override.mstone": "ignore",
        "datareporting.policy.dataSubmissionEnabled": False, "termsofuse.bypassNotification": True, "browser.tabs.warnOnClose": False, "browser.translations.enable": False, "media.eme.enabled": False}
(prof/"user.js").write_text("".join(f"user_pref({json.dumps(k)},{json.dumps(v)});\n" for k, v in pref.items()))
view = RFB(5900)
ff = subprocess.Popen(["firefox", "--new-instance", "--no-remote", "--marionette", "--remote-allow-system-access", "--profile", str(prof), "about:blank"], env=dict(E, MOZ_ENABLE_WAYLAND="0"), stdout=(root/"ff.log").open("w"), stderr=subprocess.STDOUT)
b = bp.wait_browser("firefox", ff); wheel = None
Y = lambda: b.js("return Math.round(scrollY)")
PINS = "const l=[];for(const e of document.querySelectorAll('*')){const s=getComputedStyle(e);if(!['fixed','sticky'].includes(s.position)||s.visibility!=='visible')continue;const r=e.getBoundingClientRect();if(r.width<3||r.height<3)continue;l.push([r.x,r.width,r.height]);%s}return l"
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

def ev(): 
    q="let t=Main.messageTray; let n=t._notification; JSON.stringify([t._notificationState,t._notificationQueue.length,n?n.title:null,n?n.urgency:null,n?n.actor.hover:null])"
    return subprocess.run(["gdbus","call","--session","--dest","org.Cinnamon","--object-path","/org/Cinnamon","--method","org.Cinnamon.Eval",q],capture_output=True,text=True).stdout.strip()
def say(t): print(time.strftime("%H:%M:%S",time.gmtime()), t, ev(), flush=True)
X=lambda *a: subprocess.run(["xdotool",*map(str,a)],env=dict(E,DISPLAY=":0"))
D=ROOT/"banner"; app=None
try:
    print("input devices:", subprocess.run(["xinput","list","--name-only"],env=dict(E,DISPLAY=":0"),capture_output=True,text=True).stdout.split())
    VX, VY, VW, VH = bp.calibrate(b, view, root); VW = min(VW, b.js("return innerWidth")); b.navigate(URL); time.sleep(3); say("before")
    app = PutGD(ROOT/"runs"/f"nomouse-{runs[0]}"); X("mousemove",900,700); time.sleep(12); say("after start")
    tok = app("scroll.prepare", {"rect": [VX, VY+150, VW-24, VH-154], "maxHeight": 2500, "driver": "user"})["id"]; app("scroll.start", {"id": tok}); time.sleep(.6)
    for i in range(200):
        b.js("scrollBy({top:40,behavior:'instant'});return 1"); time.sleep(.06)
        if i%10==9 and (st:=app("scroll.inspect", {"id": tok}))["state"] in ("done","failed","cancelled"): break
    print(st["state"], st.get("endReason"), st.get("truncated")); time.sleep(1.5); say("banner"); view.screenshot(str(D/"putgd-banner.png"))
    for w in (15, 15, 30): time.sleep(w); say(f"{w} s later")
    subprocess.run(["notify-send","rt101 behind","made-up text"]); time.sleep(3); say("another app's notification sent"); view.screenshot(str(D/"putgd-banner-blocks.png"))
    def glide(a,b,c,d):
        for i in range(11): X("mousemove",a+(c-a)*i//10,b+(d-b)*i//10); time.sleep(.03)
        time.sleep(.5)
    for k in range(1,7):
        glide(1300,300,1600,52); X("click",1); time.sleep(1); glide(1600,52,900,700); say(f"after click {k}")
        if "Scrolling capture stopped" not in ev(): break
    X("mousemove",900,700); time.sleep(14); say("end"); view.screenshot(str(D/"putgd-end.png"))
finally:
    if app: app.quit()
    try: b.cmd("Marionette:Quit", {"flags": ["eForceQuit"]})
    except Exception: pass
    try: ff.wait(8)
    except subprocess.TimeoutExpired: ff.terminate()
    time.sleep(5); say("after quitting")
