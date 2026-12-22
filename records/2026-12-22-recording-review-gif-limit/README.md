# Recording review: the GIF length warning is missing or hidden

26.1222.9658-nightly (rpm), Fedora 44 GNOME Wayland in a virtual machine, test pattern only. The limit for GIF and WebP was set to 4 s for the test (60 s unless changed).

- `no-warning.png`: a clip of 7.8 s, nothing edited, GIF chosen: no warning in the review window.
- `warning-hidden.png`: a cut made, a copy saved as WebM, then GIF chosen for a clip of 6.8 s: the window shows only "Earlier copy saved". `recording.review` with `inspect` lists the warning at that moment.
