#!/usr/bin/python3
"""Small P6 driver, in the container. One step per call; results go to p6/results.jsonl.
No account name, address, folder ID, link or session detail is ever printed or stored in the results."""
import glob, hashlib, json, os, secrets, signal, socket, struct, subprocess, sys, time, urllib.request, uuid, zlib
T = '/run/user/1000/t'; D = T + '/p6'; os.makedirs(D, 0o700, exist_ok=True); os.umask(0o077)
ST = D + '/state.json'; RES = D + '/results.jsonl'
SOCK = '/run/user/1000/putgd/session.sock'
state = json.load(open(ST)) if os.path.exists(ST) else {}
def save(): open(ST, 'w').write(json.dumps(state))
class Stop(Exception): pass
def ask(method, params=None, timeout=130):
    """Straight on the session socket, the same envelope as putgd-cli."""
    r = {'schemaVersion': 1, 'requestId': uuid.uuid4().hex, 'session': SOCK, 'method': method, 'params': params or {}}
    with socket.socket(socket.AF_UNIX) as s:
        s.settimeout(timeout); s.connect(SOCK); s.sendall((json.dumps(r) + '\n').encode()); b = b''
        while not b.endswith(b'\n'):
            c = s.recv(65536)
            if not c: break
            b += c
    a = json.loads(b)
    if not a.get('ok'): raise Stop(method + ': ' + (a.get('error') or {}).get('code', 'failed'))
    return a.get('result') or {}
def up():
    try: ask('capabilities', timeout=5); return True
    except (OSError, ValueError, Stop): return False
def helpers():
    out = []
    for p in glob.glob('/proc/[0-9]*'):
        try:
            if os.stat(p).st_uid != os.getuid(): continue
            c = open(p + '/cmdline', 'rb').read().split(b'\0')
            # the packaged loader or a stand-in's interpreter may come first
            if any(os.path.basename(x) == b'putgd-proton-runtime' for x in c[:5]) and open(p + '/stat').read().split(') ', 1)[1][0] != 'Z': out.append(int(p[6:]))
        except (OSError, IndexError): pass
    return sorted(out)
def ticks(p):
    try: return open(f'/proc/{p}/stat').read().split(') ', 1)[1].split()[19]
    except OSError: return ''
def counts():
    d = ask('diagnostics')['storage']['proton-drive']; return d['activeHelpers'], d['keptHelpers']
def rule(within=15, none=False):
    """After an upload: no active helper, and every process left is the one kept helper. NONE: no process at all."""
    t = time.monotonic()
    while True:
        a, k = counts(); p = helpers()
        if (not p and not a) if none else (a == 0 and len(p) == k and k <= 1): return dict(ok=True, kept=k, processes=len(p), after=round(time.monotonic() - t, 2))
        if time.monotonic() - t > within: return dict(ok=False, active=a, kept=k, processes=len(p))
        time.sleep(.1)
def rec(name, ok, **more):
    r = dict(step=name, passed=bool(ok), at=time.strftime('%H:%M:%SZ', time.gmtime()), **more)
    open(RES, 'a').write(json.dumps(r) + '\n'); print('PASS' if ok else 'FAIL', json.dumps(r)); return ok
def settings(): d = ask('settings.get'); return d['document'], d['metadata']['observedRevision']
def patch(p): ask('settings.patch', {'patch': p, 'expectedRevision': settings()[1]})
def profile(**change):
    ps = settings()[0]['profiles']
    for p in ps:
        if p['id'] == state['profile']: p['settings'].update(change)
    patch({'profiles': ps})
def setup(kind, input=None, event=None, wait=120):
    _, rev = settings(); q = {'profileId': state['profile'], 'expectedRevision': rev}
    if input is not None: q['input'] = input
    j = ask('setup.' + kind, q); end = time.monotonic() + wait; seen = False
    while True:
        r = ask('setup.inspect', {'id': j['setupId']})
        if event and not seen and (r.get('event') or {}).get('event') == 'auth': seen = True; event(r['event']['url'])
        if r.get('state') != 'running': return r
        if time.monotonic() > end: raise Stop(kind + ': no answer in time')
        time.sleep(.2)
def code(r): return (r.get('error') or {}).get('code', '')
def route(mode, actions=('desktop', 'monitor', 'region')):
    r = {'destination': 'upload', 'profileId': state['profile'], 'publicationMode': mode}
    patch({'actions': {a: r for a in actions}, 'captureDefaults': r, 'preferences': {'notifications': False}})
