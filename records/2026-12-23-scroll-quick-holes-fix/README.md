# Scrolling capture: small pictures seen in one frame only come out whole

Checks for putgd/put.gd-desktop#3227 at `cf26837b2`. Frames played through the scroll tracker, no desktop involved.

The page of #3177, a long pull request with a 1900×950 region, 10 captures for each browser and step:

| Page moves per frame | Right, change switched off | Right, with the change |
| --- | --- | --- |
| 500 px | 17 of 20 | 20 of 20 |
| 600 px | 5 of 20 | 20 of 20 |
| 700 px | 6 of 20 | 20 of 20 |

The last 24 pixels of each row aren't compared: the saved Chrome page has pieces of its own scroll bar there.

- `captures-chrome.txt`, `captures-firefox.txt`: a line for each capture with the change. `captures-switched-off.txt`: the same without it.
- `recordings.txt`: all 213 real recordings played through nightly's tracker and the changed one. "every 1" is as recorded, "every 3" takes every third frame (6 of them). A cell is one row high and 8 pixels wide. "cells 0" means the two images are the same. 201 of the 213 are.
- `hacker-news.png`, `stack-overflow.png`: two of the changed places, from `firefox_hnthread_burst` and `firefox_stackoverflow_burst`.

The recordings aren't in this folder.
