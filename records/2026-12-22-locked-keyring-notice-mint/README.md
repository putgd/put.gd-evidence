# The notice after an upload with a locked keyring (Mint, X11)

put.gd v26.1222.9554 (.deb) in a Linux Mint 22.3 test machine, Cinnamon on X11, 2026-12-22 10:53Z.

The desktop's keyring was locked. The desktop was captured with its hotkey and set to upload to a made-up Proton Drive destination, without any account.

- `notice.png`: the upper right part of the screen after the upload failed. The notice says that put.gd couldn't read the saved credentials from the keyring. It doesn't say that the keyring is locked, or that unlocking it helps.

put.gd's own reply for the same upload began: "Your system keychain is locked, so put.gd can't read the saved Proton session. Unlock the keychain and try again."
