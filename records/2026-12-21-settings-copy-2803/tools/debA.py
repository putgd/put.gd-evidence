import sys,os,shutil;sys.path.insert(0,os.path.expanduser('~'))
from t import *
M=H+'/pk/mine.deb';O=H+'/pk/8716.deb'
state('A0 8716 before')
deb(M);state('A1 upgraded')
for p in('localtest','mirror'):upload(p)
patch({'preferences':{'notifications':True}});state('A1 after a change')
deb(O);state('A2 back on 8716')
for p in('localtest','mirror'):upload(p)
patch({'retention':{'recentActivityLimit':78}});state('A2 after a change on 8716')
deb(M);state('A3 returned')
for p in('localtest','mirror'):upload(p)
