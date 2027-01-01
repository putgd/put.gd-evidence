"""HTTP CONNECT proxy on loopback that limits what goes up, for all connections together.

usage: slow.py PORT BYTES_PER_SECOND SUMMARY.json
TLS passes through unread. The summary holds byte counts and times per host kind, never a full name, path or address.
"""
import json, os, socket, sys, threading, time
port, rate, out = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
lock = threading.Lock(); free = time.monotonic(); stats = {}; t0 = time.monotonic()

def kind(host):
    if host == 'drive-api.proton.me': return 'api'
    if host.endswith('.proton.me') or host == 'proton.me': return 'proton other'
    if host.endswith('.proton.ch') or host.endswith('.protonmail.ch'): return 'storage'
    return 'local' if host in ('127.0.0.1', 'localhost') else 'other'

def wait(n):
    """One shared budget, so that parallel blocks can't add up to more than the limit."""
    global free
    with lock:
        now = time.monotonic(); free = max(free, now) + n / rate; pause = free - now
    time.sleep(pause)

def note(k, **add):
    with lock:
        s = stats.setdefault(k, dict(connections=0, up=0, down=0, firstUp=None, lastUp=None))
        for key, v in add.items(): s[key] += v
        if add.get('up'):
            s['lastUp'] = round(time.monotonic() - t0, 1); s['firstUp'] = s['lastUp'] if s['firstUp'] is None else s['firstUp']

def pump(a, b, k, up):
    try:
        while data := a.recv(8192):
            if up: wait(len(data))
            b.sendall(data); note(k, **{'up' if up else 'down': len(data)})
    except OSError: pass
    finally:
        try: b.shutdown(socket.SHUT_WR)
        except OSError: pass

def serve(c):
    with c:
        head = b''
        while b'\r\n\r\n' not in head:
            part = c.recv(4096)
            if not part or len(head) > 16384: return
            head += part
        line = head.split(b'\r\n', 1)[0].decode('latin-1').split()
        if line[0] != 'CONNECT': c.sendall(b'HTTP/1.1 405 Only CONNECT\r\n\r\n'); return
        host, _, p = line[1].rpartition(':'); k = kind(host)
        if not rate: note(k, connections=1); c.sendall(b'HTTP/1.1 502 Refused for the rehearsal\r\n\r\n'); return
        try: u = socket.create_connection((host.strip('[]'), int(p)), 20)
        except OSError: note(k); c.sendall(b'HTTP/1.1 502 No connection\r\n\r\n'); return
        u.settimeout(None)
        with u:
            # A small send buffer, so that the sender feels the limit instead of filling the kernel's memory.
            note(k, connections=1); c.sendall(b'HTTP/1.1 200 OK\r\n\r\n')
            down = threading.Thread(target=pump, args=(u, c, k, False), daemon=True); down.start()
            pump(c, u, k, True); down.join()

def save():
    while True:
        time.sleep(1)
        with lock: text = json.dumps(dict(rate=rate, hosts=stats, seconds=round(time.monotonic() - t0, 1)))
        open(out + '.new', 'w').write(text); os.replace(out + '.new', out)

s = socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1); s.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 65536)
s.bind(('127.0.0.1', port)); s.listen(64); threading.Thread(target=save, daemon=True).start(); print('ready', flush=True)
while True:
    c, _ = s.accept(); threading.Thread(target=serve, args=(c,), daemon=True).start()
