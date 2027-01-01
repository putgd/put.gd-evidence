# Calc at 125 %: Auto-scroll stopped after the first page

For put.gd issue #4650. Auto-scroll over a sheet with 260 numbered, made-up rows in LibreOffice Calc, Fedora 45 (GNOME on Wayland) in a container, display scale 125 %, area 900 x 690 pixels. Each picture shows parts of one saved image, with a red bar where rows were left out.

- `before-calc-125.png`: nightly 27.101.13227. The image ends at row 44, and put.gd gave the wheel back with its message that nothing moves.
- `after-calc-125.png`: AppImage of commit f7b5b029f1d95cb5154c6e51646b2ed9aaa2fba3. The image goes on to row 260 and a few empty rows below it. There put.gd lost its place, because empty rows all look the same, and said so.
