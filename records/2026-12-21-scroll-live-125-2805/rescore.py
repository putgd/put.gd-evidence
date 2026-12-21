# Same reading rule as score_ruler.py; only the origin differs: the middle of the
# range of origins that decode rows 0-5, not the first one found.
import json,sys
from PIL import Image
S=1.25
def go(p,rows=120):
    im=Image.open(p).convert("L"); W,H=im.size; px=im.load()
    def read(ox,oy,r):
        y=round(oy+(40*r+20)*S)
        if not 0<=y<H: return "past"
        b=""
        for j in range(15):
            v=px[round(ox+(12+8*j)*S),y]; b+="1" if v>200 else "0" if v<40 else "?"
        return int(b[2:-2],2) if "?" not in b and b[:2]=="10" and b[-2:]=="01" else None
    good=[(ox,oy) for ox in range(-14,31) for oy in range(-40,100) if all(read(ox,oy,r)==r for r in range(6))]
    xs=sorted({g[0] for g in good}); ox=xs[len(xs)//2]; ys=sorted({g[1] for g in good if g[0]==ox}); oy=ys[len(ys)//2]
    g=[read(ox,oy,r) for r in range(rows)]
    return dict(h=H,xs=[xs[0],xs[-1]],ys=[ys[0],ys[-1]],ok=sum(v==r for r,v in enumerate(g)),wrong=[(r,v) for r,v in enumerate(g) if isinstance(v,int) and v!=r],unreadable=[r for r,v in enumerate(g) if v is None],past_end=g.count("past"))
for p in sys.argv[1:]: print(p,json.dumps(go(p)))
