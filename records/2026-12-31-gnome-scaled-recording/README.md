# Recordings on a GNOME display at 150 %: saved again, and a window that is cut off

Issue 4553 and a second bug found while testing its fix. Ubuntu 26.04, GNOME 50 Wayland, one display of 1920x1080 at 150 %, a lab container with an Intel GPU, 31 December 2026. All text on screen is made up.

Development build of the fix (a8b88306c2):

- `gnome-150-bar-says-1170x630.png`: the recording bar names the size the region has on the screen.
- `gnome-150-saved.png`: the review after Save a copy as MP4.
- `gnome-150-review-with-covers.png`: a redaction, a blur, a rectangle and an arrow in the review.
- `gnome-150-frame-of-saved-mp4.png`: a frame of the MP4 saved from that review, 1170x630.

Nightly 26.1231.12896:

- `gnome-150-window-on-screen.png`: a window of 700x420.
- `gnome-150-window-in-the-video.png`: a frame of the recording of that window. The right and bottom of the window are missing.
