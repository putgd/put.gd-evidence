# Auto-scroll ends before the page's last rows on Budgie X11

2026-12-31, put.gd 26.1231.12831-nightly on Ubuntu Budgie 24.04 (X11) in a lab container without a graphics card, on a busy machine. Firefox shows a made-up page of 100 rows. "Auto-scroll goes to the top first" is off.

- `last-rows-missing.png`: the last 420 px of a picture saved by Auto-scroll. It ends inside row 97. Rows 98 and 99, the last 116 px of the page, are missing, and put.gd gave no warning.
