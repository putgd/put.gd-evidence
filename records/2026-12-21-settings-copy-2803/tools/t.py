import json,os,subprocess,sys,time,glob,hashlib
H=os.path.expanduser('~');C=H+'/.config/putgd'
def req(m,q={}):
    r=subprocess.run(['putgd-cli',m,json.dumps(q)],capture_output=True,text=True,timeout=60)
    return json.loads(r.stdout)
def call(m,q={}):
    a=req(m,q);assert a['ok'],(m,a['error']);return a['result']
def rev():return call('settings.get')['metadata']['observedRevision']
def patch(p):
    a=req('settings.patch',{'patch':p,'expectedRevision':rev()});print('  patch',json.dumps(p)[:90],'->','ok' if a['ok'] else a['error']['code']+': '+a['error']['message']);return a
def add(pid):
    f=H+'/s.sxcu';open(f,'w').write(json.dumps(dict(Version='17.0.0',Name='Loopback '+pid,DestinationType='ImageUploader, TextUploader, FileUploader',RequestMethod='POST',RequestURL='http://127.0.0.1:28703/'+pid,Headers={'authorization':'nonsecret-placeholder-'+pid},Body='MultipartFormData',FileFormName='file',URL='{json:url}')))
    r=call('settings.importUploader',dict(path=f,expectedRevision=rev(),profileId=pid,credentialMode='keychain',allowInsecureHttp=True));os.unlink(f);print('  imported',pid,'stored',len(r['storedValues']))
def receipts():
    try:return [json.loads(l) for l in open(H+'/receipts.jsonl')]
    except FileNotFoundError:return []
def upload(pid):
    n=len(receipts());f=H+'/sample.txt';open(f,'w').write('made-up sample')
    for _ in range(40):
        r=req('upload.files',{'paths':[f],'profileId':pid})
        if r['ok'] or r['error']['code']!='initializing':break
        time.sleep(1)
    if not r['ok']:print('  upload',pid,r['error']['code']);return
    k=r['result'].get('operationId') or r['result'].get('id')
    for _ in range(100):
        s=call('operation.inspect',{'id':k})
        if s['state'] in('failed','partial','completed','cancelled','rejected'):break
        time.sleep(.2)
    print('  upload',pid,s['state'],(s.get('error') or {}).get('code',''),'receiver:',[(x['path'],'auth ok' if x['authOk'] else 'WRONG AUTH') for x in receipts()[n:]])
def state(note=''):
    r=call('settings.get');d,m=r['document'],r['metadata'];v=m['validation'];e=v['error']
    h=call('history.list',{'limit':50})['records']
    print(note or 'state',call('update.status')['build']['version'])
    print('  loaded',v['ok'],e.get('code',''),e.get('details',{}).get('path',''),'| destinations',[p['id'] for p in d['profiles']],'| hotkeys',{k:a['shortcut'] for k,a in d['actions'].items() if a['shortcut']},'| shorteners',[s['id'] for s in d.get('shorteners',[])],'| recentActivityLimit',d['retention']['recentActivityLimit'],'| history',len(h),hashlib.sha256(json.dumps([x['id'] for x in h]).encode()).hexdigest()[:8])
    for k in('unreadableCopy','olderVersionCopy'):
        if k in m:print('  '+k,m[k])
    for f in sorted(glob.glob(C+'/*')):
        if f.endswith('.lock'):continue
        b=open(f,'rb').read();n='not JSON'
        try:
            j=json.loads(b);n='destinations=%d shorten=%s shorteners=%s'%(len(j.get('profiles',[])),'shorten' in j.get('actions',{}),'shorteners' in j)
        except ValueError:pass
        print('  file',oct(os.stat(f).st_mode&0o777)[2:],os.path.basename(f),hashlib.sha256(b).hexdigest()[:12],n)
def start(cmd='putgd'):
    subprocess.Popen(['systemd-run','--user','--scope','--collect','--unit=app-putgd-%d'%time.time(),*cmd.split()],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True,env={**os.environ,**dict(l.split('=',1) for l in subprocess.run(['systemctl','--user','show-environment'],capture_output=True,text=True).stdout.splitlines() if '=' in l and not l.split('=',1)[1].startswith('$'))})
    for _ in range(80):
        try:
            if req('settings.get')['ok'] and req('history.list',{'limit':1})['ok']:break
        except Exception:pass
        time.sleep(.5)
    time.sleep(1)
def quit_():
    subprocess.run(['putgd-cli','ui.quit'],capture_output=True)
    for _ in range(40):
        if subprocess.run(['pgrep','-x','putgd'],capture_output=True).returncode:break
        time.sleep(.5)
def deb(p):
    quit_();r=subprocess.run(['sudo','-n','/usr/bin/apt-get','install','-y','--allow-downgrades',p],capture_output=True,text=True,env={**os.environ,'DEBIAN_FRONTEND':'noninteractive'})
    print('INSTALL',subprocess.run(['dpkg-query','-W','-f','${Version}','putgd'],capture_output=True,text=True).stdout,'rc',r.returncode);start()

def hist():return [(x['id'][:8],x.get('state'),x.get('action') or x.get('kind')) for x in call('history.list',{'limit':50})['records']]
