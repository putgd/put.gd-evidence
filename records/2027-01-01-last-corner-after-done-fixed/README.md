# Omarchy: the last corner stays after a click on Done

[#4667](https://github.com/putgd/put.gd-desktop/issues/4667). Scrolling captures of a made-up build log in Foot (125 %) and a made-up page in Firefox (100 %), scrolled by hand to the end, on Omarchy with Hyprland in a lab container with a virtual 1920×1080 display.

`before-and-after-done.png`: the bottom right corner of the saved picture after a click on **Done**, Foot above and Firefox below. Left: put.gd 27.101.13251-nightly. Right: an AppImage with the fix (49bcf30a2a).

Cells put.gd reports as never seen (`hiddenCells`):

| How it ended | Before, Foot | Before, Firefox | After, Foot | After, Firefox |
| --- | --- | --- | --- | --- |
| Click on **Done** | 8,448 (1 capture) | 4,928 (1) | 0 (4) | 0 (4) |
| By command, pointer over the page | 8,448 (1) | 5,159 (1) | 0 (1) | 0 (1) |
| By command, pointer outside the window | 0 (1) | 0 (1) | 0 (1) | 0 (1) |
| Scrolling hotkey, pointer outside the window | not tried | not tried | 0 (2) | not tried |
| Scrolling hotkey, pointer over the page | not tried | not tried | 0 (2) | not tried |

All ten Foot pictures with the fix are identical, byte for byte of their pixels. None of the captures with the fix ends with a warning.
