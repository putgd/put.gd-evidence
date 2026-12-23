import re,sys
V=sys.argv[2:]; R={}
for n in V: R[n]={l.split(":")[0]:[int(x) for x in re.search(r"height (-?\d+) true (-?\d+) skipped (\d+) wrongplace (\d+) wrong (\d+)",l).groups()] for l in open(f"{sys.argv[1]}-{n}.txt")}
for i,name in enumerate(("info bar closes","info bar opens","nothing","header hides","footer appears")):
    q=[k for k in R[V[0]] if f"kind {i}" in k and all(k in R[n] for n in V)]
    print(f"{name:16} {len(q):4} |"," | ".join(f"{n}: silent wrong place {sum(R[n][k][3]>0 for k in q)}, skips {sum(R[n][k][2]>0 for k in q)}, px {sum(R[n][k][4] for k in q)}" for n in V))
