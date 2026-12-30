# The tray menu on Cinnamon shows a new row the first time it opens

For issue putgd/put.gd-desktop#4305. Linux Mint 22.3, Cinnamon 6.6.9, X11, in a lab container with made-up settings.

Both pictures show the first time the menu is opened after "Test upload and link" passed for a new destination. The test was started with `putgd-cli`. It makes "Capture region (encrypted)" available.

- `before-menu.png`: nightly 26.1230.12486. "Capture region (encrypted)" is missing from "Other captures".
- `after-menu.png`: build of commit 7f706e7d13c819294e115d6cd84657d39124d001. The row is there.
