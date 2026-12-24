# Unlocking locked oo7 keyring after automatic login (#3969)

Before and after screenshots verifying PR #3975 (commit `911d62dca5a933da05b283f480fc3d383e988f0f`) on Fedora 45 Budgie (`oo7-daemon`) and Ubuntu 26.04 (`gnome-keyring` 50.0), using synthetic test S3 credentials on an isolated local fixture server.

## Files

- `budgie-before-unlock.png`: Fedora 45 Budgie (`oo7-daemon-0.7.0~beta^1.e91b98a-1.fc45`, put.gd `v26.1224.11668-nightly`). Pressing **Unlock saved credentials** after automatic login opens no password window and displays `"Couldn't find saved credentials. Unlock the system keychain..."`.
- `budgie-after-prompt.png`: Fedora 45 Budgie (`oo7-daemon-0.7.0~beta^1.e91b98a-1.fc45`, PR #3975 RPM). Pressing **Unlock saved credentials** opens the desktop's **Unlock Keyring** password prompt.
- `budgie-after-wrong-password.png`: Wrong password in **Unlock Keyring** reports `"The unlock password was incorrect"` inside the prompt.
- `budgie-after-cancel.png`: Pressing **Cancel** ends without hanging, keeps **Unlock saved credentials** usable, and displays `"Couldn't access the system keychain. Unlock it, or use credentials for this session."`.
- `budgie-after-unlocked.png`: Entering the right password immediately unlocks the keyring, loads the saved key without a second press (`Saved credentials unlocked.`, `Default · Connected`), and completes the upload (`UPLOAD completed`).
- `budgie-oo7-0.7.3-prompt.png`: Fedora 45 Budgie upgraded to Fedora 45 updates (`oo7-daemon-0.7.3-4.fc45`, `pam_oo7-0.7.3-4.fc45`). After automatic login with PR #3975, the **Unlock Keyring** prompt opens automatically on startup.
- `ubuntu-gnome-keyring-prompt.png`: Ubuntu 26.04 (`gnome-keyring` 50.0, PR #3975 DEB). Pressing **Unlock saved credentials** opens exactly one GNOME Keyring password prompt (no duplicate prompt on Cancel or Unlock).
- `ubuntu-gnome-keyring-unlocked.png`: Ubuntu 26.04 after unlocking — saved credentials load immediately on the first press.
