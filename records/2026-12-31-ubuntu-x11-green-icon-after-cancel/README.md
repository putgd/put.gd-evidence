# The tray icon stays green after an upload is cancelled on Ubuntu X11

put.gd 26.1231.12657-nightly, Ubuntu 24.04 with GNOME 46 on X11, in a lab container, December 31, 2026. The uploaded file was random made-up data. Both pictures show the right end of the top bar, enlarged four times. The tree is put.gd's holiday icon.

- `icon-25-s-after-cancel.png`: 25 seconds after an upload was cancelled at about 72%. The icon is completely green.
- `icon-as-it-should-be.png`: the same moment after another cancelled upload in the same run, where the icon went back to plain.

In 3 of 6 cancelled uploads the icon stayed green. put.gd had published the plain icon within 1.5 seconds in all six. On Ubuntu's Wayland session the icon went back to plain in 6 of 6.
