# One click on Save is enough right after an edit

put.gd-desktop pull request #4360, issue #4359. Recorded on 2026-12-30 in a Kubuntu 26.04 (KDE, Wayland) lab container with the package built from `0f67e763b03445673d5d4ebfd603d90a1ec605f0`. Made-up destinations and logins on local test servers.

- `sftp-stored.png`: Folder on server was changed, then "Use for this session" was clicked once. The folder and the login are both saved. 7 of 7 clicks worked, 0.33 to 2.03 seconds after the last letter. Without the fix 15 of 15 were lost.
- `folder-not-valid.png`: the folder typed isn't valid. Nothing is stored, the password is still there and the reason shows beside the button.
- `save-failed.png`: the settings file couldn't be written. Nothing is stored, the password is still there and the reason shows beside the button and below the page.
- `webdav-keychain.png`: WebDAV, Link address was changed, then "Save to keychain" was clicked once. The desktop asks for a password for its new keyring. The run stopped there, so storing in the keyring was not completed.

WebDAV, "Use for this session" after a change of the link address: 5 of 5 clicks worked. Without the fix 5 of 5 were lost.
