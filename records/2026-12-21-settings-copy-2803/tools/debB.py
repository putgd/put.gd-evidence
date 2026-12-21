import sys,os,shutil,copy,stat,subprocess;sys.path.insert(0,os.path.expanduser('~'))
from t import *
p=C+'/config.json'
quit_();good=open(p,'rb').read();shutil.copy2(p,H+'/ref/good.json')
def case(name,raw,cmd=True):
    quit_();open(p,'wb').write(raw);start();state('B '+name+': refused?')
    if cmd:patch({'preferences':{'notifications':False}})
    m=call('settings.get')['metadata'];c=m.get('unreadableCopy')
    print('  copy identical:',bool(c) and open(c,'rb').read()==raw,'mode',c and oct(os.stat(c).st_mode&0o777))
def with_(f):
    d=json.loads(good);f(d);return json.dumps(d,indent=2).encode()
case('broken JSON',good[:len(good)//2])
case('unknown root key',with_(lambda d:d.update(futureextra=True)))
case('unknown preference',with_(lambda d:d['preferences'].update(futureextra=True)))
case('unknown action',with_(lambda d:d['actions'].update(futureaction={'shortcut':''})))
state('B end')
# neither logs nor a diagnostics package may hold the contents
r=call('diagnostics.bundle',{'output':H+'/diag.zip','includeNames':True}) if not os.path.exists(H+'/diag.zip') else {}
print('  bundle',str(r)[:200])
