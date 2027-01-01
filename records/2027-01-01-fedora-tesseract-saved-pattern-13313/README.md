# Quick redact with Tesseract misses a saved pattern on Fedora (#2825)

put.gd 27.101.13313-nightly (commit 5459cf11ada979489b7df16683bc33cd41170c0a), RPM, Fedora 44 with GNOME in a lab container, 2027-01-01. All text is made up.

`fedora44-saved-words-with-tesseract.png` is the picture Quick redact saved with Tesseract. Black marks are put.gd's. `node17.corp.invalid` matches a saved pattern and is still readable, because Tesseract read it as `nodei7.corp.invalid`. In `cd /home/…` the account name is covered, and `/home/` in front of it is not. The gray box was added by the test to hide the container's account name.

The check `text.redact_own` failed this way in 2 of 2 runs on Fedora 44 and 2 of 2 on Fedora 45 (Budgie). 26.1221.9027, the current stable, failed the same way in 2 of 2 runs on each.
