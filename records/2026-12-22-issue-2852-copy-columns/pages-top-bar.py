import random,os,sys
random.seed(2852); out=sys.argv[1]; os.mkdir(out)
W="river window market garden letter engine yellow careful sample display winter harbor planet silver ticket bridge camera forest listen pocket".split()
def s(n): return ' '.join(random.choice(W) for _ in range(n)).capitalize()+'.'
def para(k): return '<p>'+' '.join(s(random.randint(6,14)) for _ in range(k))+'</p>'
name=lambda i:f"{random.choice(W)}-{random.choice(W)}-{i}.{random.choice(['pdf','png','txt','odt'])}"
date=lambda:f"Dec {random.randint(1,28)}, 2026 {random.randint(8,20)}:{random.randint(10,59)}"
def table(rows,widths,cls=''): return f'<table class="{cls}"><colgroup>'+''.join(f'<col style="width:{w}%">' for w in widths)+'</colgroup>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table>'
people=["Ana Lopez","Ben Ito","Cara Diaz","Dev Rao","Eva Lind"]
files=[("Name","Modified","Size","Type")]+[(name(i),date(),f"{random.randint(1,999)} KB",random.choice(["PDF document","PNG image","Text"])) for i in range(45)]
art=lambda n:''.join(para(4) for _ in range(n))
nav=lambda w,n,lh:f'<div style="width:{w}px;line-height:{lh}">'+''.join(f'<div>{s(random.randint(1,2))[:-1]}</div>' for _ in range(n))+'</div>'
row=lambda *c:'<div style="display:flex;gap:200px">'+''.join(c)+'</div>'
box=lambda w,h,lh='normal':f'<div style="width:{w}px;line-height:{lh}">{h}</div>'
code=lambda w:f'<div style="width:{w}px;font-family:DejaVu Sans Mono;line-height:1.5">'+''.join(f'<div style="display:flex;gap:60px"><span style="width:50px">{k+1}</span><span>{s(random.randint(3,6))}</span></div>' for k in range(50))+'</div>'
bar='<div style="display:flex;gap:60px;margin-bottom:60px">'+''.join(f'<span>{s(1)[:-1]}</span>' for _ in range(20))+'</div>'
cap=lambda t:f'<p style="margin:0 0 40px 1400px">{s(3)}<br>{s(3)}</p>'+t
P={
'bar-nav-article-toc':bar+row(nav(450,36,2.1),box(2200,art(10)),nav(450,30,2.1)),
'bar-nav-article-toc-same-pitch':bar+row(nav(450,44,1.6),box(2200,art(9),1.6),nav(450,40,1.6)),
'bar-nav-article-toc-narrow-gap':bar+row(nav(450,36,2.1),box(2300,art(10)),nav(450,30,2.1)).replace('gap:200px','gap:120px'),
'caption-table-files':cap(table(files[:42],[40,25,15,20])),
'caption-table-three-wide':cap(table([(name(i),s(6),s(5)) for i in range(42)],[24,38,38])),
}
css="body{margin:60px;font:26px 'DejaVu Sans',sans-serif;background:#fff;color:#111}table{width:100%;border-collapse:collapse;table-layout:fixed}td{padding:5px 0;vertical-align:top}"
for k,v in P.items(): open(f'{out}/{k}.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css}</style>{v}')
