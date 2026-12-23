"""Runs in the guest's desktop session. One JSON request a line on stdin: {"f": name, "a": [...]}; one JSON answer a line."""
import base64, json, os, socket, struct, subprocess, sys, time, urllib.request
from pathlib import Path
HOME = Path.home()
for line in subprocess.run(["systemctl", "--user", "show-environment"], capture_output=True, text=True).stdout.splitlines():
    k, _, v = line.partition("=")
    if k in ("WAYLAND_DISPLAY", "DISPLAY", "XAUTHORITY", "XDG_CURRENT_DESKTOP", "XDG_SESSION_TYPE", "KDE_SESSION_VERSION", "KDE_FULL_SESSION", "DESKTOP_SESSION", "XDG_DATA_DIRS", "XDG_SESSION_DESKTOP", "XDG_MENU_PREFIX"):
        os.environ[k] = v
os.environ.update(XDG_RUNTIME_DIR=f"/run/user/{os.getuid()}", DBUS_SESSION_BUS_ADDRESS=f"unix:path=/run/user/{os.getuid()}/bus", PUTGD_VERSION_COUNT="0")
WORK = HOME/"s2819"; WORK.mkdir(exist_ok=True)
TRACE, ARCHIVE = WORK/"trace.log", WORK/"archive"
procs = {}

class Marionette:
    def __init__(self):
        self.s = socket.create_connection(("127.0.0.1", 2828), 60); self.b = b""; self.n = 0; self.recv()
        self.cmd("WebDriver:NewSession", {"capabilities": {"alwaysMatch": {"pageLoadStrategy": "eager", "unhandledPromptBehavior": "dismiss"}}})
    def recv(self):
        while b":" not in self.b: self.more()
        n, _, rest = self.b.partition(b":"); self.b = rest
        while len(self.b) < int(n): self.more()
        out, self.b = self.b[:int(n)], self.b[int(n):]
        return json.loads(out)
    def more(self):
        d = self.s.recv(1 << 20)
        if not d: raise RuntimeError("Firefox went away")
        self.b += d
    def cmd(self, name, params=None):
        self.n += 1; m = json.dumps([0, self.n, name, params or {}]).encode()
        self.s.sendall(str(len(m)).encode()+b":"+m)
        _, _, err, res = self.recv()
        if err: raise RuntimeError(f"{name}: {err.get('error')}: {err.get('message')}"[:300])
        return res
    def nav(self, url):
        self.cmd("WebDriver:SetTimeouts", {"pageLoad": 25000})
        try: self.cmd("WebDriver:Navigate", {"url": url})
        except RuntimeError as e:
            if "timeout" not in str(e).lower(): raise
    def js(self, code): return self.cmd("WebDriver:ExecuteScript", {"script": code, "args": [], "sandbox": "s2819", "newSandbox": False})["value"]

class Chrome:
    def __init__(self):
        end = time.time()+40
        while True:
            try: tabs = [t for t in json.load(urllib.request.urlopen("http://127.0.0.1:9222/json", timeout=5)) if t["type"] == "page"]; assert tabs; break
            except Exception:
                if time.time() > end: raise
                time.sleep(.5)
        path = tabs[0]["webSocketDebuggerUrl"].split("9222", 1)[1]
        self.s = socket.create_connection(("127.0.0.1", 9222), 60); self.n = 0
        self.s.sendall(f"GET {path} HTTP/1.1\r\nHost: 127.0.0.1:9222\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: {base64.b64encode(os.urandom(16)).decode()}\r\nSec-WebSocket-Version: 13\r\n\r\n".encode())
        self.f = self.s.makefile("rb")
        while self.f.readline().strip(): pass
    def cmd(self, name, params=None):
        self.n += 1; m = json.dumps({"id": self.n, "method": name, "params": params or {}}).encode(); k = os.urandom(4)
        head = bytes([0x81]) + (bytes([0x80 | len(m)]) if len(m) < 126 else bytes([0x80 | 126])+struct.pack(">H", len(m)) if len(m) < 65536 else bytes([0x80 | 127])+struct.pack(">Q", len(m)))
        self.s.sendall(head+k+bytes(c ^ k[i % 4] for i, c in enumerate(m)))
        while True:
            data = b""
            while True:
                a, b = self.f.read(2); n = b & 127
                n = struct.unpack(">H", self.f.read(2))[0] if n == 126 else struct.unpack(">Q", self.f.read(8))[0] if n == 127 else n
                part = self.f.read(n)
                if a & 15 in (0, 1): data += part
                if a & 128 and a & 15 in (0, 1): break
            r = json.loads(data)
            if r.get("id") == self.n:
                if "error" in r: raise RuntimeError(f"{name}: {r['error']}")
                return r["result"]
    def nav(self, url):
        self.cmd("Page.navigate", {"url": url}); time.sleep(1); end = time.time()+40
        while time.time() < end and self.js("return document.readyState") == "loading": time.sleep(.3)
    def js(self, code):
        r = self.cmd("Runtime.evaluate", {"expression": "(()=>{"+code+"})()", "returnByValue": True})
        if "exceptionDetails" in r: raise RuntimeError(str(r["exceptionDetails"])[:300])
        return r["result"].get("value")
