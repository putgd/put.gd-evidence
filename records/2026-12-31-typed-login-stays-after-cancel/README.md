# A typed login stays after the keyring's question is cancelled

Ubuntu 26.04 GNOME (Wayland) in a lab container with the desktop's own keyring service, WebDAV destination on a local test server, December 31, 2026 (UTC). Issue [#4370](https://github.com/putgd/put.gd-desktop/issues/4370), pull request [#4371](https://github.com/putgd/put.gd-desktop/pull/4371). Everything in the pictures is made up.

Before: package of `beed7bb807` (#4369, without this change). After: package of `b65dbc0dff`, #4369 and #4371 (`459b480409`) merged for this check only.

- `before-login-gone.png`: no keyring, the question was cancelled. User and Password are empty.
- `after-login-kept.png`: the same with the change. User and the masked Password are still there, and Stored login says "None stored".
- `after-session-only.png`: another login was typed, the question of a locked keyring was cancelled, "This session only" was chosen and "Use for this session" pressed, without typing anything again. The upload with that login finished.

In the after run each of the six saves to the keychain asked once. The four cancelled ones left nothing in the keyring, and the two answered ones stored the login there. put.gd's configuration, state, data, cache and log files never held a typed password. The check itself ended as "couldn't run", because it had stopped the container's keyring service on purpose and its own cleanup then refused to go on; everything above was recorded before that.
