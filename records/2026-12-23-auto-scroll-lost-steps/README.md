# Auto-scroll: lost wheel steps at the end and at the top of a page

Checks on real desktops for three pull requests: [#3314](https://github.com/putgd/put.gd-desktop/pull/3314) (the end reported mid-page, issue 3229), [#3315](https://github.com/putgd/put.gd-desktop/pull/3315) (moving the mouse on the way to the top, issue 3099) and [#3360](https://github.com/putgd/put.gd-desktop/pull/3360) (the top reported mid-page, issue 2725).

**Result:** with the three changes together, put.gd saved the whole page in every run. On the same slowed-down page, that day's nightly stopped early in every run, and once it also began too late.

## Builds

| Name here | Build | Commit | AppImage SHA-256 |
| --- | --- | --- | --- |
| nightly | 26.1223.10101 | `9db2f2f84` | `9f24e435f389ba3e321e986e5b076dec719ce1758c018fd8a77326197d1d40ac` |
| change, first package | 26.1223.10142 | `f2ad8d15c6481984bca9ff06492e5e7b04a6b973` | `6484093c96c6ea5b1f8e139e2a8884d007125bc3be781b4ec6c559924638595a` |
| change, final package | 26.1223.10145 | `a6c65bae32497066833ae0260ecba78a076a9d57` | `a704b54b52ba9ea190334b28781ebbf68fcefece551ae9dee49acd4fcdced413` |

Both packages of the change hold all three pull requests and come from CI ([first](https://github.com/putgd/put.gd-desktop/actions/runs/51284458854), [final](https://github.com/putgd/put.gd-desktop/actions/runs/51293088311)). The final one adds two rounds of review fixes to #3360; #3314 and #3315 are the same in both. The final package holds the exact heads `28f6ecf4d` (#3314), `a44e60f68` (#3315) and `c9fcf4d14` (#3360).

## The page

A Qt text page of 300 numbered rows, 6,321 px high (`gnome/run.py`). To imitate a busy application, the page's process is paused for 0.14 or 0.25 s and then runs for a random 0 to 0.8 s, over and over. put.gd scrolls it with its own auto-scroll. "To the top" means the page starts in its middle and "Scroll to the top first" is on.

## GNOME

Fedora 45 packages, GNOME Shell 51.2, Wayland, 1920x1080 at 100%, 23 December 2026, 08:59 to 09:07 UTC. The first package of the change.

| Page | nightly | The change |
| --- | --- | --- |
| No pauses | 6,321 of 6,321 px, 11.4 s | 6,321 px twice, 11.4 s each |
| Pauses of 0.14 s | not run | 6,321 px twice, 17.5 and 18.5 s |
| Pauses of 0.25 s | **3,423** and **5,880** px, each reported as the end | 6,321 px twice, 48.6 and 44.8 s |
| Pauses of 0.25 s, to the top | **1,470** px: starts 210 px too low and stops early, reported as complete | 6,321 px twice, 33.6 and 38.4 s |

All eight pictures of the change are the same as the reference pixel for pixel, and so are the parts the nightly saved.

![Six saved pictures side by side: three short ones from the nightly, three whole ones from the change](gnome/before-after.png)

`gnome/runs.jsonl` has every run. The `.log` files are put.gd's capture logs of the pictures beside them.

## Plasma: from the middle to the top

Aurora (Fedora 45), Plasma on Wayland, 1920x1080 at 100%, 09:31 to 09:34 UTC. The final package. The page starts in its middle and hangs for 0.25 s over and over.

| Build | Saved | Time |
| --- | --- | --- |
| The change, twice | 6,321 of 6,321 px both times, and both pictures are the same pixel for pixel | 50.9 and 43.9 s |
| nightly, once | **4,116** px: it found the real top this time, and then reported the end too early | 28.2 s |

So on this desktop the nightly showed only the wrong end. The wrong top shows in the GNOME run above. `plasma/` holds the pictures, the capture logs and `run.py`.

## Plasma: the lab's own checks

Kubuntu 26.04, Plasma on Wayland, the final package, 09:14 to 09:26 UTC. All three passed (`kubuntu/results.json`; the commit in it is that of the test tools). The first package passed the same three before.

- `scroll.long_page`: a long page in a browser, to its end.
- `scroll.done_halfway`: Done and the mouse in every state of the bar, also on the way to the top.
- `scroll.text_views`: GTK and Qt text views, wide and narrow. Every row is there once and in order.

## Issue 2706: stray header colour

The same test as in the issue's comment of 07:56 UTC: a page of 240 rows with a pinned header and footer, captured with auto-scroll, header, footer and side panes included. Aurora, Plasma, 09:16 to 09:43 UTC, nightly and the final package in turn. The number is how many pixel rows contain stray header colour.

| Browser | nightly | The change |
| --- | --- | --- |
| Chromium 159 | 8, 5, 10, 7, 9, 8, 7 | 7, 11, **30**, 10, 12, 10, 8 |
| Firefox 162 | 22, 22, 22 | 26, 23, 23 |
| Only the scrolling part, both browsers | not run again (0 before) | 0, 0 |

Other captures of the same nightly on that morning, made with the same script, had 8 to 19 and 6 to 9 rows in Chromium, and 15 to 26 and 18 to 33 in Firefox. All 240 numbered rows are readable in every capture above.

**Is it worse with the change? No, as far as this can show.** The change only acts on a wheel step that moved nothing. In all of these captures that is the last step (`steps.txt`), so it can only touch the last screen. There the two builds have the same number of stray rows: 4 to 7 on the nightly and 5 to 7 with the change in Chromium, 13 to 31 and 20 to 21 in Firefox (`rows.txt`, `rows-nightly-earlier.txt`).

The capture with 30 rows has 7 on its last screen. Its extra rows are near the top (5 to 11) and in the middle (5,325 to 5,336), where the change wasn't active. Chromium drew fewer pictures in that capture, but a nightly capture with even fewer had only 7 stray rows, so that alone doesn't explain it.

**Two nightly captures are left out of the table.** In run 21, put.gd's own Settings window was in front of the page, a fault of the test, so it doesn't count. In run 24 the page moved by 50 px and then didn't answer three more wheel steps. The nightly said that nothing scrolls there and handed the page back after 943 px (`nightly-stopped-early.log`). It did not report the end. Why the page stopped answering is not known, and one such capture says nothing about either build.

The files: `captures.jsonl` has every result, `pin.py` is the test, `pinrows.py` and `pincmp.py` made the two lists. The scripts use small helpers for the lab's mouse and screen, which are not here.
