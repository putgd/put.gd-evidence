import re,sys
def load(p):
    d={}
    for l in open(p):
        m=re.match(r"(\d/\d) (.{34}) followed (\d+)/(\d+) \(wrong (\d+)\) lost=(\d) foundAfter=(-?\d+)/(\d+) right=(\d+) wrong=(\d+)",l)
        d[(m[1],m[2].strip())]=dict(f=int(m[3]),fw=int(m[5]),first=int(m[7]),r=int(m[9]),w=int(m[10]))
    return d
a,b=load("results-8716-9a54244a0.txt"),load("results-revert-263d3d6fa.txt"); assert a.keys()==b.keys(); print("cases",len(a))
for n,d in (("8716",a),("head",b)):
    for s in ("1/1","5/4","3/2","7/4"):
        x=[v for k,v in d.items() if k[0]==s]; print(n,s,"cases with a wrong placement",sum(1 for v in x if v["w"]+v["fw"]),"of",len(x),"wrong frames",sum(v["w"]+v["fw"] for v in x),"right after loss",sum(v["r"] for v in x))
print("head worse (more wrong):",[k for k in a if b[k]["w"]+b[k]["fw"]>a[k]["w"]+a[k]["fw"]])
print("8716 worse:",[k for k in a if b[k]["w"]+b[k]["fw"]<a[k]["w"]+a[k]["fw"]])
