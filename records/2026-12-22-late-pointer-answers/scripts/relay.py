"""relay.py REAL STAND_IN MODE RUN : stands where put.gd looks for Hyprland's request socket and hands every request on to the real one.
Only the answers to "where is the pointer" (cursorpos) are treated: MODE is
  none          passed on at once
  fixed:MS      every one MS late
  random:A:B    every one A to B ms late
  mute          from a few seconds into the capture on, none at all
  nudge         from a few seconds into the capture on held back while the pointer is on the page; the mouse is asked for (marks.log), the answers follow
RUN/armed appears when the capture has begun. Everything is written to RUN/relay.log."""
import json, os, random, socket, sys, threading, time
from pathlib import Path

real, stand_in, mode, run = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3].split(":"), Path(sys.argv[4])
random.seed(run.name); start_after = random.uniform(4, 7); nudge_after = random.uniform(.6, 1.0)
log = (run/"relay.log").open("w", buffering=1); marks = (run.parent/"marks.log").open("a", buffering=1); lock = threading.Lock()
LEFT, TOP, RIGHT, BOTTOM = 0, 280, 1280, 1080
held_since = None; released = threading.Event()

def ask(request):
    with socket.socket(socket.AF_UNIX) as s:
        s.settimeout(5); s.connect(str(real)); s.sendall(request); s.shutdown(socket.SHUT_WR); out = b""
        while part := s.recv(65536): out += part
        return out

def where():
    p = json.loads(ask(b"j/cursorpos")); return p["x"], p["y"]

def begun():
    try: return time.time() - (run/"armed").stat().st_mtime > start_after
    except FileNotFoundError: return False

def hand():
    """Once: ask for the mouse a little later, and let the answers go half a second after it moved."""
    time.sleep(nudge_after); x, y = where()
    print(f"{time.time():.3f} nudge wanted at {x},{y}", file=log); print(f"NUDGE {run.name} {x} {y}", file=marks)
    limit = time.time() + 3
    while time.time() < limit and where() == (x, y): time.sleep(.01)
    print(f"{time.time():.3f} pointer now {where()}", file=log); time.sleep(.5); released.set()

def serve(client):
    global held_since
    with client:
        request = b""
        while part := client.recv(65536): request += part
        if not request: return
        came = time.time(); note = ""
        if b"cursorpos" in request:
            if mode[0] == "fixed": time.sleep(int(mode[1])/1000)
            elif mode[0] == "random": time.sleep(random.uniform(int(mode[1]), int(mode[2]))/1000)
            elif mode[0] in ("mute", "nudge") and begun():
                with lock:
                    x, y = where()
                    if held_since is None and LEFT <= x < RIGHT and TOP <= y < BOTTOM:
                        held_since = came; print(f"{came:.3f} answers stop, pointer at {x},{y}", file=log)
                        if mode[0] == "nudge": threading.Thread(target=hand, daemon=True).start()
                if held_since is not None and not released.is_set():
                    if mode[0] == "mute":
                        print(f"{came:.3f} no answer", file=log); time.sleep(30); return
                    released.wait(6); note = " (held)"
        out = ask(request)
        try: client.sendall(out)
        except OSError: note += " (gone)"
        if b"cursorpos" in request: print(f"{came:.3f} cursorpos answered after {1000*(time.time()-came):.0f} ms{note}", file=log)

stand_in.mkdir(mode=0o700); (stand_in/".socket2.sock").symlink_to(real.parent/".socket2.sock")
server = socket.socket(socket.AF_UNIX); server.bind(str(stand_in/".socket.sock")); server.listen(64)
(run/"relay.ready").touch()
while True: threading.Thread(target=serve, args=(server.accept()[0],), daemon=True).start()
