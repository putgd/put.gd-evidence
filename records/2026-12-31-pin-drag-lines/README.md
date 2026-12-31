# Dragging a pin on KDE at 150 and 175 % (put.gd-desktop #4521)

A made-up test picture is pinned on a white page and dragged once, on Debian 13 with KDE Plasma on Wayland, in a lab container.
Each picture is the same part of the screen after that drag.

- `before-150.png`, `before-175.png`: nightly 26.1231.12896. The pin's old top and left edges stay on the screen.
- `after-150.png`, `after-175.png`: commit 4d928402e8eda2e6f506df0e24bc86529af5373c. Nothing stays behind.

Six drags at each display scale. Drags that left lines:

| Scale | Nightly 26.1231.12896 | With the fix |
| --- | --- | --- |
| 100 % | 0 of 6 | 0 of 6 |
| 125 % | 6 of 6 | 0 of 6 |
| 150 % | 5 of 6 | 0 of 6 |
| 175 % | 6 of 6 | 0 of 6 |
