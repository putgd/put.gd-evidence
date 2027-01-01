# Omarchy: the last corner stays after a click on Done

[#4667](https://github.com/putgd/put.gd-desktop/issues/4667). Scrolling captures of a made-up build log in Foot and a made-up page in Firefox, scrolled by hand to the end, on Omarchy with Hyprland in a lab container with a virtual 1920×1080 display. Before: put.gd 27.101.13251-nightly. After: an AppImage with the fix (cbeed100ab), unless another build is named.

- `before-and-after-done.png`: the bottom right corner of the saved picture after a click on **Done**, Foot at 125 % above and Firefox at 100 % below. Left before, right after (an earlier build of the fix, 49bcf30a2a).
- `pointer-moved-after-done.png`: the end of the saved picture with the fix, Foot at 150 %, when the mouse moves away right after the click on **Done**. Left: it went up, away from the bar, and the corner is complete. Right: it went left and stopped close to the bar. The corner is missing, with the warning, as before the fix.

## With a visible pointer

The lab's Omarchy hides its mouse pointer. For these captures it was made visible and drawn in software, so that Hyprland paints it into every frame.

| Foot, how it ended | Before | After |
| --- | --- | --- |
| 125 %, click on **Done** | corner missing with a warning, 4 of 4 | complete, 6 of 6 |
| 125 %, pointer over the page | corner missing with a warning, 1 of 1 | complete, 2 of 2 |
| 125 %, pointer outside the window | complete, 1 of 1 | complete, 1 of 1 |
| 125 %, mouse moves away right after **Done** | not tried | complete 9 of 11; 2 stopped close to the bar: corner missing with the warning |
| 150 % and a pointer of size 96, click on **Done** | corner missing with a warning, 1 of 1 | complete, 1 of 1 |
| 150 % and size 96, pointer over the page or beside the bar | corner missing with a warning, 3 of 3 | complete, 3 of 3 |
| 150 % and size 96, mouse moves away right after **Done** | corner missing with a warning, 3 of 3 | complete 8 of 10; 2 stopped close to the bar: corner missing with the warning |

No corner has a pointer or a piece of one. In one run the complete pictures at 125 % are the same in every pixel as the one the nightly saved with the pointer outside the window.

All of these pictures, the nightly's too, show the pointer once in the first screen, where it stood while the page was scrolled by hand. That is [#2831](https://github.com/putgd/put.gd-desktop/issues/2831). With the large pointer a few letters it covered are missing as well, before and after.

## With the lab's hidden pointer

Firefox at 100 % with the fix: 6 of 6 complete without a warning. Foot, ended with the scrolling hotkey (49bcf30a2a): 4 of 4 complete.
