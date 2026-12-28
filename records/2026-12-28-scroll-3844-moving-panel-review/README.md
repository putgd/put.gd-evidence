# Warning about a moving panel in a scrolling capture

For putgd/put.gd-desktop#3844. Private native DEB builds ran in disposable Kubuntu Plasma Wayland containers at 100% scale. Chrome 159.0.8154.112 showed a synthetic article, a fixed 30 fps canvas and a fixed chat with a new message every 400 ms. An independent mouse turned the wheel 24 times, advancing the article 90 pixels each time during manual capture.

- before.png and before-history.png show 26.1228.11887-dev+g40683701aac4 (40683701aac405469c852d80bad1fa7b69ef1c19). Torn waves and a sliver of a badge appear below the panels. History has no warning.
- after.png and after-history.png show 26.1228.11889-dev+g5a5f9de5c276 (5a5f9de5c276f8aba936dc9dc7c509f08609ec58). The image can still contain fragments. History asks you to check it against the page.

Both full selections were 1888 × 911 and saved at 1888 × 3071. Both article-only controls saved the same 1140 × 3071 image without a warning. The History pictures show the top of the window.
