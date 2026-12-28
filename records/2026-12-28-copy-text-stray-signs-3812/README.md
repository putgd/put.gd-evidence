# Copy text: stray signs in a made-up terminal, before and after

Pull request putgd/put.gd-desktop#4076, issue #3812, 2026-12-28.

- Before: nightly `cbb2cc8b7e6776cc418895b3fdf23306ced6eec8`. After: `235857f608c8b14f620f74d3b296cb4bfdb8ea83`.
- Ubuntu 26.04 packages in a Kubuntu (Plasma, Wayland) container. Copy text was started with its shortcut and a drag over the text, with the default engine.
- Left: the terminal as it was on screen, all content made up. Right: the text put.gd copied, shown in the same terminal.
- Red: an accent or sign that was not on the screen. Orange: any other misread, which this change does not touch.

| Pictures | Font | What to see |
| --- | --- | --- |
| `before-uuid.png`, `after-uuid.png` | Noto Sans Mono 11 | `9dø` in the first UUID becomes `9d0` |
| `before-path.png`, `after-path.png` | Noto Mono 10 | `~/work/×lib` becomes `~/work/xlib` |

On 33 terminal pages (six fonts, 9 to 13 points, two sessions) the copied text had 52 stray accents and signs before and 35 after. No other character differs between the two tries. In 32 short commands, each alone on the screen, 4 stray signs were there before and after.
