import hashlib,subprocess as sp
from pathlib import Path
import re
directory=Path("recover")
directory.mkdir()
for n in [4,5,6,7]:
 for mode,steps in enumerate([5,9,46]):
  src=directory/f"{n}.{mode}.bin"
  with src.open("wb") as fd:sp.run(["./recovery",str(n),str(mode)],stdout=fd,check=True)
  results=[]
  for v in ("base","h263d3d6fa","ship"):
   dest=directory/f"{n}.{mode}.{v}.out"
   s=sp.check_output([f"./{v}/sim",str(n),str(steps),"0",str(src),str(dest)])
   (directory/f"{n}.{mode}.{v}.log").write_bytes(s)
   digest=hashlib.sha256(dest.read_bytes()).hexdigest()
   results.append((s,digest))
   dest.unlink()
   t=s.decode()
   assert "progress state=lost" in t
   back=[(int(i),int(y)) for i,y in re.findall(r"^frame (\d+) (?:placed|no_movement) pos=(-?\d+) .*state=following",t,re.M) if int(i)>=6]
   print(n,mode,v,"first recovery",back[:1],"ended",t.splitlines()[-1],digest)
  assert results[0]==results[1]
  if n==4:assert results[0]==results[2]
  src.unlink()

