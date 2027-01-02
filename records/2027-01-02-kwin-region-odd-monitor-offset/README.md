# Plasma Wayland shifts a region capture on an offset 150% screen

The test used put.gd nightly 27.102.13383, commit
`a2babd702ef007879ae0da44bcc14093d03f8462`, from the Debian 13 DEB in the lab.
The session was Debian 13 Plasma Wayland with KWin 6.3.6 and the native
ScreenShot2 capture route. The screen showed a synthetic color pattern.

- Upper output. 1920 × 1080 at 100%, position (0, 0).
- Lower output. 1920 × 1080 at 150%, position (1, 1080).
- Region. Drag from (601, 1400) to (681, 1480) on the lower output.

The native selection covered columns 900 through 1019 and was 120 pixels high.
The 121 × 120 file covered columns 898 through 1018. The crop differed on all
four attempts. Changing the lower output's x position to 2 gave the expected
pixels in each control. The final run took a compositor reference immediately
before and after the capture and confirmed that the pattern stayed put.

![Synthetic selected and saved crops](selection.png)
