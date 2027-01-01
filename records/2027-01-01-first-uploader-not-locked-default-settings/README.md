# The first custom uploader on a new install is no longer called locked, with default settings

For https://github.com/putgd/put.gd-desktop/pull/4658. Ubuntu 26.04 GNOME on Wayland, in a disposable lab container, January 1, 2027. All content is made up; the address ends in `.test` and was never contacted.

Steps in both pictures: start put.gd without any settings, wait ten seconds, and save a custom uploader with a secret header as the first destination without typing its value. All other settings are the defaults.

- `before-new-uploader-called-locked.png`: 27.101.13239-nightly. It says "Locked in the system keychain", though nothing was ever saved, and "Add credentials…" is missing.
- `after-new-uploader-needs-credentials.png`: the pull request's build, commit `f8c1aa01a0ef63b36d83ce77b97b397fb4f9f6bd`. It says "Needs credentials" and offers "Add credentials…".

An earlier record, `2027-01-01-first-uploader-not-locked`, shows the same with unlocking at startup turned off.