def follow(op, t, budget=420, cancel=None):
    seen, hs, rec_, done, gap, last, at = {}, set(), {}, False, 0, -1, time.monotonic()
    while time.monotonic() - t < budget:
        hs |= {(p, ticks(p)) for p in helpers()}
        rec_ = ask('operation.inspect', {'id': op}); now = round(time.monotonic() - t, 2)
        for i in rec_.get('items', []):
            seen.setdefault(i.get('phase', ''), now)
            b = (i.get('progress') or {}).get('bytesTransferred')
            if b is not None and b != last: last = b; seen.setdefault('bytes ' + str(b), now)
        if rec_.get('state') in ('completed', 'partial', 'failed', 'cancelled'): break
        if cancel is not None and not done and now >= cancel: ask('operation.cancel', {'id': op}); done = True
        time.sleep(.1)
    it = rec_.get('items', [])
    state.setdefault('ids', []).extend(i['artifact']['id'] for i in it if i['artifact'].get('id')); save()
    return dict(state=rec_.get('state'), seconds=round(time.monotonic() - t, 2), phases=seen, helpersUsed=len(hs), _hs=hs, _ids=[i['artifact'].get('id') for i in it],
        items=[dict(bytes=i['artifact'].get('bytes'), upload=i.get('uploadStatus'), share=i.get('shareStatus'), link=bool((i.get('receipt') or {}).get('directUrl')), error=code(i)) for i in it])
def good(o, n=1, link=True):
    return o['state'] == 'completed' and len(o['items']) == n and all(i['upload'] == 'uploaded' and i['link'] == link for i in o['items'])
def pub(o): return {k: v for k, v in o.items() if k[0] != '_'}
def payload(name, size):
    p = f'{D}/{name}'; open(p, 'wb').write(os.urandom(size)); return p
def upload(name, paths, mode='share', used=None):
    route(mode); t = time.monotonic(); o = follow(ask('upload.files', {'paths': paths, 'profileId': state['profile']})['operationId'], t)
    o['helper'] = rule(); return o, good(o, len(paths), mode == 'share') and o['helper']['ok']
def capture(action, delay=0, cancel=None, drag=None):
    before = {(p, ticks(p)) for p in helpers()}; t = time.monotonic(); op = ask('action.invoke', {'action': action, **({'delaySeconds': delay} if delay else {})})['operationId']
    if drag: time.sleep(drag); sys.path.insert(0, T); from rfb import RFB; r = RFB(5900); r.drag(300, 300, 900, 700); r.close()
    early = None
    while delay and time.monotonic() - t < min(delay, 2.5) and early is None:
        early = round(time.monotonic() - t, 2) if helpers() else None; time.sleep(.05)
    o = follow(op, t, cancel=cancel); o['helperSeenInCountdownAt'] = early; o['helper'] = rule(); o['newHelpers'] = len(o['_hs'] - before)
    return o
def links(hid):
    def w(v):
        if isinstance(v, dict):
            for k, x in v.items():
                if k in ('directUrl', 'shareUrl', 'url', 'link') and isinstance(x, str) and x.startswith('https://'): yield x
                else: yield from w(x)
        elif isinstance(v, list):
            for x in v: yield from w(x)
    return sorted(set(w(ask('history.detail', {'id': hid}))))
def names(hid):
    # every file name put.gd recorded for this upload: naming can change the original one
    def w(v):
        if isinstance(v, dict): v = list(v.values())
        if isinstance(v, list):
            for x in v: yield from w(x)
        elif isinstance(v, str) and '://' not in v and len(v) < 300 and v.lower().endswith(('.png', '.bin')): yield v.rsplit('/', 1)[-1].lower()
    return sorted(set(w(ask('history.detail', {'id': hid}))))
GONE = ('not found', 'unavailable', 'has expired', 'has been revoked', 'has been deleted', 'has been disabled', 'no longer available', 'no longer exists', 'cannot be accessed', 'could not be found', 'does not exist', "doesn't exist")
def page(hid, want, name=''):
    """Opens the link as a stranger would: a new browser profile with no account. Only yes/no answers leave.
    The page's HTTP status is no proof: Proton answers 200 for a link that never existed."""
    if os.environ.get('NOPAGE'): return rec('link page, ' + want, True, skipped='rehearsal')
    u = state['link'] if want == 'gone' else (links(hid) or [''])[0]; state['link'] = u; save()
    if not u.startswith('https://drive.proton.me/urls/'): return rec('link page, ' + want, False, error='no link')
    n = names(hid) if want == 'file' else []
    if want == 'file' and not n: return rec('link page, file', False, error='no recorded name')
    return look(u, want, n)
