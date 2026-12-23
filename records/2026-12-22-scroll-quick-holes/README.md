# Scrolling capture: small pictures get holes when only one frame showed them

Two recorded pages, a long pull request in Chrome and in Firefox, played through the scroll tracker alone with a 1900×950 region. No desktop was involved. The tracker is nightly `943d8a9b2`. Build 9027 and nightly `cd726cd5c` give the same 60 captures.

| Page moves per frame | Captures with wrong patches, no warning |
| --- | --- |
| 500 px | 3 of 20 |
| 600 px | 15 of 20 |
| 700 px | 14 of 20 |

- `avatar.png`: one avatar on the page and in the saved picture, enlarged five times.
- `captures.txt`: a line for each capture, with the rows that differ from the page. "One screen left out" is the test for #3006: the page moves 1,200 px between two frames.
- `trace.cpp`: feeds chosen frames and prints which line of the tracker writes one pixel of the picture. For the avatar: `./trace page.raw 346 7140 6000 6600 7200`.

The recorded pages aren't in this folder.
