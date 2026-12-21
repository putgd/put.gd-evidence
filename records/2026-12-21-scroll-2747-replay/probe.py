from report import *
from parse import *
import numpy as np
def probe(r):
 key=r["key"];tag=key.rsplit('.',2)[0];n=r['n'];k=r['k'];rate=r['rate'];width=800-r["w"];height=r['height']
 log=Path("evidence/runs",key).read_text()
 placed=set((int(i),int(y)) for i,y in re.findall(r'^frame (\d+) placed pos=(-?\d+)',log,re.M))
 if k==2:tag=tag.replace('.2.','.1.',1)
 src=np.memmap('raw/'+tag,dtype='<u4',mode='r').reshape(13,800,800)
 out=np.memmap('out/'+key,dtype='<u4',mode='r').reshape(height,800)
 truth=[math.floor(i*rate+1e-9)*n/4 for i in range(13)]
 def legal(d=0):
  matches=np.zeros((height,width),dtype=bool)
  for i,y in placed:
   for pos in set([math.floor(truth[i]+.5)+d, math.ceil(truth[i]-.5)+d]):
    if pos>=height:continue
    start=max(0,-pos);h=min(800,height-pos)
    matches[pos+start:pos+h]|=(((src[i,start:h,:width]^out[pos+start:pos+h,:width])&0xffffff)==0)
  return matches
 bad=~legal()
 ys,xs=np.where(bad)
 rows=np.unique(ys)
 blocks=[(int(s[0]),int(s[-1])) for s in np.split(rows,np.where(np.diff(rows)>1)[0]+1) if len(s)]
 print(key,'bad',len(ys),'within 1',np.count_nonzero(bad&(legal(-1)|legal(1))),'y',blocks[:10],'widest',int(bad.sum(axis=1).max()),'most frequent',Counter((out[ys,xs]&0xffffff).tolist()).most_common(3))
for r in load('evidence/metrics.csv'):
 if r['key'] in sys.argv:probe(r)