b = {}

def cli(method, params=None, timeout=60):
    r = subprocess.run(["putgd-cli", method, json.dumps(params or {})], capture_output=True, text=True, timeout=timeout)
    try: reply = json.loads(r.stdout)
    except ValueError: raise RuntimeError(f"{method}: {r.stdout[-200:]} {r.stderr[-200:]}")
    if not reply.get("ok"): raise RuntimeError(f"{method}: {json.dumps(reply)[:400]}")
    return reply.get("result") or {}
def resident():
    env = dict(os.environ, PUTGD_RECORD_DEBUG_LOG=str(TRACE))
    for first in (True, False):
        procs["putgd"] = subprocess.Popen(["putgd", "--background"], env=env, stdout=(WORK/"resident.log").open("a"), stderr=subprocess.STDOUT)
        end = time.time()+40
        while True:
            try: cli("settings.get"); break
            except Exception:
                if time.time() > end: raise
                time.sleep(.5)
        if first:
            s = cli("settings.get"); a = s["document"]["actions"]; ARCHIVE.mkdir(exist_ok=True)
            for x in a.values():
                if isinstance(x, dict) and "destination" in x: x.update(destination="local", profileId=None)
            cli("settings.patch", {"patch": {"actions": a, "archive": {"keepUploads": True, "root": str(ARCHIVE)}}, "expectedRevision": s["metadata"]["observedRevision"]})
            try: cli("ui.quit")
            except Exception: pass
            procs["putgd"].wait(20); time.sleep(1)
    return cli("diagnostics")["build"]
def browser(kind, prefs):
    if kind == "firefox":
        prof = HOME/"snap/firefox/common/s2819"; prof.mkdir(parents=True, exist_ok=True); (prof/"user.js").write_text(prefs)
        cmd = ["snap", "run", "firefox"] if (HOME/"snap").exists() or Path("/snap/bin/firefox").exists() else ["firefox"]
        procs[kind] = subprocess.Popen([*cmd, "--marionette", "--new-instance", "--profile", str(prof), "about:blank"], env=dict(os.environ, MOZ_ENABLE_WAYLAND="1"), stdout=(WORK/"ff.log").open("w"), stderr=subprocess.STDOUT)
        end = time.time()+90
        while True:
            try: b["x"] = Marionette(); break
            except (OSError, RuntimeError):
                if time.time() > end: raise
                time.sleep(1)
        b["x"].cmd("WebDriver:MaximizeWindow")
    else:
        prof = WORK/"chrome"
        procs[kind] = subprocess.Popen([str(HOME/"chrome/opt/google/chrome/google-chrome"), "--no-sandbox", "--test-type", f"--user-data-dir={prof}", "--remote-debugging-port=9222", "--no-first-run", "--no-default-browser-check", "--password-store=basic", "--disable-component-update", "--disable-sync", "--disable-features=Translate", "--ozone-platform=wayland", "--start-maximized", "about:blank"], stdout=(WORK/"chrome.log").open("w"), stderr=subprocess.STDOUT)
        b["x"] = Chrome()
        b["version"] = b["x"].cmd("Browser.getVersion")["product"]
    time.sleep(3)
    return b["x"].js("return navigator.userAgent")
def nav(url): b["x"].nav(url); return True
def js(code): return b["x"].js(code)
def shut(kind):
    try: b["x"].cmd("Marionette:Quit", {"flags": ["eForceQuit"]}) if kind == "firefox" else b["x"].cmd("Browser.close")
    except Exception as e: pass
    return True
def newest(after=0):
    f = [x for x in ARCHIVE.rglob("*.png") if x.stat().st_mtime > after]
    return str(max(f, key=lambda x: x.stat().st_mtime)) if f else None
def now(): return time.time()
def trace(at=0):
    d = TRACE.read_bytes() if TRACE.exists() else b""
    return [len(d), d[at:].decode(errors="replace")[-400000:]]
def cards():
    r = subprocess.run(["gdbus", "call", "--session", "-d", "org.freedesktop.Notifications", "-o", "/org/freedesktop/Notifications", "-m", "org.freedesktop.Notifications.Notify", "x", "0", "", "x", "", "[]", "{}", "1"], capture_output=True, text=True).stdout
    n = int(r.split("uint32 ")[1].split(",")[0]) if "uint32" in r else 0
    for i in range(max(1, n-25), n+1):
        subprocess.run(["gdbus", "call", "--session", "-d", "org.freedesktop.Notifications", "-o", "/org/freedesktop/Notifications", "-m", "org.freedesktop.Notifications.CloseNotification", str(i)], capture_output=True)
    return n
def sh(command, timeout=600):
    r = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=timeout); return [r.returncode, (r.stdout+r.stderr)[-3000:]]

for line in sys.stdin:
    q = json.loads(line)
    try: a = {"r": globals()[q["f"]](*q.get("a", []))}
    except Exception as e: a = {"e": f"{type(e).__name__}: {e}"[:600]}
    print(json.dumps(a), flush=True)
