# Quick redact covers more email addresses under a red spelling line

Matcher check for put.gd issue #3001, December 22 and 23, 2026 (UTC).

`before-after.png` shows one made-up sheet in LibreOffice 24.2 with its spell checker on, captured from an off-screen 1920x1080 display, not from a desktop session. The black boxes are the marks for **Email addresses**, drawn onto the capture from the matcher's result. Orange outlines the 14 addresses that were readable before, whole or in part. Three still are.

- Text engine: the default one (PaddleOCR) from nightly 26.1222.9898. Both sides use the same reading of the picture.
- Before: the matcher of nightly at `1793e5947`. After: the same with the fix for #3001.
- This sheet is one of those the rule was developed on. The numbers in the pull request come from other sheets.

`sheets.py` makes the sheets, and `m.py` reads, matches and scores them. All names and addresses are made up and end in reserved names (`.example`, `.test`, `.invalid`, `example.com` and the like).
