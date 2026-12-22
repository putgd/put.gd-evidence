# Quick redact doesn't say when it stopped before the end of the picture

`quick-redact-stopped-early.png` is the image editor of the published 26.1221.9027 on Debian 13 (on a virtual X screen) after Quick redact on a 6000×4000 picture of dense made-up text, with Tesseract. Text recognition stopped at its time limit and so did the matching. The app's own answer for the run had `"unfinished": true`, and `editor.inspect` had `"truncated": true`. The panel says only "No matches found. Check the image manually."
