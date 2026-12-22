# The notice after an upload with a locked S3 login (Aurora, KDE Plasma on Wayland)

put.gd v26.1222.9554 (AppImage) on Aurora, KDE Plasma on Wayland, 2026-12-22 09:31Z.

An S3 destination on a test server on the same computer had its login saved in the keychain. "Unlock saved credentials when put.gd starts" was switched off and put.gd was started again, so the login was locked. Then a file was uploaded.

- `notice.png`: the lower right part of the screen after the upload failed. The notice says that the destination needs to be set up again. Unlocking the saved login is enough: in the same run, with the switch on, the same destination and login uploaded a file after a new start.