def inside(p, top):
    while p > 1:
        if p == top: return True
        try: p = int(open(f'/proc/{p}/stat').read().split(') ', 1)[1].split()[1])
        except OSError: return False
    return False
def firefox(*a):
    # Through the user manager: it has the desktop's environment, and never the slow proxy's.
    unit = 'fx-' + secrets.token_hex(3); subprocess.run(['systemd-run', '--user', '-q', '--collect', '--unit=' + unit, 'firefox', *a], check=True); return unit
def look(u, want, name='', limit=90):
    import gi; gi.require_version('Atspi', '2.0'); from gi.repository import Atspi
    prof = D + '/fx-' + secrets.token_hex(3); os.makedirs(prof)
    open(prof + '/user.js', 'w').write('user_pref("accessibility.force_disabled",-1);user_pref("browser.aboutwelcome.enabled",false);user_pref("datareporting.policy.dataSubmissionEnabled",false);user_pref("browser.shell.checkDefaultBrowser",false);')
    unit = firefox('--no-remote', '--profile', prof, u); top = 0
    for _ in range(40):
        top = int(subprocess.run(['systemctl', '--user', 'show', '-P', 'MainPID', unit], capture_output=True, text=True).stdout or 0)
        if top: break
        time.sleep(.1)
    def walk(n, d=0):
        yield n
        if d < 60:
            for i in range(min(n.get_child_count(), 300)):
                c = n.get_child_at_index(i)
                if c: yield from walk(c, d + 1)
    def words(n, r):
        # a plain paragraph has no name, only text
        try: i = n.get_text_iface() if r != 'password text' else None; return Atspi.Text.get_text(i, 0, Atspi.Text.get_character_count(i)) if i else ''
        except Exception: return ''
    def read():
        see = dict(page=False, file=False, download=False, password=False, gone=False); desk = Atspi.get_desktop(0)
        for i in range(desk.get_child_count()):
            a = desk.get_child_at_index(i)
            if not a or not inside(a.get_process_id(), top): continue
            for doc in walk(a):
                if doc.get_role_name() != 'document web': continue
                see['page'] = True
                for n in walk(doc):
                    r = n.get_role_name(); x = ((n.get_name() or '') + ' ' + words(n, r)).strip().lower()
                    see['password'] |= r == 'password text'
                    see['download'] |= r in ('button', 'push button', 'link') and x.startswith('download')
                    see['file'] |= any(w.lower() in x for w in ([name] if isinstance(name, str) else name) if w); see['gone'] |= any(w in x for w in GONE)
                return see
        return see
    ok = lambda s: {'file': s['file'] and s['download'], 'password': s['password'] and not s['file'], 'gone': s['gone'] and not s['file'] and not s['password']}[want]
    s, t, err = {}, time.monotonic(), ''
    try:
        while time.monotonic() - t < limit:
            time.sleep(1)
            try: s = read()
            except Exception as e: err = type(e).__name__; continue
            if ok(s): break
    finally:
        subprocess.run(['systemctl', '--user', 'stop', unit], capture_output=True)
    return rec('link page, ' + want, bool(s) and ok(s), seconds=round(time.monotonic() - t, 1), **s, **({'readError': err} if err and not (s and ok(s)) else {}))
def s_names():
    route('share'); patch({'actions': {'desktop': {'destination': 'local', 'profileId': None, 'publicationMode': 'default'}}})
    t = time.monotonic(); o = follow(ask('action.invoke', {'action': 'desktop'})['operationId'], t); print(o['state'], o['items'])
    print(o['_ids'], ask('history.list').get('total')); print([names(i) for i in o['_ids']])
def s_look(u, want, name='', limit='20'): look(u, want, name, float(limit))
def act(method, hid, want):
    t = time.monotonic(); a = ask('history.' + method, {'id': hid}); s = {}
    while time.monotonic() - t < 150:
        s = ask('share.inspect', {'id': a['shareOperationId']})
        if s.get('status', s.get('state')) not in ('pending', 'running'): break
        time.sleep(.2)
    sec = round(time.monotonic() - t, 2); h = rule(none=True)
    return rec(method, s.get('status') == want and h['ok'], status=s.get('status'), error=code(s), seconds=sec, helper=h)
