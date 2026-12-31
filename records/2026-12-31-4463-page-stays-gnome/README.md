# Destinations: the page stays put while Save or Test runs (GNOME)

put.gd-desktop issue 4460, pull request 4463. Fedora 45, GNOME on Wayland, in a lab container, with real mouse clicks. Made-up destinations and keys. Uploads went only to a made-up server inside the same container. Addresses and the bucket name are covered.

Before: 26.1231.12790-nightly. After: a package built from nightly ea86fa05ff plus the change to `src/ui/SettingsWindow.cpp` that the pull request has.

- `gnome-save.png`: after a click on Save to keychain. Before, the page jumped up and the button is out of view. With the fix it stays.
- `gnome-test.png`: Test upload and link. Before, the page jumped to the top. With the fix it stays while the test runs and after a test that fails.
