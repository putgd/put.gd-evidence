"""Compare one build with the original base, using only archived synthetic inputs."""
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
from pathlib import Path
import subprocess
import sys

candidate = Path(sys.argv[1]).resolve()
reference = Path(sys.argv[2])
destination = Path(sys.argv[3])
destination.mkdir(parents=True, exist_ok=False)
hashes = {p: h for h,p in (s.split() for s in (reference / 'frames.sha256').read_text().splitlines())}
cases = [r for r in csv.DictReader((reference / 'verdict.csv').open()) if r['v'] == 'base']
assert len(cases) == 648 and len(set(r['key'] for r in cases)) == 648

def replay(case):
    key = case['key']
    tag, mode, _ = key.rsplit('.', 2)
    path = destination / key
    result = subprocess.run([candidate, case['n'], '12', mode, 'raw/' + tag, path.with_suffix('.bin')],
                            check=True, stdout=subprocess.PIPE)
    path.write_bytes(result.stdout)
    same_log = result.stdout == (reference / 'runs' / key).read_bytes()
    canvas = path.with_suffix('.bin')
    with canvas.open('rb') as f:
        digest = hashlib.file_digest(f, 'sha256').hexdigest()
    same_canvas = digest == hashes['out/' + key]
    if same_canvas:
        canvas.unlink()
    return key, same_log, same_canvas, digest, case['strict'], case['final']

with ThreadPoolExecutor(max_workers=4) as pool, (destination / 'compare.csv').open('w') as f:
    writer = csv.writer(f)
    writer.writerow(['key', 'same_log', 'same_canvas', 'sha256', 'base_strict', 'base_final'])
    differences = 0
    for row in pool.map(replay, cases):
        writer.writerow(row)
        if not all(row[1:3]):
            print('Difference', row, flush=True)
            differences += 1
print(len(cases), 'comparisons,', differences, 'differences')
sys.exit(int(differences > 0))

