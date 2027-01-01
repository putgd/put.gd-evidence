# Scrolling captures in ten programs at 125% and 150%, and of GitHub's front page

2027-01-01, nightly 27.101.13227, container desktops on Wayland: Fedora 45 GNOME (Papers, Writer, Calc, Text Editor, Ptyxis, an Electron chat), Kubuntu 26.04 Plasma (Okular, Kate, Konsole, System Settings) and Omarchy (Firefox). All documents are made up. At each display scale there were five captures with Auto-scroll and two by hand. Line numbers were read by machine; every picture that was flagged, and a sample of the others, was looked at by eye.

"Right" means that every line of the page is in the picture once. "Stopped early" always came with a warning.

| Program | 125%: right | 125%: not right | 150%: right | 150%: not right |
| --- | --- | --- | --- | --- |
| Papers | 7 | | 7 | |
| Writer | 7 | | 7 | |
| Calc | 2 | 5 stopped early | 7 | |
| Text Editor | 7 | | 7 | |
| Ptyxis | 7 | | 7 | |
| Electron chat | 7 | | 7 | |
| Okular | 7 | | 7 | |
| Kate | 7 | | 7 | |
| Konsole | 2 | 5 wrong without a warning | 7 | |
| System Settings, Desktop Effects | 0 | 7 stopped early | 3 | 4 stopped early |
| Total | 53 of 70 | | 66 of 70 | |

A document with pictures and tables (11 pages, 260 numbered lines), seven captures each:

| Program | 100% | 125% | 150% |
| --- | --- | --- | --- |
| Papers | 7 right | 7 right | 7 right |
| Writer | 7 right | 7 right | 7 right |
| Okular | 7 right | 7 right | 6 right, 1 wrong with a warning |

Small things in pictures counted as right: by hand in Writer at 125% and 150%, in Calc at 125% and in Okular (pictures, 150%) put.gd warns that it lost the page in the empty part at the end, although every line is there. With Auto-scroll in Okular (pictures, 150%) it says that it stopped at a blank part. That empty part comes out shorter than on the screen. In Okular by hand a few lines miss one row of pixels. One Text Editor capture had a warning it did not need.

Calc at 125% depends on the selected area. With all columns of the window, five captures with Auto-scroll and one by hand stopped at row 44. With only the filled columns, five with Auto-scroll stopped there and one by hand was complete.

GitHub's front page (a public repository, real page in Firefox): 60 captures from the top and 20 about a second after a reload. 79 hold the whole page. One is about 190 rows short, with a warning. In 59 of the 60 from the top, the thin frame line beside the README is missing for about half of the page, without a warning.

Not covered: real screens and graphics cards, other programs, 175% and 200%, and touchpads. Most runs were started again after a network failure in the lab. System Settings was run twice, because the first test ended captures before put.gd had finished looking for the page; the table has the second run. In the first one, a capture at 150% that was ended while put.gd had lost the page was saved without a warning.

- `calc-125-auto-scroll-saved-picture.png`: what Auto-scroll saved.
- `calc-125-auto-scroll-screen-when-it-stopped.png`: the sheet on the screen at that moment. It had moved on.
- `calc-125-by-hand-complete.png`: the same sheet, scrolled by hand.
- `konsole-125-auto-scroll-and-by-hand.png`: left Auto-scroll, line 0053 without its first digits; right by hand.
- `okular-150-by-hand-smeared-table.png`: the one wrong picture of the document with tables.
- `system-settings-whole-and-stopped-early.png`: left the whole list at 150%, middle a capture at 150% that stopped at the first screen, right one at 125%.
- `github-frame-line-missing-and-present.png`: the margin beside the README, enlarged and brightened. Left from the top of the page, right after a reload.
