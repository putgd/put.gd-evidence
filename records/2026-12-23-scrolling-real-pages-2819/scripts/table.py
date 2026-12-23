"""One line of facts per capture, for the report. table.py > facts.json"""
import json
from pathlib import Path
out = {}
for d in sorted(Path('shots').iterdir()):
    if not (d/'judge.json').exists(): print('not judged', d.name, file=__import__('sys').stderr); continue
    r, j = json.loads((d/'result.json').read_text()), json.loads((d/'judge.json').read_text()); e = j.get('end') or {}
    out[d.name] = {'page': r['page'], 'url': r['url'], 'browser': r['browser'], 'scrolled': r['mode'], 'at': r['at'], 'seconds': r.get('seconds'), 'savedSize': j.get('size'), 'expectedHeight': j.get('expected'), 'pageHeightBeforeEndAfter': j.get('pageTall'),
        'cellsCompared': j.get('cells'), 'cellsDifferent': j.get('wrong'), 'differences': j.get('runs'), 'paused': r.get('paused'), 'popup': r.get('popup'), 'hidden': r.get('hidden'), 'stoppedAt': [r.get('end', {}).get(k) for k in ('y', 'max')], 'error': r.get('error')} | e
print(json.dumps(out, indent=1))
