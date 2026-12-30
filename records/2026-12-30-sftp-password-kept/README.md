# SFTP password typed right after the user name (put.gd-desktop #4337, #4338)

Both pictures are from put.gd in a Kubuntu 26.04 container desktop (KDE Plasma on Wayland), with made-up data and a throwaway SFTP server on the same machine. In both, a script typed the user name `carla`, clicked Password and typed 20 letters straight away.

- `before-password-empty.png`: nightly 26.1230.12518. The Password field is empty and has lost the keyboard.
- `after-password-kept.png`: the package CI built from `df3af8733e1563325e5b260e5e83b4286d01b5a3`. All 20 letters are there and the field still has the keyboard.
