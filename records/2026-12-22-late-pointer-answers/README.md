# Auto-scroll with late pointer answers on Omarchy (#3110, #3119)

Auto-scroll on Hyprland asks the compositor where the pointer is three times per wheel step. Nightly gave up on an answer after 250 ms; #3119 waits up to 2 seconds. These captures hold the answers back on purpose.

**Result.** With #3061, #3048 and #3119 together, 21 of 21 captures ended as they should. With #3119 alone, 1 of 14 captures with late answers lost rows without a warning, so #3048 has to be merged before it.

## Setup

- Omarchy (Hyprland, Wayland) in a virtual machine with 2 processors and 4 GB, 1920x1080, a new disk for each run.
- Chromium, full screen, showing a page 4,920 px long from the capture's start to its end. Its rows look alike except for their number, so a wrong place is easy to take and easy to see.
- `scripts/relay.py` stands between put.gd and Hyprland's request socket and holds back only the answers to "where is the pointer". The mouse nudges come from the virtual machine's own pointer device, as a person's would.
- "Complete" means the page's end was reached and every row is right.

| Run | Package | Commit | SHA-256 |
| --- | --- | --- | --- |
| first, "nightly" | 26.1222.9760-nightly | `5719eed23ba8f12accc7e8fd606e7843d1dc4bc2` | `beafd6ac…` |
| first, "late" | 26.1222.9827, #3119 alone | `3f2926356714b734bc65093edcc373dd595d880e` | `2732b9b8…` |
| second, "both" | 26.1222.9847, #3061, #3048 and #3119 | `1d7331ab2dbc73b66f816f685fe7dc4c11516458` | `65eeeecf…` |

The full checksums are in each run's `captures.json`.

## Captures

| Answers | nightly | #3119 alone | all three |
| --- | --- | --- | --- |
| Always 400 ms late | 0 of 5 complete, all stop at the first step | 9 of 10 complete, 1 lost rows without a warning | 10 of 10 complete |
| 100 to 900 ms late, at random | not run | 4 of 4 complete | 4 of 4 complete |
| None from some point on | not run | 2 of 2 stop after 2.0 seconds, the rows so far are right | 1 of 1 the same |
| Held back while the mouse is moved | not run | 3 of 3 pause, the pointer stays where it was moved | 5 of 5 the same |
| Not held back | 1 of 1 complete | 1 of 1 complete | 1 of 1 complete |

**Two captures of the first run don't count as nudges:** `late-nudge-9` and `late-nudge-13`. The script asked for the same pointer position as an earlier nudge, and the pointer device sends nothing for that. The mouse never moved, and both ended like a capture without an answer. In the second run every nudge goes to a new position.

## The capture that lost rows

`first/late-fixed-400-14`: rows 072 to 077 (240 px) are missing from the picture, and rows 061 to 071 are partly mixed with others.

Hyprland sends a picture only when something on the screen changes. In the trace, the step sent at `t=817908` finished in pictures that put.gd leaves out because the pointer is over the page. The last of them came 1 ms after the pointer had left. No other came for a second, so put.gd took the step for no movement and dropped the distance it expected. The next picture, at `t=819552`, was then accepted at the old place with a confidence of 0.84.

#3048 takes a fresh look before a step counts as no movement. In the second run all 14 captures with late answers needed exactly 22 wheel steps, and none was taken for still by mistake.

## Simulation

`simulation/` runs whole captures of pages that send a picture only when something changes. The five columns are: no wait; up to 250 ms after the wheel; always 400 ms; 100 to 900 ms at random; 1.9 seconds after the wheel. `.` is a complete picture, `S` lost rows without a warning, `n` and `h` stop with a message. Page 1 is the one used on Omarchy, page 2 is text, page 3 is text whose middle repeats every 200 px.

| Late answers (last three columns) | #3119 alone | all three |
| --- | --- | --- |
| Complete | 30 of 144; most stop early | 144 of 144 |
| Lost rows without a warning | 4 of 144 | 0 of 144 |

With answers inside 250 ms, 1 of 48 captures with all three changes lost rows without a warning, on page 3. The middle of that page repeats exactly. One frame couldn't be placed, and after the next step the screen was pixel for pixel the same as at the last placed frame, 400 px earlier. put.gd took that for no movement. It doesn't depend on late answers; it is noted in #3121.
