# Chromium manual scroll capture can repeat rows

These PNGs are the unmodified scrolling capture results from put.gd AppImages running on Aurora 45 Plasma Wayland at 100% scale in a disposable guest. The target was a local HTML page of 100 synthetic numbered rows, each 40 pixels high. The browser reached the bottom at y=3080. The correct image is 1280 × 4000.

- `9027-repeated-rows.png` is the draft v26.1221.9027 output. It is 4562 pixels high and repeats rows 59–72.
- `8716-repeated-rows.png` is the published v26.1216.8716 output. It is 5044 pixels high and repeats rows after a different join.
- `wheel-schedule.json` lists the original 30 manual wheel notches in seconds from the first event, with the sign and the browser position observed before each notch.
