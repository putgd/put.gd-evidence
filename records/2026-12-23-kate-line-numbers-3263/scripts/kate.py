"""#3263: whole screen with Kate, 110 numbered lines. kate.py SCALE RUNS...   (run name starting with h = by hand, a = auto-scroll)"""
import json, sys, time, subprocess
import numpy as np
from rt import *
from PIL import Image
from dolphin_cards import clear
sc = float(sys.argv[1]); runs = sys.argv[2:]
root = ROOT/"runs"/f"kate-{sys.argv[1]}-{runs[0]}"; (root/"cfg").mkdir(parents=True, mode=0o700)
words = "sandy beach river stone quiet morning paper lantern copper kettle garden window silver button wooden ladder".split()
(root/"beach.txt").write_text("".join(f"0{i:03d} The {words[i*7%16]} {words[i*5%16]} near the {words[(i*3+4)%16]} {words[i*11%16]} number {i}\n" for i in range(1, 111)))
(root/"cfg/katerc").write_text("[KTextEditor Renderer]\nText Font=Noto Sans Mono,10,-1,5,400,0,0,0,0,0,0,0,0,0,0,1\n\n[General]\nShow welcome view for new window=false\n")
def scale(v): subprocess.run(["kscreen-doctor", f"output.HDMI-A-1.scale.{v}"], env=app_env(), check=True, capture_output=True); time.sleep(2.5)
unit = f"kt3263-kate-{runs[0]}-{int(sc*100)}"
subprocess.run(["systemd-run", "--user", "--quiet", "--collect", "--on-active=1200", f"--unit={unit}", "--setenv=WAYLAND_DISPLAY="+E["RT_WL"], "--setenv=QT_QPA_PLATFORM=wayland", "kscreen-doctor", "output.HDMI-A-1.scale.1"], check=True, env=app_env())
k = wheel = None
try:
    if sc != 1: scale(sys.argv[1])
    view = RFB(5900)
    def shot(p): view.screenshot(str(p)); return np.asarray(Image.open(p).convert("RGB")).astype(int)
    k = subprocess.Popen(["kate", "-n", "-b", str(root/"beach.txt")], env=dict(app_env(), XDG_CONFIG_HOME=str(root/"cfg"), QT_QPA_PLATFORM="wayland"), stdout=(root/"kate.log").open("w"), stderr=subprocess.STDOUT)
    time.sleep(6)
    t0x, t0y = 960, 540
    for _ in range(12):
        pre = shot(root/"small.png")
        if ((np.abs(pre-[0xe0,0xe1,0xe3]).max(2) < 8).sum(1) > 250).any(): break
        print("no Kate window yet", k.poll()); time.sleep(2)
    else: raise SystemExit("Kate did not open a window")
    time.sleep(1); pre = shot(root/"small.png")
    # double click on the title bar makes the window as large as the screen
    g = (np.abs(pre-[0xe0,0xe1,0xe3]).max(2) < 8); m = np.where(g.sum(1) > 250)[0]; y = int(m[0])+round(14*sc); x = np.where(g[y-round(9*sc)])[0]; bx, by = int((x.max()-37*sc)/sc), int(y/sc); print("button", bx, by)
    wide = int(np.ptp(x))+1
    if wide < 1850: view.click(bx, by); time.sleep(1.8); q = shot(root/"big.png"); wide = int((np.abs(q[y]-[0xe0,0xe1,0xe3]).max(1) < 8).sum())
    print("window width", wide); assert wide > 1700
    view.pointer(int(1300/sc), int(600/sc)); time.sleep(.6)
    a = shot(root/"start.png")
    if runs[0] == "probe": raise SystemExit
    exec((ROOT/("kate_frames.py" if runs[0][0] == "f" else "kate_runs.py")).read_text())
finally:
    if wheel: wheel.close()
    if k: k.kill(); k.wait(8)
    if sc != 1: scale(1)
    subprocess.run(["systemctl", "--user", "stop", unit+".timer"], env=app_env())
