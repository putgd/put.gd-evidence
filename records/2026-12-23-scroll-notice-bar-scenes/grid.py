import re,sys
R={n:{l.split(":")[0]:[int(x) for x in re.search(r"height (\d+) skipped (\d+) wrong (\d+)",l).groups()] for l in open(f"{sys.argv[1]}-{n}.txt")} for n in sys.argv[2:]}
V=sys.argv[2:]
for a,b in zip(V,V[1:]):
    ks=R[a]; g=[(R[a][k][2]-R[b][k][2],k) for k in ks]; h=[(k,R[a][k][0],R[b][k][0]) for k in ks if R[a][k][0]!=R[b][k][0]]
    print(a,"->",b,"| fewer wrong pixels in",sum(x>0 for x,_ in g),"scenes,",sum(x for x,_ in g if x>0),"px | more in",sum(x<0 for x,_ in g),",",-sum(x for x,_ in g if x<0),"px, most",-min(x for x,_ in g),"| heights that differ",len(h),h[:4])
