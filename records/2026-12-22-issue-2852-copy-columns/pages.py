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
P={
'table-files':table(files,[40,25,15,20]),
'table-mail':table([(random.choice(people),s(9),f"{random.randint(8,20)}:{random.randint(10,59)}") for _ in range(46)],[18,70,12]),
'table-github':table([(name(i),s(6),f"{random.randint(2,30)} days ago") for i in range(46)],[30,52,18]),
'table-numbers':table([[f"{random.randint(1,99999)/100:.2f}" for _ in range(8)] for _ in range(48)],[12.5]*8),
'table-settings':table([(s(3)[:-1],random.choice(["On","Off","Automatic","Every day"])) for _ in range(40)],[70,30]),
'table-wrapped':table([(name(i),s(60),random.choice(["Open","Closed"])) for i in range(16)],[25,55,20]),
'table-long-cells':table([(s(5),s(6),s(5)) for i in range(45)],[34,33,33]),
'table-two-rows':table([(s(2),"On"),(s(2),"Off")],[75,25])+art(6),
'columns-two':f'<div style="columns:2;column-gap:160px">{art(24)}</div>',
'columns-three':f'<div style="columns:3;column-gap:140px">{art(24)}</div>',
'columns-title':f'<h1>{s(6)}</h1><div style="columns:2;column-gap:160px">{art(20)}</div>',
'sidebar':'<div style="display:flex"><div style="width:500px;line-height:2.4">'+''.join(f'<div>{random.choice(W).capitalize()}</div>' for _ in range(30))+f'</div><div style="width:2400px;margin-left:200px">{art(14)}</div></div>',
'files-beside-article':'<div style="display:flex"><div style="width:1700px">'+table(files[:40],[40,25,15,20])+f'</div><div style="width:1600px;margin-left:200px">{art(14)}</div></div>',
'one-column':f'<div style="width:3300px">{art(16)}</div>',
'cards':'<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:120px">'+''.join(f'<div><h2>{s(2)}</h2><p>{s(14)}</p><b>{random.randint(10,999)}</b></div>' for _ in range(16))+'</div>',
}
css="body{margin:60px;font:26px 'DejaVu Sans',sans-serif;background:#fff;color:#111}table{width:100%;border-collapse:collapse;table-layout:fixed}td{padding:5px 0;vertical-align:top}"
for k,v in P.items(): open(f'{out}/{k}.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css}</style>{v}')
