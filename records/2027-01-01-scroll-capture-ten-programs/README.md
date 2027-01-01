# Scrolling capture in ten desktop programs, 2027-01-01

put.gd nightly 27.101.13227 (459b37de52), screen at 1920 x 1080 and 100 %, programs maximized. GNOME programs ran on a Fedora 45 container desktop, KDE programs on a Kubuntu 26.04 one, both on Wayland. All content is made up: 260 numbered lines, or 150 numbered messages in the chat-like list. Each program got 5 captures with Auto-scroll and 2 by hand (2 or 3 notches of the wheel, then a pause of 0.9 seconds).

| Program | Right | Wrong with a warning | Wrong without a warning | Stopped early |
| --- | --- | --- | --- | --- |
| Papers, PDF at 100 % | 7 | 0 | 0 | 0 |
| Okular, PDF at 100 % | 7 | 0 | 0 | 0 |
| LibreOffice Writer | 7 | 0 | 0 | 0 |
| LibreOffice Calc | 7 | 0 | 0 | 0 |
| GNOME Text Editor | 7 | 0 | 0 | 0 |
| Kate | 7 | 0 | 0 | 0 |
| Ptyxis | 7 | 0 | 0 | 0 |
| Konsole | 7 | 0 | 0 | 0 |
| Chat-like list in an Electron window | 7 | 0 | 0 | 0 |
| KDE System Settings, Desktop Effects | 5 | 0 | 2 | 0 |

The two wrong pictures are the two made by hand in System Settings. Every row is there and readable, but torn pieces of the highlight under the pointer stay in the picture (issue #4481).

A script read the line numbers in each picture and looked for missing, doubled and shifted rows. In Papers it could read only about half of the small numbers, so those pictures were read by eye; the five Auto-scroll pictures are identical, and so are the two made by hand. Every place the script found odd was looked at and was a misread digit. In Calc, Auto-scroll pauses in the empty rows below the data instead of finding an end.

`system-settings-by-hand-and-auto.png`: the same rows of System Settings, by hand on the left, with Auto-scroll on the right.
