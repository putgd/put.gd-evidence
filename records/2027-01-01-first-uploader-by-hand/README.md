# A custom uploader added by hand on a new install was never called locked

For https://github.com/putgd/put.gd-desktop/pull/4658. put.gd 27.101.13239-nightly, which is before that fix, in disposable lab containers on January 1, 2027. All content is made up; the address ends in `.test` and was never contacted.

In every picture put.gd started without any settings and with all defaults, and a custom uploader was added through the Destinations page as the first destination. It says "Needs credentials" and offers "Add credentials…", which is right.

- `ubuntu-header-first.png`, `kubuntu-header-first.png`: the secret header was added before the address was typed. Its value was left empty.
- `ubuntu-imported.png`, `kubuntu-imported.png`: a made-up ShareX uploader was pasted into Import. Its key was not stored.

Ubuntu is 26.04 with GNOME on Wayland, Kubuntu is 26.04 with Plasma on Wayland.

The records `2027-01-01-first-uploader-not-locked` and `2027-01-01-first-uploader-not-locked-default-settings` show the wrong text. There the whole uploader was saved at once with `putgd-cli`, not by hand.
