from collections import Counter,defaultdict
import csv,sys
def load(path):
 for z in csv.DictReader(open(path)):
  for key in z:
   if key in ('rate','peak','dh'):z[key]=float(z[key])
   elif key not in ('key','kind','sub','v','by','end'):z[key]=int(z[key])
  yield z
def group(r):
 if r['sub']=='final' or r['kind']=='stop':return 'stop'
 if r['badhome'] or (r['badplace'] and r['pixels']>0):return 'wrong'
 if r['pixels']>0:
  if r['interior']<=0 and r['cols']<=4:return 'cosmetic'
  return 'content'
 return 'right'
def strict(r):
 if r['result'] in ('wrong','content') and (r['warn'] or r['by']!='-'):return 'stop'
 return r['result']
def row(a,func='result'):
 cnt=Counter(x[func] for x in a)
 return '/'.join(str(cnt[k]) for k in ('right','wrong','stop','cosmetic','content'))
def report(data):
 for r in data:
  r['result']=group(r);r['strict']=strict(r)
 for lab,test in [('all',lambda r:True),('125',lambda r:r['n']==5),('150',lambda r:r['n']==6),('175',lambda r:r['n']==7)]:
  a=[r for r in data if test(r)]
  for v in ['stable','base','ship']:
   b=[r for r in a if r['v']==v]
   silent=[x for x in b if x['strict']=='wrong']
   print(lab,v,len(b),row(b),row(b,'strict'),'wrong stats',Counter((x['sub'],x['placed']==1) for x in b if x['result']=='wrong'), 'silent heights',Counter(x['dh'] for x in silent),'timer',sum(x['timer'] for x in b))
  if lab!='125':continue
  for name,fn in [('manual',lambda r:r['mode']==0),('auto',lambda r:r['mode']!=0),('frac',lambda r:r['frac']),('whole',lambda r:not r['frac']),('nobar',lambda r:not r['w']),('80',lambda r:r['w']==80),('240',lambda r:r['w']==240),('text',lambda r:r['k']==1),('redraw',lambda r:r['k']==2),('list',lambda r:r['k']==3),('ruler',lambda r:r['k']==0),('apps',lambda r:r['rate'] not in (54,120)),('ordinary',lambda r:r['rate'] not in (54,120) and r['k']!=0),('ordinaryText',lambda r:r['rate'] not in (54,120) and r['k'] in (1,2))]:
   print(name,' '.join(v+' '+row([r for r in a if fn(r) and r['v']==v]) for v in ['stable','base','ship']))
 for v in ['stable','base','ship']:
  b=[r for r in data if r['v']==v]
  for name in ['wrong','content','cosmetic','stop','right']:
   a=[r for r in b if r['result']==name]
   if not a:continue
   print(v,name,len(a),'height range',min(r['dh'] for r in a),max(r['dh'] for r in a),'peak',min(r['peak'] for r in a),max(r['peak'] for r in a),'pixels',min(r['pixels'] for r in a),max(r['pixels'] for r in a),'interior',min(r['interior'] for r in a),max(r['interior'] for r in a),'badplacements',sum(r['badplace'] for r in a))
   if name in ['content','cosmetic']:
    for r in sorted(a,key=lambda x:-x['pixels'])[:5]: print(r['key'],r['pixels'],r['interior'],r['rows'],r['widest'],r['xmin'],r['xmax'],r['cols'])
 if len(sys.argv)>2:
  with open(sys.argv[2],"w") as f:
   w=csv.DictWriter(f,fieldnames=data[0]);w.writeheader();w.writerows(data)
if __name__=='__main__':report(list(load(sys.argv[1])))
