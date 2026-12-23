"""lay.py RUN: does the saved picture show each paragraph where the page had it when it came into view?"""
import json,sys; from pathlib import Path; import numpy as np
r=Path(sys.argv[1]); L=json.load(open(r/"layouts.json")); print(r.name,len(L),"layouts")
for (t0,y0,a),(t1,y1,b) in zip(L,L[1:]):
    d=[q-p for p,q in zip(a[1:],b[1:])]; ch=[(i,p,v) for i,(p,v) in enumerate(zip(a[1:],d)) if v]
    runs=[]
    for i,p,v in ch:
        if runs and runs[-1][2]==v and runs[-1][3]==i-1: runs[-1][3]=i; runs[-1][1]=p
        else: runs.append([p,p,v,i])
    print(f"t={t1} scrollY {y0}->{y1} height {a[0]}->{b[0]}:", [(f"{x[0]}..{x[1]}",x[2]) for x in runs][:8])
