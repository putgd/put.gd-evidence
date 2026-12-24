# Live scrolling capture before/after for #3862 (PR #3936)

Side-by-side crops of live Plasma Wayland scrolling captures comparing nightly `26.1224.11448` (left) against PR #3936 head `3ae9f430a37e7ea943a284105d2b666934890402` (right):

- `feed-below-column.png` — made-up feed page (`y=1200..2600`), empty space below the sticky right side column (`42` stray horizontal card-border lines before, `0` after).
- `feed-top-column.png` — made-up feed page (`y=0..1020`), sticky right side column preserved intact once at the top with all card borders and rounded corners whole.
- `mdn-below-column.png` — public MDN CSS `position` documentation page (`y=1200..2600`), empty space below the sticky right table of contents (`97` stray thin lines across body before, `0` after).
- `devto-below-column.png` — public `dev.to` page (`y=3230..4630`), empty space below the sticky right column (`21` stray thin rules before, `0` after).
