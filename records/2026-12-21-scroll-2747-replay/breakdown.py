from collections import Counter
import csv
from pathlib import Path
import re
data=list(csv.DictReader(open('evidence/verdict.csv')))
for v in ['stable','base','ship']:
 a=[r for r in data if r['v']==v]
 for m in ['manual','auto']:
  b=[r for r in a if ('manual' if r['mode']=='0' else 'auto')==m]
  print(v,m,Counter(r['strict']for r in b),Counter(r['final']for r in b))
 print('wrong claims',Counter((r['tag'],r['n'])for r in a if r['strict']=='wrong' and r['end']=='PageEnd' and r['skip']=='0'))
 print('flags',Counter((r['by'],r['lost'],r['cap']) for r in a if r['final']=='stop'))
 print('whole/fractional on apps',Counter((r['frac'],r['strict'])for r in a if r['n']=='5' and r['rate'] not in ('54.0','120.0') and r['k']!='0'))
 print('125',Counter((r['rate'],r['strict'])for r in a if r['n']=='5'))
 print('bursts',Counter(int(i) for r in a if r['mode']!='0' for i in re.findall(r'^wheel (\d+) ->',Path('evidence/runs',r['key']).read_text(),re.M)))
 print('maxdev',max((float(r['dh']),r['key']) for r in a if r['tag']=='geometry'))
 for r in a:
  if r['tag']=='stall':
   raw=Path('raw',r['key'].rsplit('.',2)[0])
   with open(raw,'rb') as f:assert Path('out',r['key']).read_bytes()==f.read(2560000)
for tag in ('all','frac','gtk','ordinary','whole'):
 d={r['key'].rsplit('.',1)[0]:{}for r in data}
 for r in data:
  if r['n']!='5':continue
  if tag=='frac' and r['frac']!='1':continue
  if tag=='whole' and r['frac']!='0':continue
  if tag=='gtk' and r['rate']!='85.67':continue
  if tag=='ordinary' and (r['k']=='0' or r['rate'] in ('54.0','120.0')):continue
  d[r['key'].rsplit('.',1)[0]][r['v']]=r['final'] in ('right','cosmetic')
 print(tag,Counter((z['base'],z['ship'])for z in d.values()if z))

