import json,sys,os
# old order rebuilt from the engine's word list, new order from the copied text; blank lines ignored
for f in sys.argv[1:]:
  for l in open(f):
    d=json.loads(l); old=[];line=None;prev=None
    for i,w in enumerate(d['wordList']):
        if not w['k']: continue
        if w['l']!=line: old.append(w['t']); line=w['l']
        else: old[-1]+=('' if w.get('a') and prev==i-1 else ' ')+w['t']
        prev=i
    new=[x for x in d['text'].split('\n') if x]
    same=old==new
    print(('same ' if same else 'MOVED'),os.path.basename(d['image']),len(old),'lines',d['totalMs'],'ms','cut' if d['truncated'] else '', '' if sorted(' '.join(old).split())==sorted(' '.join(new).split()) else 'WORDS DIFFER')
    if not same: print('     ',' | '.join(new[:7])[:330])
