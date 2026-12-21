import sys,os,zipfile,glob;sys.path.insert(0,os.path.expanduser('~'))
from t import *
marks=[b'futureextra',b'futureaction',b'nonsecret-placeholder',b'Loopback localtest',b'127.0.0.1:28703']
print('copies hold:',{m.decode():sum(m in open(f,'rb').read() for f in glob.glob(C+'/config.unreadable-*')) for m in marks})
z=zipfile.ZipFile(H+'/diag.zip');n=z.namelist();print('bundle files',len(n),'config files in it:',[x for x in n if 'config.' in x])
print('in bundle:',{m.decode():[x for x in n if m in z.read(x)] for m in marks})
logs=glob.glob(H+'/.local/state/putgd/logs/*');print('in',len(logs),'logs:',{m.decode():sum(m in open(f,'rb').read() for f in logs) for m in marks})
