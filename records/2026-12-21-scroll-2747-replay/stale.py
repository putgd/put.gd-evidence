from report import *
import numpy as np,re,math
from pathlib import Path
def check(r):
 key=r["key"];tag=key.rsplit('.',2)[0];n=r['n'];k=r['k'];rate=r['rate'];width=800-r["w"];height=r['height']
 log=Path("evidence/runs",key).read_text()
 emitted=set(int(i) for i in re.findall(r'^frame (\d+) ',log,re.M))
 if k==2:orig=tag.replace('.2.','.1.',1)
 else:orig=tag
 src=np.memmap('raw/'+orig,dtype='<u4',mode='r').reshape(13,800,800)
 raw=np.memmap('raw/'+tag,dtype='<u4',mode='r').reshape(13,800,800)
 out=np.memmap('out/'+key,dtype='<u4',mode='r').reshape(height,800)
 truth=[math.floor(i*rate+1e-9)*n/4 for i in range(13)]
 matches=np.zeros((height,width),dtype=bool)
 stale=np.zeros_like(matches)
 for i in emitted:
  for pos in set([math.floor(truth[i]+.5), math.ceil(truth[i]-.5)]):
   h=min(800,height-pos)
   matches[pos:pos+h]|=(((src[i,:h,:width]^out[pos:pos+h,:width])&0xffffff)==0)
   if i%4==1 and k==2:
    stale[pos:pos+h]|=(((raw[i,:h,:width]^out[pos:pos+h,:width])&0xffffff)==0)
 bad=~matches
 bad[:,width-8:]=False
 byrow=bad.sum(axis=1)
 print(key,'bad',int(bad.sum()),'stale',int((stale&bad).sum()),'rows',int((byrow>0).sum()),'max',int(byrow.max()),'over40',int((byrow>40).sum()),'over80',int((byrow>80).sum()))
for r in load("evidence/metrics.csv"):
 if r["interior"]>0:check(r)
