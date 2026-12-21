from pathlib import Path
import re,math,collections,sys,csv
def runs():
 for p in sorted(Path("evidence/runs").iterdir()):
  text=p.read_text()
  if not text or not text.splitlines()[-1].startswith("end="):continue
  tag,mode,v=p.name.rsplit('.',2)
  n,k,w,rate=tag.split('.',3);n,k,w,mode=map(int,(n,k,w,mode))
  rate=float(rate)
  z=dict(a.split('=') for a in text.splitlines()[-1].split())
  z={key:int(value) if key!='end' else value for key,value in z.items()}
  truth=[math.floor(i*rate+1e-9)*n/4 for i in range(13)]
  frames=[(int(i),status,int(y)) for i,status,y in re.findall(r'^frame (\d+) (\w+) pos=(-?\d+)',text,re.M)]
  errs=[y-truth[i] for i,status,y in frames if status=='placed']
  peak=max(errs,key=abs)
  warn='progress state=lost' in text
  by=(re.findall('handback (\\w+)',text) or ['-'])[0]
  furthest=max(i for i,_,_ in frames)
  timer=int(mode!=0 and z['end']=='Finished' and by=='-')
  dest=12 if (not mode or z['end']=='PageEnd') else furthest
  dh=z['height']-800-truth[dest]
  badhome=z['top']!=0 or abs(dh)>.5001
  hard=z['lost'] or z['cap'] or by in ('no_movement','lost') or z['end'] not in ('Finished','PageEnd')
  badplace=abs(peak)>.5001
  suspect=bool(badhome or badplace)
  kind=('stop' if hard else 'wrong' if suspect else 'stop' if dest!=12 or timer else 'right')
  sub=('final' if hard else 'lost' if warn else 'pause' if by=='scrolled' else 'silent' if kind=='wrong' else '-')
  yield dict(key=p.name,v=v,n=n,k=k,w=w,rate=rate,mode=mode,frac=int(any(s%1 for s in truth)),kind=kind,sub=sub,peak=peak,dh=dh,furthest=furthest,badplace=int(badplace),badhome=int(badhome),warn=int(warn),by=by,timer=timer,**z)
def table(rows):
 for v in ('stable','base','ship'):
  a=[x for x in rows if x['v']==v]
  if not a:continue
  print(v,len(a),collections.Counter((x['kind'],x['sub']) for x in a), 'timer',sum(x['timer'] for x in a))
  for x in sorted((x for x in a if x['kind']=='wrong'),key=lambda x:-max(abs(x['peak']),abs(x['dh'])))[:3]:
   print(x['key'],x['peak'],x['dh'],x['sub'],x['skip'],x['end'])
if __name__=='__main__':
 rows=list(runs());table(rows)
 if len(sys.argv)>1:
  with open(sys.argv[1],"w") as f:
   w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)

