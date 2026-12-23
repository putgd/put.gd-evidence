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
- `recordings.txt`: real recordings played through nightly's tracker and the changed one, 102 runs. "every 1" is as recorded (96 of 213), "every 3" takes every third frame (6 of them). A cell is one row high and 8 pixels wide. "cells 0" means the two images are the same.
- `hacker-news.png`: one of the changed places, from `firefox_hnthread_burst`.

The recordings aren't in this folder.
