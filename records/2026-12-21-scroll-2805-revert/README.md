# Scroll capture revert #2805 matches the pre-merge tracker in 648 of 648 replays

[PR #2805](https://github.com/putgd/put.gd-desktop/pull/2805) at `263d3d6fafeba1eef7c8d3f128fe45732b0525c5` produced the same session log and final canvas SHA-256 as `01152cbb380a6b4f62699e1ff3e1fdecdd41c736` in **every case**. All 216 additional 100% cases matched both that base and the pre-revert candidate `daafdb5314037ea27b3637f303cc0ef92465e4a0`.

| Scale | Matching traces and canvases | Right | Silently wrong | Stop or warning | Cosmetic |
|---|---:|---:|---:|---:|---:|
| 125% | 216/216 | 106 | 3 | 87 | 20 |
| 150% | 216/216 | 159 | 6 | 36 | 15 |
| 175% | 216/216 | 103 | 1 | 83 | 29 |
| All fractional | 648/648 | 368 | 10 | 206 | 64 |

These results establish parity, including known failures. The strict count treats even a temporary loss message or pause as a warning on a wrong result. Counting corrupt saves after a temporary loss as wrong gives 26 wrong. See [the original methods and logs](https://github.com/putgd/put.gd-evidence/tree/1325fc9b836a58a8297e19355d668d88cb132da1/records/2026-12-21-scroll-2747-replay) and the [discussion on #2708](https://github.com/putgd/put.gd-desktop/issues/2708#issuecomment-7897884958).

## Recovery

Three manual scenarios at each of 100%, 125%, 150% and 175% gave identical traces and final pixels on the revert and base. On the GTK ruler, after logical positions 400 and 420 the replay jumps to 5000, 5037, 5074 and 5111. Done there ends lost. Returning directly to 420 recovers on the first return frame at every scale. On a slow return from 459 down to 419, the tracker recovers on the second return frame at 100%. At all three fractional scales it recovers at 420 (frame 40 of 41) and is lost again at Done on 419. This older limitation remains. With #2747, the same fractional returns stay lost throughout.

Source inspection confirmed removal of `recoversByHand()` and `lostForGood` through the tracker, session, bar and service, including the inspect field that previously read false at 100%. Calling the compiled bar functions with each build's catalog confirmed “Scroll back a little” after manual and automatic loss on the revert, just as on the base and on the pre-revert 100% path. The later availability change remains. The bar disables starting auto-scroll while lost and still permits pausing an active automatic recovery.

## Evidence and rerun

This was an offline run on a Kubuntu 26.04 builder using the production tracker and session, a memory canvas, synthetic frames, clock and wheel input. The bar helper calls the real label and availability functions without creating a window. There was no live desktop check or end-to-end service invocation.

* [compare.csv](compare.csv) has 648 equality checks keyed by the original base filename. [traces.jsonl](traces.jsonl) has the revert logs as key and text pairs. [checks.csv](checks.csv) and [whole.jsonl](whole.jsonl) cover the 100% comparison. [recovery.jsonl](recovery.jsonl) holds the 36 logs for the three builds. [recovery.log](evidence/recovery.log) includes final canvas hashes. [bar.log](evidence/bar.log) contains the actual words.
* Use the original record's README to stage base and ship, generate or restore the raw inputs and unpack the reference logs into `reference/runs`. The additional source tree is `h263d3d6fa` at the full head above. Stage it as for base, with the same socket path preflight. For each tree include `src/ui/*.h`, `src/record/ScrollBar.cpp`, `src/record/ScrollBar.h`, `src/record/Overlays.h`, `src/record/BarPlacement.h`, `src/record/SmoothClock.h` and `src/platform/Geometry.h`.
* Copy the helpers in this record's `evidence/` directory to the work directory's `evidence/` alongside the original `compare.py`. The original generator comes from the ship revision. Both base and revert build with `-DOLD`, without setting a scale option. Copy `inputs.sha256` to the work directory and check the input hashes before comparing. Use fresh result directories.

```bash
set -eo pipefail
export TMPDIR="$PWD"
nice -n 10 sha256sum --quiet -c inputs.sha256
nice -n 10 bash evidence/build.sh h263d3d6fa
nice -n 10 python3 -B evidence/compare.py h263d3d6fa/sim reference check263d3d6fa
nice -n 10 g++ -include cstdlib -std=c++20 -O2 -ffunction-sections -fdata-sections -Iship -Iship/src evidence/recovery.cpp -Wl,--gc-sections -o recovery
nice -n 10 python3 -B evidence/recovery.py >evidence/recovery.log
nice -n 10 python3 -B evidence/whole.py
nice -n 10 bash evidence/bar.sh
```
