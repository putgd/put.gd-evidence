# Uploads chosen while put.gd still reads its saved logins (#4439, #4442)

Ubuntu 24.04 with GNOME on X11, in a lab container. The files, the server, the keyring and the login in
it are made up. put.gd was restarted while the keyring was locked, two files were sent to it at once, and
the desktop then asked for the keyring's password.

- `1-before-nothing-waits.png`: built from `8c40cbfcc08d980a4c1f3e4a3df816bf94e07390`, which doesn't have the change.
  put.gd refused the files, and History is empty.
- `2-after-two-uploads-wait.png`: built from `60904b6f40f95aab9a2ccefdbf7e7b4d02ae99a5` (pull request #4442).
  Two uploads show "Waiting to upload…" and can be cancelled.
