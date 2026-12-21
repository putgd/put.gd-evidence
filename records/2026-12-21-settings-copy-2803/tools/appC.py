import sys,os,shutil,glob;os.environ['PATH']=os.path.expanduser('~/bin:')+os.environ['PATH'];sys.path.insert(0,os.path.expanduser('~'))
from t import *
A=H+'/Applications/putgd.AppImage'
which=sys.argv[1]
quit_()
for f in glob.glob(C+'/config.unreadable-*')+glob.glob(C+'/config.before-*'):os.unlink(f)
shutil.copyfile(H+'/mine.AppImage',A);os.chmod(A,0o700)
shutil.copyfile(H+'/ref/good.json',C+'/config.json');os.chmod(C+'/config.json',0o600)
start(A);state('C start')
if which=='shortener':patch({'shorteners':[{'id':'team','label':'Team','service':'shlink','baseUrl':'https://short.lab.invalid'}],'clipboardShortener':'team','actions':{'shorten':{'shortcut':'Ctrl+Alt+Shift+8'}}})
state('C ready');shutil.copyfile(C+'/config.json',H+'/ref/before-'+which+'.json')
print(req('ui.show',{'view':'updates'})['ok'],call('update.status')['install'])
