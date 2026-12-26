# Linux Mint system audio and recording timing, 26 December 2026

The recording check failed once in three runs. The cause is unknown. The first run exceeded the 150 ms limit after resuming from pause. The two subsequent passes leave that failure on record.

All three runs used the same DEB build v26.1225.11794-nightly ([source](https://github.com/putgd/put.gd-desktop/commit/8dd91cc1a5889030fa2eb70e3f60c8d0f8a58033)) in disposable Kubernetes containers on Linux Mint Cinnamon X11 (mint-cinnamon-x11). The selectors.bar_sound check uses a moving counter and a synthetic tone. The table gives the largest video timing error with system audio on.

| UTC | Result | Video timing error | CPU wait |
| --- | --- | ---: | ---: |
| 05:21 | [Failed](https://github.com/putgd/put.gd-evidence/blob/c69dd841f1bd0855b1d2c49f9cf8e2e9656f7c5b/records/2026-12-26-map-results-274a4a9d8a/README.md) | +192 ms | 22.0% |
| 05:55 | [Passed](https://github.com/putgd/put.gd-evidence/blob/f9265431a13fc1db0706714fb1d1ca0bd03d5c07/records/2026-12-26-map-results-d4e7ff7bfb/README.md) | −17 ms | 1.4% |
| 06:18 | [Passed](https://github.com/putgd/put.gd-evidence/blob/5c94c9e1d07fbe1365fda498cd997323bcd9d83c/records/2026-12-26-map-results-61cddbf297/README.md) | −34 ms | 20.1% |

CPU wait measures the fraction of the recording interval when at least one runnable task on the node waited for CPU. The last run shared the original worker with no other test or build jobs. Its similar CPU wait and smaller error leave the connection between load and timing unresolved. Both later runs also passed with system audio off.
