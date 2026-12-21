import subprocess as sp,itertools,hashlib,sys,csv
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
directory=Path("whole")
directory.mkdir()
def compare(kwa):
 k,w,rate=kwa
 tag=f"4.{k}.{w}.{rate}"
 src=directory/tag
 with src.open("wb") as f: sp.run(["./gen","4",str(k),str(w),"12",str(rate)],stdout=f,check=True)
 out=[]
 for mode in (0,1,2):
  results=[]
  for v in ("h263d3d6fa","ship","base"):
   key=directory/f"{tag}.{mode}.{v}"
   dest=Path(str(key)+'.bin')
   log=sp.check_output([f"./{v}/sim","4","12",str(mode),str(src),str(dest)])
   key.write_bytes(log)
   with dest.open("rb") as fd: digest=hashlib.file_digest(fd,'sha256').hexdigest()
   dest.unlink()
   results.append((log,digest))
  out.append([tag,mode,results[0]==results[1],results[0]==results[2],results[0][1]])
 src.unlink()
 return out
with ThreadPoolExecutor(4) as pool,open(directory/'checks.csv','w') as f:
 writer=csv.writer(f)
 writer.writerow(['tag','mode','matches_ship','matches_base','sha256'])
 diffs=0
 for rows in pool.map(compare,itertools.product((0,1,2,3),(0,80,240),(85.67,90,132,180,54,120))):
  for row in rows:
   writer.writerow(row)
   if not all(row[2:4]):diffs+=1;print(row,flush=True)
 print('216 comparisons against each build, differences',diffs)
 sys.exit(bool(diffs))
