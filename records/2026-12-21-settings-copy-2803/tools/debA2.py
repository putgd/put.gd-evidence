import sys,os;sys.path.insert(0,os.path.expanduser('~'))
from t import *
rd=lambda:json.load(open(C+'/config.json'))
def diff(a,b,p=''):
    if isinstance(a,dict) and isinstance(b,dict):
        for k in sorted(set(a)|set(b)):
            if a.get(k,'-')!=b.get(k,'-'):diff(a.get(k,'(absent)'),b.get(k,'(absent)'),p+'/'+k)
    else:print('   ',p,a,'->',b)
a=rd();patch({'preferences':{'notifications':True}});b=rd();print('8716 file -> saved by this build:');diff(a,b)
deb(H+'/pk/8716.deb');patch({'retention':{'recentActivityLimit':64}});c=rd();print('saved by this build -> changed on 8716:');diff(b,c);state('changed on 8716')
deb(H+'/pk/mine.deb');state('returned')
for p in('localtest','mirror'):upload(p)
patch({'retention':{'recentActivityLimit':78}})
