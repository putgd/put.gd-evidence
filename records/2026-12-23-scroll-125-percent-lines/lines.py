# lines.py A.png B.png OFFSET... : which rows of B are exactly the rows of A, the page moved up by OFFSET pixels.
# "#" is a text row that is the same in every pixel, "." one that isn't. Plain rows aren't shown. Only Python's own modules.
import sys,zlib,struct
def png(f):
    b=open(f,"rb").read(); assert b[:8]==b"\x89PNG\r\n\x1a\n"; i=8; d=b""
    while i<len(b):
        n,t=struct.unpack(">I4s",b[i:i+8]); c=b[i+8:i+8+n]; i+=12+n
        if t==b"IHDR": w,h,bd,ct=struct.unpack(">IIBB",c[:10]); assert bd==8
        if t==b"IDAT": d+=c
    k={2:3,6:4,0:1}[ct]; r=zlib.decompress(d); s=w*k; out=[]; p=bytearray(s)
    for y in range(h):
        ft=r[y*(s+1)]; l=bytearray(r[y*(s+1)+1:(y+1)*(s+1)])
        for x in range(s):
            a=l[x-k] if x>=k else 0; u=p[x]; e=p[x-k] if x>=k else 0
            if ft==1: l[x]=(l[x]+a)&255
            elif ft==2: l[x]=(l[x]+u)&255
            elif ft==3: l[x]=(l[x]+(a+u)//2)&255
            elif ft==4:
                q=a+u-e; pa,pb,pc=abs(q-a),abs(q-u),abs(q-e); l[x]=(l[x]+(a if pa<=pb and pa<=pc else u if pb<=pc else e))&255
        out.append(bytes(l)); p=l
    return w,h,k,out
w,h,k,a=png(sys.argv[1]); _,_,_,b=png(sys.argv[2]); print(w,h)
cut=(w-30)*k; A=[r[:cut] for r in a]; B=[r[:cut] for r in b]
blank=lambda r: len(set(r[i:i+k] for i in range(0,len(r),k)))<=2
for d in [int(x) for x in sys.argv[3:]]:   # content moved up by d: B[y]==A[y+d]
    n=same=txt=0; pat=""
    for y in range(h):
        if 0<=y+d<h:
            n+=1; e=A[y+d]==B[y]; same+=e
            if not blank(B[y]): txt+=1; pat+="#" if e else "."
    print("offset",d,"overlap",n,"rows identical",same,"text rows",txt,"identical",pat.count("#")); print("  "+pat[:200])
