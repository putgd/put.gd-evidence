# Live captures with fast scrollbar drags on Kubuntu

The scrollbar test (Plasma Wayland, Firefox, area of 1000x720, page of 4,000 px) on 2026-12-22, 18:20 to 18:52 UTC. Nightly 26.1222.9760 (`5719eed23`) and a package with #3074, #3092 and #3093 (`6fe214ff6`) took turns. The test compares every saved picture with the page.

| Start (UTC) | Build | Picture | Frames that waited as half drawn |
| --- | --- | --- | --- |
| 18:19 | nightly | right | |
| 18:21 | three fixes | right | 1 |
| 18:23 | three fixes | right | 2 |
| 18:25 | nightly | right | |
| 18:27 | nightly | right | |
| 18:29 | three fixes | right | 1 |
| 18:30 | three fixes | right | 0 |
| 18:32 | nightly | right | |
| 18:33 | nightly | right | |
| 18:35 | three fixes | none: the test's own wheel stopped reaching Firefox on the way back up, and the test gave up. put.gd's bar showed the whole 4,000 px by then | |
| 18:38 | three fixes | right | 3 |
| 18:40 | nightly | right | |
| 18:43 | nightly | right | |
| 18:44 | three fixes | right | 3 |
| 18:46 | three fixes | right | 0 |
| 18:48 | nightly | right | |
| 18:50 | nightly | right | |

Nightly: 9 of 9 right. The three fixes: 7 of 7 right, one run without a result.

The 16 captures were also rebuilt from their logs, as in the README, and played through nightly's tracker and the new one. Both give 16 exact pictures. Of the ten frames that waited live, six could be rebuilt; nightly's tracker leaves those six out as well, for other reasons (`no_match`). So the fault of #3037 did not come up in this session, and the captures show only that the wait does no harm.