def png():
    w, h = 256, 160; rows = b''.join(b'\0' + bytes(v for x in range(w) for v in (x * 255 // w, y * 255 // h, 160)) for y in range(h))
    k = lambda n, d: struct.pack('>I', len(d)) + n + d + struct.pack('>I', zlib.crc32(n + d))
    return b'\x89PNG\r\n\x1a\n' + k(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)) + k(b'IDAT', zlib.compress(rows)) + k(b'IEND', b'')

def s_start(port=''):
    """Restarts put.gd under the user manager. With PORT it and its helpers go through the slow proxy."""
    if up(): ask('ui.quit')
    for _ in range(150):
        if not up() and subprocess.run(['pgrep', '-x', 'putgd'], capture_output=True).returncode: break
        time.sleep(.2)
    else: raise Stop('the old put.gd did not end')
    subprocess.run(['systemctl', '--user', 'reset-failed', 'p6-putgd'], capture_output=True)
    env = [f'--setenv={k}=http://127.0.0.1:{port}' for k in ('HTTPS_PROXY', 'HTTP_PROXY')] if port else []
    subprocess.run(['systemd-run', '--user', '-q', '--unit=p6-putgd', '--collect', *env, '/usr/bin/putgd', '--background'], check=True)
    for _ in range(300):
        if up(): break
        time.sleep(.2)
    time.sleep(6); pid = int(subprocess.run(['pgrep', '-x', 'putgd'], capture_output=True, text=True).stdout.split()[0])
    e = open(f'/proc/{pid}/environ', 'rb').read()
    rec('put.gd started', up() and (b'HTTPS_PROXY=' in e) == bool(port), throughSlowProxy=b'HTTPS_PROXY=' in e)
def s_profile(rid=''):
    state.update(profile='p6-' + secrets.token_hex(4)); save(); ref = 'putgd/proton/' + uuid.uuid4().hex; f = rid or ''
    patch({'profiles': settings()[0]['profiles'] + [{'id': state['profile'], 'label': 'P6 check', 'provider': 'proton-drive', 'credentials': {'mode': 'keychain', 'reference': ref},
        'settings': {'accountRootUid': '', 'folderUid': '', 'shareByDefault': True, 'linkExpirationDays': 0, 'sharePasswordReference': None, 'requestTimeoutMs': 120000}}]})
    rec('destination added', True)
def s_connect(browser='1'):
    """Runs beside the sign-in in the browser; never prints what comes back."""
    import dbus; o = dbus.SessionBus().get_object('org.freedesktop.secrets', '/org/freedesktop/secrets/collection/login', introspect=False)
    if o.Get('org.freedesktop.Secret.Collection', 'Locked', dbus_interface='org.freedesktop.DBus.Properties'): return rec('connect', False, stopped='the keychain is locked')
    def event(u):
        print('sign-in page offered, host right:', u.startswith('https://account.proton.me/'), flush=True)
        if browser == '1': firefox('--new-window', u)
    t = time.monotonic(); r = setup('connectAccount', event=event, wait=900); res = r.get('result') or {}
    if r['state'] == 'completed': profile(accountRootUid=res['accountRootUid'])
    rec('connect', r['state'] == 'completed', error=code(r), folders=len(res.get('folders', [])), seconds=round(time.monotonic() - t, 1))
def s_folder():
    n = 'putgd-lab-p6-' + time.strftime('%Y%m%d-%H%M%S', time.gmtime()); r = setup('createFolder', {'name': n}); x = r.get('result') or {}
    if r['state'] == 'completed': profile(folderUid=x['uid'], folderName=x.get('name', n))
    h = rule(none=True); rec('folder made', r['state'] == 'completed' and h['ok'], error=code(r), folder=n, helper=h)
def s_slow8():
    o, ok = upload('file-8m', [payload('p6-8m.bin', 8 * 1024 * 1024)], 'private'); state['slow'] = o['_ids'][0]; save()
    rec('file-8m, slowed, no link', ok and o['seconds'] > 120, **pub(o))
def s_share8():
    h = state['slow']; act('share', h, 'shared'); page(h, 'file', 'p6-8m.bin'); act('inspectLink', h, 'shared'); act('revokeLink', h, 'revoked'); page(h, 'gone')
def s_password():
    want = 'putgd/proton/link/' + uuid.uuid4().hex; t = time.monotonic()
    r = setup('storeSharePassword', {'password': 'p6-' + secrets.token_urlsafe(18), 'reference': want}); ref = (r.get('result') or {}).get('reference')
    if not ref: rec('link password', False, error=code(r)); return
    sec = round(time.monotonic() - t, 2); profile(sharePasswordReference=ref)
    try: o, ok = upload('link password', [payload('p6-64k.bin', 65536)])
    finally: profile(sharePasswordReference=None)
    rec('link-password', ok, savedSeconds=sec, **pub(o)); h = o['_ids'][0]; page(h, 'password'); act('revokeLink', h, 'revoked'); page(h, 'gone')
def covered():
    """Nothing but the made-up desktop may be on screen when it is uploaded."""
    import gi; gi.require_version('Atspi', '2.0'); from gi.repository import Atspi
    desk = Atspi.get_desktop(0); act = []
    for i in range(desk.get_child_count()):
        a = desk.get_child_at_index(i)
        for j in range(a.get_child_count() if a else 0):
            w = a.get_child_at_index(j)
            if w and w.get_state_set().contains(Atspi.StateType.ACTIVE): act.append((w.get_name(), w.get_extents(Atspi.CoordType.WINDOW).width, w.get_extents(Atspi.CoordType.WINDOW).height))
    return act == [('Made-up desktop', 1920, 1080)] or act
def s_covered(): print(covered())
def s_delay3():
    c = covered()
    if c is not True: return rec('desktop-delay3', False, stopped='the made-up desktop does not cover the screen')
    route('share'); o = capture('desktop', 3); ok = good(o) and o['helper']['ok'] and o['helperSeenInCountdownAt'] is not None
    rec('desktop-delay3', ok, **pub(o)); h = o['_ids'][0]; page(h, 'file', 'screen-capture'); act('revokeLink', h, 'revoked'); page(h, 'gone')
def s_signout():
    for _ in range(100):  # let a kept helper end first, so that nothing uses the account
        if not helpers(): break
        time.sleep(1)
    r = setup('forgetCredentials'); x = r.get('result') or {}; h = rule(none=True)
    rec('sign-out', r['state'] == 'completed' and x.get('deleted') is True and x.get('revoked') is True and h['ok'], deleted=x.get('deleted'), revoked=x.get('revoked'), error=code(r), helper=h)
    q = setup('inspectAccount'); rec('no login afterwards', code(q) == 'authentication_required', code=code(q))
def s_thirteen():
    """The 13 cases that need no account, with a stand-in helper."""
    def one(name, o, ok): return rec(name, ok, **pub(o))
    o, ok = upload('batch-3', [payload(f'b{i}.bin', 98304) for i in range(3)]); one('batch-3', o, ok)
    route('share'); a, b = payload('bb1.bin', 524288), payload('bb2.bin', 65536); t = time.monotonic()
    x = ask('upload.files', {'paths': [a], 'profileId': state['profile']})['operationId']; y = ask('upload.files', {'paths': [b], 'profileId': state['profile']})['operationId']
    p, q = follow(x, t), follow(y, t); h = rule(); rec('back-to-back', good(p) and good(q) and h['ok'] and len(p['_hs'] | q['_hs']) <= 2, first=p['seconds'], second=q['seconds'], helpersUsed=len(p['_hs'] | q['_hs']), helper=h)
    for n, a, d, g in (('desktop-now', 'desktop', 0, None), ('desktop-delay3-again', 'desktop', 3, None), ('monitor-delay3', 'monitor', 3, None), ('region-complete', 'region', 3, 4.2)):
        o = capture(a, d, drag=g); one(n, o, good(o) and o['helper']['ok'])
    for n, a, d, c in (('region-cancel', 'region', 0, 1.5), ('cancel-countdown', 'desktop', 5, 1.5)):
        o = capture(a, d, cancel=c); one(n, o, o['state'] == 'cancelled' and o['helper']['ok'])
    o, ok = upload('after-cancel', [payload('ac.bin', 65536)]); one('after-cancel', o, ok)
    ask('ui.show', {'view': 'history'}); time.sleep(3); o = capture('desktop'); one('history-picture', o, good(o) and o['helper']['ok'])
    for i in (1, 2, 3): o = capture('desktop'); one(f'sequential-desktop-{i}', o, good(o) and o['helper']['ok'])
def s_editor():
    route('private', ('edit',)); p = D + '/editor.png'; open(p, 'wb').write(png()); t = time.monotonic(); op = ask('editor.open', {'source': 'file', 'path': p})['operationId']
    for _ in range(300):
        try:
            if ask('editor.inspect', {'id': op}).get('phase') == 'editing': break
        except Stop: pass
        time.sleep(.1)
    ask('editor.submit', {'id': op}); o = follow(op, t); rec('editor-private', good(o, link=False), **pub(o))
try: globals()['s_' + sys.argv[1]](*sys.argv[2:])
except Stop as e: rec(sys.argv[1], False, stopped=str(e)); sys.exit(1)
