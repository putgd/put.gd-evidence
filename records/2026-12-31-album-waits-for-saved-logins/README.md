# An album shared while put.gd still reads its saved logins (#4439, #4450)

Ubuntu 24.04 with GNOME on X11, in a lab container. The files, the server, the keyring and the login in
it are made up. put.gd was restarted while the keyring was locked, and an album of two files was shared from
its window while the desktop asked for the keyring's password.

- `1-before-album-refused.png`: built from `60904b6f40f95aab9a2ccefdbf7e7b4d02ae99a5`, which doesn't have the change.
  The album window says "initializing · put.gd is reading its saved credentials".
- `2-after-album-waits.png`: built from `a41102018231e1688d6ffd4df02c96fcaf73a59e` (pull request #4450).
  The album shows "Waiting to upload…" and can be cancelled.
