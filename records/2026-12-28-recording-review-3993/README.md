# Review after stopping a 45-minute synthetic recording

Proof for putgd/put.gd-desktop#3993 and PR #4060. The native Ubuntu 26.04 build is `26.1228.11893-dev+g34d0005e4863` from `34d0005e48638d55bbaa5c66673243192e3cee63`.

The recording ran in a 1920×1080 KDE Plasma X11 session in the Kubernetes lab. The desktop renderer was llvmpipe, and GStreamer used VA-API H.264 encoding with AAC system audio.

`review-45-minute-recording.png` shows the first preview frame and all 15 visible filmstrip tiles for the 45:06 synthetic recording after the Stop button opened Review. Diagnostic retention was off. The recorded scene is a generated color pattern.
