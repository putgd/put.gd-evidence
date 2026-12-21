import numpy as np
from pathlib import Path
from parse import runs
import re,csv,math,sys
def check(r):
 key=r["key"];tag=key.rsplit('.',2)[0];n=r['n'];k=r['k'];rate=r['rate'];width=800-r["w"];height=r['height']
 log=Path("evidence/runs",key).read_text()
 emitted=set(int(i) for i in re.findall(r'^frame (\d+) ',log,re.M))
 if k==2:tag=tag.replace('.2.','.1.',1)
 src=np.memmap('raw/'+tag,dtype='<u4',mode='r').reshape(13,800,800)
 out=np.memmap('out/'+key,dtype='<u4',mode='r').reshape(height,800)
 truth=[math.floor(i*rate+1e-9)*n/4 for i in range(13)]
 # Only analyze potentially complete results. Wrong origin/height is already conclusive.
 if r['badhome'] or r['sub']=='final':return [-1]*7
 matches=np.zeros((height,width),dtype=bool)
 for i in emitted:
  for pos in set([math.floor(truth[i]+.5), math.ceil(truth[i]-.5)]):
   if pos>=height:continue
   h=min(800,height-pos)
   matches[pos:pos+h]|=(((src[i,:h,:width]^out[pos:pos+h,:width])&0xffffff)==0)
 bad=~matches
 ys,xs=np.where(bad)
 mismatch=len(xs)
 edge=np.count_nonzero((xs>=32)&(xs<width-32))
 rows=int(np.any(bad,axis=1).sum());worst=int(bad.sum(axis=1).max())
 return [mismatch,edge,rows,worst,int(xs.min()) if mismatch else -1,int(xs.max()) if mismatch else -1,len(np.unique(xs))]
if __name__=='__main__':
 data=list(runs())
 with open(sys.argv[1],'w') as f:
  writer=csv.DictWriter(f,fieldnames=list(data[0])+['pixels','interior','rows','widest','xmin','xmax','cols'])
  writer.writeheader()
  for i,r in enumerate(data):
   pp=check(r);r.update(zip(['pixels','interior','rows','widest','xmin','xmax','cols'],pp))
   writer.writerow(r)
   if i%50==0:f.flush()

