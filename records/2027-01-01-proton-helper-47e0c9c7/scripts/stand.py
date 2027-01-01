#!/usr/bin/python3
"""Stand-in for the Proton helper: the same lines on stdin and stdout, no network and no account.
Times are roughly those of the December runs. It logs its start, methods and end, never a request's content."""
import json, os, sys, time, secrets, signal
LOG = '/run/user/1000/t/p6/stand.log'
def log(*a): open(LOG, 'a').write(' '.join(map(str, (round(time.monotonic(), 2), os.getpid(), *a))) + '\n')
def out(v): sys.stdout.write(json.dumps(v) + '\n'); sys.stdout.flush()
def uid(): return (secrets.token_urlsafe(17)[:22] + '~' + secrets.token_urlsafe(17)[:22])
mode = sys.argv[-1]; log('start', mode, 'proxy' if os.environ.get('HTTPS_PROXY') else 'direct')
def run(q):
    m = q['method']; log(m); d = q['destination']; s = d['settings']
    if m == 'connect':
        out({'event': 'auth', 'url': 'https://account.proton.me/desktop/login?app=drive'}); time.sleep(3); return {'accountRootUid': uid(), 'folders': []}
    if m == 'inspectAccount':
        if os.path.exists('/run/user/1000/t/p6/stand-out'): raise KeyError('authentication_required')
        return {'accountRootUid': s['accountRootUid'], 'folders': []}
    if m == 'createFolder': time.sleep(.5); return {'uid': uid(), 'name': (q.get('options') or q).get('name') or 'x', 'accountRootUid': s['accountRootUid']}
    if m == 'storeSharePassword': return {'reference': q['options']['reference']}
    if m == 'forgetCredentials': open('/run/user/1000/t/p6/stand-out', 'w'); return {'deleted': True, 'revoked': True}
    if m == 'warm': time.sleep(.8); return {}
    if m == 'checkName': return {'status': 'absent', 'objectReference': {'accountRootUid': s['accountRootUid'], 'folderUid': s['folderUid'], 'name': q['candidate']}, 'concurrencyToken': '', 'error': {}}
    if m == 'upload':
        a = q['artifact']; n = a['bytes']; rate = float(os.environ.get('STAND_RATE') or 2e6); sent = 0; out({'event': 'progress', 'phase': 'uploading'})
        if os.environ.get('HTTPS_PROXY'): rate = 62000
        while sent < n: k = min(262144, n - sent); time.sleep(k / rate); sent += k; out({'event': 'progress', 'phase': 'uploading', 'bytesTransferred': sent})
        out({'event': 'progress', 'phase': 'finalizing', 'bytesTransferred': n}); time.sleep(.4); u, r = uid(), uid()
        return {'status': 'uploaded', 'error': {}, 'receipt': {'schemaVersion': 1, 'destination': d, 'objectReference': {'accountRootUid': s['accountRootUid'], 'folderUid': s['folderUid'],
            'name': q['candidate'], 'nodeUid': u, 'revisionUid': r, 'sha256': a['sha256']}, 'concurrencyToken': r, 'publicationId': q['publicationId'], 'directUrl': ''}}
    if m == 'share':
        a = q['options']['action']; time.sleep(.6); link = '' if a == 'revoke' else q['receipt'].get('directUrl') or 'https://drive.proton.me/urls/' + secrets.token_hex(5).upper() + '#' + secrets.token_hex(6)
        return {'status': 'shared' if link else 'revoked', 'receipt': {**q['receipt'], 'directUrl': link}, 'linkAvailable': bool(link), 'progress': {'schemaVersion': 1}, 'error': {}}
    if m in ('stat', 'reconcile'): return {'status': 'own', 'receipt': q.get('receipt') or {}, 'error': {}}
    raise KeyError('unsupported_request')
for line in sys.stdin:
    try: out({'ok': True, 'result': run(json.loads(line))})
    except KeyError as e: log('error', e.args[0]); out({'ok': False, 'error': {'code': e.args[0], 'message': '', 'details': {}}})
    if mode != '--session': break
log('end')
