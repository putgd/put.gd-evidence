# Fractional scroll capture before and after #2747

In 648 synthetic captures per revision, 11 stable, 10 base and 121 candidate outputs were wrong without a loss message or pause. The base had the fewest failures overall. At 125% it tied stable on this strict definition, with fewer edge defects and fewer bad saves after a transient warning. The new matcher followed some GTK movements that both older builds missed. These counts describe the fixtures, not desktop prevalence.

| Build | Commit in putgd/put.gd-desktop | Right | Silent wrong | Stop or warning | Cosmetic |
|---|---|---:|---:|---:|---:|
| stable | 9a54244a076ea0b40ad57e26ca8755af41efb7f8 | 135 | 11 | 209 | 293 |
| base | 01152cbb380a6b4f62699e1ff3e1fdecdd41c736 | 368 | 10 | 206 | 64 |
| ship (candidate tested) | daafdb5314037ea27b3637f303cc0ef92465e4a0 | 158 | 121 | 338 | 31 |

[Issue #2708](https://github.com/putgd/put.gd-desktop/issues/2708) tracks the redo. See also [the two regressions](https://github.com/putgd/put.gd-desktop/pull/2747#issuecomment-7897363734) and [the older reversal](https://github.com/putgd/put.gd-desktop/issues/2804). This matrix is a separate workload. It does not contain every adversarial pair from those reports.

## Read the evidence

* `verdict.csv` has one row per attempt. The last column is the strict count above. The `final` column also counts corrupt images kept after a temporary loss message or a generic pause as wrong. Those totals are 38, 26 and 121. The two columns keep explicit no-movement and lost handbacks in the stop group. A warning does not establish that the partial image was good. Two stable runs reached the simulated time bound while lost.
* `verdict.txt` and `breakdown.txt` split results by scale, mode and input. `runs.jsonl` holds all 1,944 original session logs as [key, text] pairs. `gtk.*.log` is the separate 80-notch check. The older sessions reported loss twice and then placed the page at −387 instead of +213.75. After a pause, Done kept the same 1,187 rows in both builds. The candidate reached 9,366 rows.
* The key is `n.kind.panel.rate.mode.build`. Scale is n/4. Kinds 0, 1, 2 and 3 are GTK ruler, plain text, partly redrawn text and a numbered repeating list. The panel covers 0, 80 or 240 rightmost physical columns. Mode 0 is manual scrolling. Modes 1 and 2 are auto with one paint per notch or per burst. The session chooses its own steps, hints and retries. All modes press Done at a handback. Auto can reach the page end first.
* The 800 × 800 frames start at logical position 400. The subsequent 12 positions add the floor of cumulative logical movement. The [GTK test](https://github.com/putgd/put.gd-desktop/blob/daafdb531/tests/unit/test_scroll_fractional.cpp#L747-L748) supplies 85.67 and 72.33 for 125% and 150%. We reused 85.67 at 175%. The [Qt fixture](https://github.com/putgd/put.gd-desktop/blob/daafdb531/tests/unit/test_scroll_tracker.cpp#L3773-L3785) supplies 90, [Firefox](https://github.com/putgd/put.gd-desktop/blob/daafdb531/tests/unit/test_scroll_tracker.cpp#L4859-L4866) 132 and [Chrome](https://github.com/putgd/put.gd-desktop/blob/daafdb531/docs/design/scroll-capture.md#L973-L978) 180. Extra movement controls are 54 and 120 from the Qt and Chromium cases. Treating them as logical distances at every scale is a modeling choice. The partial redraw keeps the previous 400 × 80 pixels at (200,100) on moves 1, 5 and 9.
* The oracle checks origin, height, placements and moving pixels outside the sidebar. It permits a half-pixel tie and accepts a pixel from any delivered clean frame at a legal coordinate. It compares the stale patches with clean text. After checking geometry, it counts damage on multiple rows with more than 40 wrong interior pixels on one row as wrong. The cosmetic category includes an eight-pixel boundary strip, scattered specks and single-line redraw defects. `peak` and `dh` are signed placement and height errors in pixels. Pixel counts of −1 mean comparison was unnecessary for a stop or incorrect extent.
* This used a memory canvas with synthetic frames, wheel input and clock on a Kubuntu 26.04 builder. The same GTK-style area filter was used for all applications. Live applications can use different fonts, wheel distances, easing, rasterization, event timing and damage delivery. No live desktop, UI visibility or encoded file was tested.

## Reproduce

Use a fresh private work directory on a Linux builder with about 25 GiB free. The run used GCC 15.2, Qt Core 6.10.2, FreeType, DejaVu Sans, Python 3.14 and NumPy 2.3.5. The checksums in `build.sha256` identify the binaries and font. Use Bash and set `REPO` to an absolute desktop repository path with all three commits. Set `RECORD` to this record's absolute directory. Follow the project's lab guard rules. The commands run offline after those sources are available and never launch a desktop app.

```bash
set -euo pipefail
umask 077
export TMPDIR="$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
mkdir evidence raw out evidence/runs
cp "$RECORD"/*.cpp "$RECORD"/*.py "$RECORD"/build.sh evidence/
python3 - <<'PY'
from pathlib import Path
for name in ('stable', 'base', 'ship', 'evidence'):
    path = str((Path.cwd()/name/'putgd/session.sock').resolve())
    assert len(path.encode()) <= 107, path
PY
for spec in stable:9a54244a0 base:01152cbb3 ship:daafdb531; do
    v=${spec%:*}
    rev=${spec#*:}
    mkdir "$v"
    extra=()
    if [[ $v != stable ]]; then extra+=(src/record/ScrollPointerHistory.h); fi
    if [[ $v == ship ]]; then extra+=(tests/unit/test_scroll_fractional.cpp); fi
    git -C "$REPO" archive "$rev" src/core src/record/ScrollSession.cpp \
        src/record/ScrollSession.h src/record/ScrollInjector.h src/strings/en \
        tools/strings "${extra[@]}" | tar -xf - -C "$v"
    nice -n 10 bash evidence/build.sh "$v"
done
nice -n 10 g++ -std=c++20 -O2 -ffunction-sections -fdata-sections -Iship -Iship/src \
    evidence/gen.cpp -Wl,--gc-sections $(pkg-config --libs --cflags freetype2) -o gen
nice -n 10 python3 -B evidence/grid.py >evidence/completed.txt
nice -n 10 ./gen 5 0 80 80 85.67 >gtk.bin
for v in stable base ship; do
    nice -n 10 "./$v/sim" 5 80 1 gtk.bin "$v.bin" >"evidence/gtk.$v.log"
done
nice -n 10 python3 -B evidence/pix.py evidence/metrics.csv
nice -n 10 python3 -B evidence/stale.py >evidence/stale_all.txt
nice -n 10 python3 -B evidence/verdict.py >evidence/verdict.txt
nice -n 10 python3 -B evidence/breakdown.py >evidence/breakdown.txt
cmp "$RECORD/verdict.csv" evidence/verdict.csv
nice -n 10 sha256sum --quiet -c "$RECORD/frames.sha256"
```

The generator uses assertions during font loading. Keep them enabled. The two Python drivers use at most four workers each. The raw inputs and canvases are reproducible from the generator and the checksums, so the large binary archive is kept separately on the builder.

## Compare a new revision with the base

Keep the original generator and raw frames fixed. Stage the new source as above under a fresh short name, e.g. `candidate`, including the tracker and any new dependencies. Check the same socket length limit and run `nice -n 10 bash evidence/build.sh candidate`. If the tracker interface changed, adapt the harness only after recording the original behavior. From the work directory, unpack the reference logs into a new directory and compare the session traces and output hashes.

```bash
mkdir -p reference/runs
cp "$RECORD"/{frames.sha256,verdict.csv} reference/
python3 - "$RECORD/runs.jsonl" <<'PY'
import json, pathlib, sys
for line in open(sys.argv[1]):
    key, text = json.loads(line)
    assert pathlib.Path(key).name == key and key not in ('.', '..')
    (pathlib.Path('reference/runs') / key).write_text(text)
PY
nice -n 10 python3 -B evidence/compare.py candidate/sim reference comparison
```

This last command returns a nonzero status on any difference. It retains each candidate log, a CSV with per-case equality and any differing canvases. A difference needs inspection, since intended improvements change the reference too.
