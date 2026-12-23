# Quick redact covers more email addresses under a red spelling line

Matcher check for put.gd issue #3001, December 22 and 23, 2026 (UTC).

`before-after.png` shows one made-up sheet in LibreOffice 24.2 with its spell checker on, captured from an off-screen 1920x1080 display, not from a desktop session. The black boxes are the marks for **Email addresses**, drawn onto the capture from the matcher's result. Orange outlines the 14 addresses that were readable before, whole or in part. Three still are.

- Text engine: the default one (PaddleOCR) from nightly 26.1222.9898. Both sides use the same reading of the picture.
- Before: the matcher of nightly at `1793e5947`. After: the same with the fix for #3001.
- This sheet is one of those the rule was developed on. The numbers in the pull request come from other sheets.

## On a real desktop

`mint-before-after.png` shows the saved copies from the real Linux Mint 22.3 desktop (Cinnamon, X11) of a lab machine on December 23, 01:48Z to 01:50Z. LibreOffice 24.2 had one made-up sheet open with its spell checker on. put.gd opened the desktop in its editor, Quick redact marked **Email addresses**, and the edited picture was saved. Orange outlines the addresses that are still readable in the saved copy, whole or in part.

- Before: nightly 26.1222.9898. After: the package 26.1223.9962 of commit `42ff12992`, whose app code is that of the pull request's head `bd9e770da` (the last commit only adds test rows). Both ran unpacked from private folders with the default engine.
- Two sheets, 116 addresses: 31 mostly readable before, 16 after. The outlined ones that remain have a domain too garbled to compare, are read in pieces, or have their `@` misread.

`look.py` did that run, and `rescore.py` counts the readable addresses. LibreOffice reported the cells 27 pixels too high on this desktop, so `rescore.py` moves them onto the gridlines of the picture first.

## Tools

`sheets.py` makes the sheets off screen, and `m.py` reads, matches and scores them. Half of the sheets counted in the pull request use a second list of names, made-up hosts and common endings such as `.com` and `.de`, which is not published here. All names and addresses in this record are made up and end in reserved names (`.example`, `.test`, `.invalid`, `example.com` and the like).
