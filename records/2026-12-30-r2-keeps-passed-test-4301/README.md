# A Cloudflare R2 destination keeps its passed test when link validity changes

Issue putgd/put.gd-desktop#4301, pull request putgd/put.gd-desktop#4310. Recorded 2026-12-30 in Ubuntu 26.04 GNOME Wayland containers.

The account ID, bucket and keys are made up, and no request went to Cloudflare. The passed test was written into put.gd's status file in the form versions before the fix save it, and put.gd was then started. After that, only the settings named below were changed, on the Destinations page.

| Picture | Build | What it shows |
| --- | --- | --- |
| `before-7-days-connected.png` | 26.1230.12459-nightly | The destination is Connected, with links that last 7 days. |
| `before-3-days-ready-to-test.png` | 26.1230.12459-nightly | After changing only Links last to 3 days, it says Ready to test. |
| `after-3-days-still-connected.png` | 26.1230.12491-dev, commit `df676df4558114a2a1097617754dad61627f1ff9` | After the same change, it still says Connected. |

| Step | Before: test, encrypted-links check | After: test, encrypted-links check |
| --- | --- | --- |
| put.gd started with the saved test | passed, passed | passed, passed |
| Links last 3 days | untested, changed | passed, passed |
| Request timeout 90 seconds | untested, changed | passed, passed |
| Another bucket | untested, changed | untested, changed |
