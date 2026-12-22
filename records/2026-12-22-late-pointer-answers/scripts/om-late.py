"""Host side: python3 om-late.py LABRUN OUT LAST PLAN NAME=PACKAGE@COMMIT...  (from the harness clone).
PLAN: a file with one NAME MODE a line (MODE as in relay.py), read again before every capture, as the guest's scripts are. Nothing starts after LAST."""
import os, subprocess, sys, threading, time
from pathlib import Path
sys.path.insert(0, os.getcwd())
from tools.lab import lab
os.umask(0o077)
run, out, last, plan = Path(sys.argv[1]).resolve(), Path(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
builds = {}
for item in sys.argv[5:]:
    name, rest = item.split("=", 1); asset, commit = rest.rsplit("@", 1); asset = Path(asset).resolve(strict=True)
    builds[name] = (asset, commit, lab.hash_file(asset))
here = Path(__file__).resolve().parent; out.mkdir(parents=True, exist_ok=True)
lab.verify_owned_guest(run)
print(lab.ssh(run, "umask 077; mkdir -p ~/fix2warn; : > ~/fix2warn/marks.log; python3 -c 'import PIL'; command -v chromium hyprctl; nproc\n"), flush=True)
for name, (asset, *_ ) in builds.items(): lab.put(run, asset, f"fix2warn/{name}.AppImage")

# The guest asks for the mouse and for a picture of the screen; the mouse is the guest's own tablet, as a person's would be.
follow = []
# Another way each time: the tablet reports a place, and the same place twice is no movement at all.
ways = [(3, 3), (40, 40), (4, 3), (3, 5), (60, 25), (5, 4), (30, 50)]
def marks():
    tail = subprocess.Popen(lab.ssh_args(run) + ["tail", "-n", "+1", "-F", "fix2warn/marks.log"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    follow.append(tail)
    for line in tail.stdout:
        what, *rest = line.split()
        try:
            if what == "NUDGE":
                x, y = float(rest[1]), float(rest[2]); step = ways.pop(0)
                lab.pointer(run, x+step[0], y+step[1], 1920, 1080)
                print(time.strftime("%T"), "mouse moved by", step, "for", rest[0], flush=True)
            elif what == "SHOT": lab.screenshot(run, "shot-"+rest[0])
        except Exception as error: print("mark failed", line.strip(), type(error).__name__, flush=True)
threading.Thread(target=marks, daemon=True).start()
try:
    n = 0
    while n < len(steps := [line.split() for line in Path(plan).read_text().splitlines() if line.strip()]):
        if time.time() > last: print("time is up", flush=True); sys.exit(0)
        name, mode = steps[n]; asset, commit, sha = builds[name]
        for file in ("auto-late.py", "relay.py"): lab.put(run, here/file, "fix2warn/"+file)
        n += 1; tag = f"{name}-{mode.replace(':', '-')}-{n}"; dest = out/tag; dest.mkdir()
        lab.guest_session(run, f"umask 077; cd ~/fix2warn; chmod u+x {name}.AppImage; "
                               f"python3 auto-late.py {tag} \"$PWD/{name}.AppImage\" {sha} {commit} {mode} > {tag}.log 2>&1 || true\n", timeout=300)
        lab.get(run, f"fix2warn/{tag}.log", dest/"command.log")
        for file in ("result.json", "artifact.png", "trace.log", "relay.log", "chrome0.log"):
            try: lab.get(run, f"fix2warn/{tag}/{file}", dest/file)
            except Exception as error: print("missing", tag, file, type(error).__name__)
        shot = run/f"shot-{tag}-head0.ppm"
        if shot.exists(): shot.rename(dest/"screen.ppm")
        print(time.strftime("%T"), tag, (dest/"command.log").read_text().strip().splitlines()[-1], flush=True)
finally:
    for tail in follow: tail.terminate()
