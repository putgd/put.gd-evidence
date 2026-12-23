"""Shared pieces of the retest: a private put.gd, its calls, the lab mouse and the screen."""
import json, os, struct, socket, subprocess, sys, time, hashlib
from pathlib import Path
ROOT = Path.home()/"work/rt101"
sys.path.insert(0, str(ROOT))
from rfb import RFB
RT = Path("/run/user/1000/rt101")
RT.mkdir(mode=0o700, exist_ok=True)
E = os.environ
def base():
    d = dict(E, DISPLAY=":0", DBUS_SESSION_BUS_ADDRESS="unix:path=/run/user/1000/bus", XDG_RUNTIME_DIR=str(RT),
             PIPEWIRE_RUNTIME_DIR="/run/user/1000", PULSE_RUNTIME_PATH="/run/user/1000/pulse", PUTGD_VERSION_COUNT="0")
    if E.get("RT_X11"):
        d.update(XDG_SESSION_TYPE="x11", XDG_CURRENT_DESKTOP="X-Cinnamon", XAUTHORITY=str(Path.home()/".Xauthority"))
    else:
        d.update(XDG_SESSION_TYPE="wayland", XDG_CURRENT_DESKTOP="KDE", KDE_SESSION_VERSION="6",
                 WAYLAND_DISPLAY="/run/user/1000/"+E.get("RT_WL", "wayland-1"))
    return d
def app_env():   # for browsers and Dolphin: the real runtime directory
    d = base(); d["XDG_RUNTIME_DIR"] = "/run/user/1000"
    if "WAYLAND_DISPLAY" in d: d["WAYLAND_DISPLAY"] = Path(d["WAYLAND_DISPLAY"]).name
    return d
class PutGD:
    def __init__(self, run, prefs=None):
        self.run, self.asset = Path(run), str(ROOT/"pkg/putgd-26.1223.10437-nightly-x86_64.AppImage")
        if E.get("RT_BIN"): self.asset = E["RT_BIN"]
        self.run.mkdir(mode=0o700, parents=True)
        for d in ("config", "state", "cache", "data", "archive"): (self.run/d).mkdir()
        self.env = dict(base(), XDG_CONFIG_HOME=str(self.run/"config"), XDG_STATE_HOME=str(self.run/"state"),
                        XDG_CACHE_HOME=str(self.run/"cache"), PUTGD_RECORD_DEBUG_LOG=str(self.run/"trace.log"))
        self.sock = RT/"putgd/session.sock"
        assert not self.sock.exists(), "a put.gd of mine still runs"
        self.start()
        b = self("diagnostics")["build"]
        assert b["commitCount"] == int(E.get("RT_COUNT", "10437")) and not b["dirty"], b
        s = self("settings.get"); a = s["document"]["actions"]
        for x in a.values():
            if isinstance(x, dict) and "destination" in x: x.update(destination="local", profileId=None)
        patch = {"actions": a, "archive": {"keepUploads": True, "root": str(self.run/"archive")}}
        if prefs: patch["preferences"] = prefs
        self("settings.patch", {"patch": patch, "expectedRevision": s["metadata"]["observedRevision"]})
        # With no settings saved yet, put.gd opens its window. Start again, as on an installation in use.
        self.quit(); t = time.monotonic()+10
        while self.sock.exists() and time.monotonic() < t: time.sleep(.1)
        self.start()
    def start(self):
        self.p = subprocess.Popen([self.asset, "--background"], env=self.env, stdout=(self.run/"resident.log").open("a"), stderr=subprocess.STDOUT)
        t = time.monotonic()+40
        while not self.sock.exists():
            assert time.monotonic() < t, "put.gd did not start"; time.sleep(.2)
        while True:
            try: self("settings.get"); break
            except Exception: assert time.monotonic() < t, "put.gd does not answer"; time.sleep(.5)
    def __call__(self, method, params=None):
        cli = [self.asset, "--cli"] if self.asset.endswith("AppImage") else [E["RT_CLI"]]
        r = subprocess.run([*cli, method, json.dumps(params or {})], env=self.env, capture_output=True, text=True, timeout=60)
        reply = json.loads(r.stdout)
        if not reply.get("ok"): raise RuntimeError(f"{method}: {reply}")
        return reply.get("result") or {}
    def saved(self, timeout=20):
        t = time.monotonic()+timeout
        while time.monotonic() < t:
            f = [x for x in (self.run/"archive").rglob("*.png")]
            if f: return max(f, key=lambda x: x.stat().st_mtime)
            time.sleep(.2)
        raise RuntimeError("no saved picture")
    def quit(self):
        try: self("ui.quit")
        except Exception: pass
        try: self.p.wait(12)
        except subprocess.TimeoutExpired: self.p.terminate(); self.p.wait(10)
class Wheel:
    PATH = "/run/user/1000/rt101-wheel.sock"
    def __init__(self):
        self.p = subprocess.Popen(["sudo", "-n", "/usr/bin/python3", "-I", str(ROOT/"wheel-agent.py"), "patrick"], stdout=subprocess.DEVNULL)
        t = time.monotonic()+10
        while not os.path.exists(self.PATH):
            assert time.monotonic() < t and self.p.poll() is None; time.sleep(.1)
    def send(self, b):
        with socket.socket(socket.AF_UNIX) as c:
            c.settimeout(3); c.connect(self.PATH); c.sendall(b); assert c.recv(8) == b"ok"
    def wheel(self, sign): self.send(b"+" if sign > 0 else b"-")
    def close(self): self.send(b"quit"); self.p.wait(8)
