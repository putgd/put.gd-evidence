# A refused Nextcloud, WebDAV or SFTP login no longer leaves the destination Connected

Issue putgd/put.gd-desktop#4304, pull request putgd/put.gd-desktop#4322. Recorded 2026-12-30 in Ubuntu 26.04 GNOME Wayland containers.

The servers ran inside the container, and the account, logins and uploaded text files are made up. A Test and an upload worked first. Then the servers refused the login and one more file was uploaded to each destination.

| Picture | Build | What it shows |
| --- | --- | --- |
| `before-login-works-connected.png` | 26.1230.12486-nightly | The three destinations are Connected while the login works. |
| `before-login-refused-connected.png` | 26.1230.12486-nightly | They still say Connected after an upload to each failed because the login was refused. |
| `after-login-refused-needs-testing.png` | 26.1230.12509-dev, commit `1ec170308f31675861d9e549ed7da8a2b8b2eb84` | After the same failed uploads, they say Needs testing. |

| Step | How the uploads ended | Before | After |
| --- | --- | --- | --- |
| Login works | uploaded | passed | passed |
| Login refused | `webdav_auth_failed` (Nextcloud, WebDAV), `ssh_auth_failed` (SFTP) | passed | failed |
| Login works again | uploaded | passed | passed |
| Server is off | `webdav_unreachable` (Nextcloud, WebDAV), `ssh_connection_refused` (SFTP) | passed | passed |

put.gd uses an SFTP connection again for 50 seconds after an upload, so the refused SFTP upload was made after that time. In the run after the change, the upload to the SFTP server while it was off came before the refused one, not at the end.
