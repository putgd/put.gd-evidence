# Auto-scroll capture missing 38 rows at the start without warning (Chromium pane, Fedora 45 Plasma Wayland)

Observed during capture 10 of the 10-run alternating `#2706` Chromium `pane` A/B check for PR #3355 (merged as `4f53a0b7d`).

## Environment & build

- **OS / Desktop:** Fedora 45 Plasma Wayland, KWin 6.8.4, 1920×1080 at 100% scale (`dpr = 1`).
- **Host load during capture:** `5.77` at start → `6.08` at finish (a background VM guest was running on the same host).
- **Browser & page:** Chromium, local synthetic `chat.html?ruler&n=240` (240 numbered 40 px rows inside a scrolling pane with pinned header, footer, and sidebars; `scrollHeight = 9,600`, full pane expected height `9,718 px`).
- **Selection:** `[120, 113, 1620, 893]` (header, footer, and side panes included), `driver: "putgd"`.
- **Build:** `26.1223.10369-dev+g59c0797aa366`, git commit `59c0797aa36657f045e7e838b2a8477d71d6de07`, `commitCount: 10369`, `dirty: false` (CI AppImage from PR #3355).

## Result

- **Expected:** `1620 × 9718`, `240/240` readable rows, contiguous from row 0 through row 239.
- **Actual:** `1620 × 9680` (**38 px / ~1 row short**), `endReason: "end_of_content"`, `endedLost: false`, `framesPlaced: 518`, `framesSkipped: 0`, `recovered: 0`, `mismatched: 0`, `orderUnsure: 0` (no warning of any kind).
- **Where rows went missing:** Rows `0..8` align at `y + 0`. During the first wheel notch (`t=585862`), Chromium scrolled to `position 50` (`t=585949`), then **10 consecutive frames** (`t=585983..586266`, spanning ~283 ms while the page was still moving) returned `no_movement offset 0 position 50 confidence 0.55..0.57` via the `stillFallback` path (`src/core/ScrollTracker.cpp:8300`). After the second wheel notch (`t=586211`), the next placed frame (`t=586283`) landed at `offset 121 position 171 confidence 1.00`, which is 38 px short of the true scroll position, shifting the remainder of the capture upward by 38 px.
- **Scorer readout:** Inside the page body (`y < 9550`), only 2 rows (`[2, 279]`, 433 px) had stray header colour; the other 42 rows (`y = 9557..9599`, 46,211 px) reported as stray header colour are the `#161b26` pinned footer shifted 38 px upward into the `9,600 px` body comparison window.

## Files

- `artifact.png` — saved 1620×9680 capture (`sha256: 2ae350f6c4a37ae517e314fbd7d51ea7ce9a7a31fec0364e6c51f1f9b19f7dd1`).
- `trace.log` — full `PUTGD_RECORD_DEBUG_LOG` tracker and wheel-injection trace.
- `inspect.json` — final `scroll.inspect` reply.
- `result.json` — capture metrics and host load before/after.
