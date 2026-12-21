import subprocess as sp, itertools, concurrent.futures as cf,sys
from pathlib import Path
def work(case):
 n,k,w,rate=case
 f=f'{n}.{k}.{w}.{rate}';l=12
 src=Path('raw/'+f)
 with src.open("wb") as out:sp.run(['./gen',str(n),str(k),str(w),str(l),str(rate)],stdout=out,check=True)
 for mode,rev in itertools.product((0,1,2),('stable','base','ship')):
  key=f'{f}.{mode}.{rev}'
  log=Path('evidence/runs/'+key)
  with log.open('w') as file:sp.run([f'./{rev}/sim',str(n),str(l),str(mode),str(src),'out/'+key],stdout=file,check=True)
 print(f,flush=True)
if __name__=='__main__':
 grid=[(n,k,w,r) for n in [5,6,7] for r in [72.33 if n==6 else 85.67,90,132,180,54,120] for w,k in itertools.product((0,80,240),(1,3,2,0))]
 with cf.ThreadPoolExecutor(4) as t:list(t.map(work,grid))
