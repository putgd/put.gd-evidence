# A side menu saved twice after scrolling back to the top

Pictures for the put.gd issue about a page's side menu breaking when a scrolling capture goes back to the top of the page. The page is put.gd's own public user guide, Install, in Firefox at 1920 × 1080.

- `live-kwin-x11-menu.png`: the left menu from two real scrolling captures on Plasma X11 with an Intel HD 530, put.gd nightly at `ed6ad951b6` with extra log lines only. Left: scrolled once from top to bottom. Right: down, back up to the top, and down again.
- `one-pass-and-back-to-top.png`: the same two ways of scrolling, replayed through the capture code at `00d5e43357` from Firefox screenshots. Left: one pass. Right: down, up, down. The menu entries are doubled and half of the page's "Back to top" button covers the article text.
