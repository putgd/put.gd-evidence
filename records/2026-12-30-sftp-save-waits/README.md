# SFTP: Save clicked while put.gd looks up the connection (put.gd-desktop #4337, #4338)

- `after-save-waits.png`: put.gd in a Kubuntu 26.04 container desktop (KDE Plasma on Wayland), the package CI built from `df3af8733e1563325e5b260e5e83b4286d01b5a3`, with made-up data and a throwaway SFTP server on the same machine. "Use for this session" was clicked about 4 seconds into a lookup slowed down to 13 seconds. The password is still there, and put.gd stored it when the lookup ended.
