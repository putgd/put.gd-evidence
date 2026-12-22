# The same fault with the published nightly

`v26.1222.9658-nightly` (9d59db7c1) on the same desktop and page, with both processors kept busy for the whole capture. At `t=582595` a frame came 80 px further down (page row 1,569 after 1,489) while the wheel estimate was 0±4 px. It was taken for standing still, and the picture is 4,840 px tall instead of 4,920.

`trace.log` and `saved-wrong.png` are from that capture. To replay it, put `saved-right.png`, `log.py` and `replay.cpp` from the folder above beside them and follow the README there. #3060's tracker loses the same 80 px on these frames.
