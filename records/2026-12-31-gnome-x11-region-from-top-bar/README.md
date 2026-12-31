# A region drag from GNOME's top bar selects nothing on X11

put.gd 26.1231.12790-nightly, Ubuntu 24.04 with GNOME on X11, in a lab container with an empty test account.

- `after-a-drag-from-the-top-bar.png`: the screen after **Capture region** and a drag from (300, 16) on the top bar to (700, 300). Nothing is selected or saved, and put.gd still waits for a selection. 26.1231.12657-nightly does the same.
