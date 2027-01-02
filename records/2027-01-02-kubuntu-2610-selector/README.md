# Selecting text on Kubuntu 26.10 closes the overlay without copying

The shared Ubuntu DEB tested for putgd/put.gd-desktop#4720 at b3cb8127e4e031a48e1dd9a394b64bb697146b8b runs on Plasma 6.7.5 Wayland with Qt 6.11.2. The page contains only generated words.

- selector.png shows Copy text ready to select the two lines.
- after-drag.png shows the overlay gone after the drag. No text reached the clipboard. The helper reported a Wayland interface revision mismatch and exited with code 4.
