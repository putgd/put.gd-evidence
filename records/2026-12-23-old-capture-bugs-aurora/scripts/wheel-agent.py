import fcntl
import os
from pathlib import Path
import pwd
import signal
import socket
import stat
import struct
import sys
import time

UI_SET_EVBIT, UI_SET_KEYBIT, UI_SET_RELBIT = 0x40045564, 0x40045565, 0x40045566
UI_DEV_SETUP, UI_DEV_CREATE, UI_DEV_DESTROY = 0x405C5503, 0x5501, 0x5502
EV_SYN, EV_KEY, EV_REL = 0, 1, 2
REL_X, REL_Y, REL_WHEEL, REL_WHEEL_HI_RES = 0, 1, 8, 11
BTN_LEFT = 0x110

name = sys.argv[1] if len(sys.argv)>1 else "lab"
assert name in ("lab","patrick") and os.environ.get("SUDO_USER")==name
account = pwd.getpwnam(name)
assert account.pw_uid != 0 and os.getuid()==0
root=Path("/run/user")/str(account.pw_uid)
dest=root/"rt101-wheel.sock"
directory=root.lstat()
assert stat.S_ISDIR(directory.st_mode) and directory.st_uid==account.pw_uid and directory.st_mode&0o077==0
assert len(os.fsencode(dest.resolve()))<=107 and not os.path.lexists(dest)
device=os.open("/dev/uinput",os.O_WRONLY|os.O_NONBLOCK|os.O_CLOEXEC)
try:
    fcntl.ioctl(device,UI_SET_EVBIT,EV_SYN)
    fcntl.ioctl(device,UI_SET_EVBIT,EV_KEY)
    fcntl.ioctl(device,UI_SET_KEYBIT,BTN_LEFT)
    fcntl.ioctl(device,UI_SET_EVBIT,EV_REL)
    for axis in (REL_X,REL_Y,REL_WHEEL,REL_WHEEL_HI_RES):
        fcntl.ioctl(device,UI_SET_RELBIT,axis)
    name=b"rt101 relative acceptance mouse"
    fcntl.ioctl(device,UI_DEV_SETUP,struct.pack("<HHHH80sI",0x03,0x1209,0x706b,1,name,0))
    fcntl.ioctl(device,UI_DEV_CREATE)
    os.setgroups([])
    os.setgid(account.pw_gid)
    os.setuid(account.pw_uid)
    assert os.getuid()==account.pw_uid and os.getgid()==account.pw_gid
    os.umask(0o077)
    signal.signal(signal.SIGTERM,lambda *_:sys.exit(0))
    with socket.socket(socket.AF_UNIX) as server:
        server.bind(str(dest))
        os.chmod(dest,0o600)
        server.listen(4)
        time.sleep(.8)
        print(f"Ready at {dest}, uid={os.getuid()}",flush=True)
        try:
            while True:
                conn,_=server.accept()
                with conn:
                    conn.settimeout(1)
                    _pid,uid,_gid=struct.unpack("3i",conn.getsockopt(socket.SOL_SOCKET,socket.SO_PEERCRED,12))
                    if uid!=account.pw_uid:
                        continue
                    payload=conn.recv(16)
                    if payload==b"quit":
                        conn.sendall(b"ok")
                        break
                    if payload in (b"+",b"-"):
                        sign=1 if payload==b"+" else -1
                        delta=120*sign
                        legacy=struct.pack("llHHi",0,0,EV_REL,REL_WHEEL,sign)
                    elif payload in (b"+30",b"-30"):
                        delta=int(payload)
                        legacy=b""
                    else:
                        continue
                    event=struct.Struct("llHHi")
                    os.write(device,event.pack(0,0,EV_REL,REL_WHEEL_HI_RES,delta)
                             +legacy+event.pack(0,0,EV_SYN,0,0))
                    print(f"wheel {time.monotonic_ns()} {delta}",flush=True)
                    conn.sendall(b"ok")
        finally:
            dest.unlink(missing_ok=True)
finally:
    fcntl.ioctl(device,UI_DEV_DESTROY)
    os.close(device)
