# Cancel ends the question for a new keyring

Ubuntu 26.04 GNOME (Wayland) in a lab container with the desktop's own keyring service, WebDAV destination, December 31, 2026 (UTC). Issue [#4368](https://github.com/putgd/put.gd-desktop/issues/4368), pull request [#4369](https://github.com/putgd/put.gd-desktop/pull/4369). Everything in the pictures is made up.

"Save to keychain" was pressed once per row and each question got the answer in the first column.

| Case | Before, `0b616fdc96` | After, `beed7bb807` |
| --- | --- | --- |
| No keyring, its service not running, Cancel | 2 questions, "Couldn't access the system keychain. Unlock it, or use credentials for this session." | 1 question, "Keychain save cancelled. Try again to store the credentials." |
| No keyring, answered | 1 question, login in the keyring | 1 question, login in the keyring |
| Locked keyring, Cancel | 1 question, "Keychain save cancelled…" | 1 question, "Keychain save cancelled…" |
| Locked keyring, answered | 1 question, login in the keyring | 1 question, login in the keyring |

The check itself ended as "couldn't run" both times: after these saves it failed while it put the container's keyrings back. The saves and pictures were recorded before that. A first save, meant as "no keyring", found a keyring that was still loaded and stored without a question, so it is left out.

- `before-second-question.png`: before, the question is back after the first Cancel
- `before-afterwards.png`: before, after the second Cancel
- `after-first-cancel.png`: after, right after the first Cancel
