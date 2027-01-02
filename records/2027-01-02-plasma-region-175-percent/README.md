# A Plasma region includes one extra row and column at 175%

The test used put.gd nightly 27.102.13383, commit
`a2babd702ef007879ae0da44bcc14093d03f8462`, on Kubuntu 26.04 with
Plasma Wayland and KWin 6.6.7. There was one 1920 x 1080 virtual
display at (0,0), set to 175%. The scene used a synthetic pattern
and captures saved locally.

An 80 x 80 logical drag from (508,268) to (588,348) saved a
141 x 141 PNG three times. KWin's independent ScreenShot2 CaptureArea
returned a 140 x 140 native image each time. All 140 x 140 selected
pixels matched in the saved file. One extra column and one extra row
appeared along the right and bottom edges. The 150% and 200% controls
returned the same dimensions as KWin.

![The reference and saved capture with the bottom-right corner enlarged](region.png)
