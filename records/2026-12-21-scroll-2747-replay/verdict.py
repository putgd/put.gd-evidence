from report import *
data=list(load("evidence/metrics.csv"))
spots={}
for l in open('evidence/stale_all.txt'):
 a=l.split()
 spots[a[0]]=dict(zip(a[1::2],map(int,a[2::2])))
def mark(r):
 if r['sub']=='final' or r['kind']=='stop':return 'stop'
 if r['kind']=='wrong':return 'stall' if r['placed']==1 else 'geometry'
 if not r['pixels']:return 'right'
 if r['key'] not in spots:
  assert r['cols']==8 and not r['interior']
  return 'edge'
 s=spots[r['key']]
 if s['rows']>1 and s['max']>40:return 'stale' if s['stale'] else 'erased'
 return 'small'
for r in data:
 tag=r['tag']=mark(r)
 r['final']='cosmetic' if tag in ('small','edge') else tag if tag in ('right','stop') else 'wrong'
 r['strict']='stop' if r['final']=='wrong' and (r['warn'] or r['by']!='-') else r['final']
def show(rows,key='strict'):
 c=Counter(r[key] for r in rows)
 return '/'.join(map(str,[c['right'],c['wrong'],c['stop'],c['cosmetic']]))
def summary(name,rows):
 print(name)
 for v in ['stable','base','ship']:
  z=[r for r in rows if r['v']==v]
  s=[r for r in z if r['strict']=='wrong']
  print(v,len(z),show(z),show(z,'final'),dict(Counter(r['tag'] for r in z)), 'clean',dict(Counter(r['tag'] for r in s)),'lost',sum(r['warn'] for r in z if r['final']=='wrong'),'onlypause',sum(not r['warn'] and r['by']!='-' for r in z if r['final']=='wrong'))
for n in [0,5,6,7]:
 z=[r for r in data if not n or r['n']==n]
 summary(n,z)
 if n==5:
  for label,test in [('manual',lambda r:not r['mode']),('auto',lambda r:r['mode']),('fractional',lambda r:r['frac']),('whole',lambda r:not r['frac']),('apps',lambda r:r['rate'] not in (54,120) and r['k']!=0),('text',lambda r:r['k']==1),('no sidebar',lambda r:not r['w']),('80px',lambda r:r['w']==80),('wide',lambda r:r['w']==240)]:
   summary(label,[r for r in z if test(r)])
for v in ['stable','base','ship']:
 a=[r for r in data if r['v']==v]
 print(v,'warned bad places',sum(r['badplace'] for r in a if r['final']=='stop'),'masked',[(r['key'],r['dh'])for r in a if r['final']=='wrong' and r['warn'] and r['n']==5])
 print('silent errors by scale and case')
 for n in [5,6,7]:
  z=[r for r in a if r['strict']=='wrong' and r['n']==n]
  print(n,Counter((r['tag'],r['dh']) for r in z),'wrong end claims',sum(1 for r in z if r['end']=='PageEnd' and not r['skip']))
 for tag in ['stale','erased']:
  z=[spots[r['key']] for r in a if r['tag']==tag]
  if z:print(tag,[(k,min(s[k] for s in z),max(s[k] for s in z)) for k in ['bad','stale','rows','max']])
with open('evidence/verdict.csv','w') as f:
 w=csv.DictWriter(f,fieldnames=data[0]);w.writeheader();w.writerows(data)
