# PR #4627 (#4620): Imported .sxcu custom uploader locked state after stable upgrade

Verified on Ubuntu 26.04 (GNOME Wayland, `wayland-0`, Secret Service backend `gnome-keyring-daemon` / `org.freedesktop.secrets`) using synthetic local loopback upload targets.

- Baseline seeded on stable `26.1221.9027` (`Local Custom HTTP` imported from `.sxcu`, `Custom Foreign Ref` with user-edited reference `external/my-token`, and `Local S3 Main`, with `unlockCredentialsAtStartup: false`).
- Upgraded to PR #4627 build `27.101.13174-dev+g63796a9e60b4` (commit `63796a9e60b47dca02451ce55fcdcffe40a4b132`).
- `after-sxcu-locked.png`: immediately after updating and starting with automatic unlocking off, `Local Custom HTTP` reads **Locked in the system keychain** (matching `Local S3 Main`, with zero startup keychain read), while `Custom Foreign Ref` stays **Needs credentials** (not claimed by backfill).
- `after-sxcu-unlocked.png`: after explicit `setup.unlockCredentials` without re-entering the secret, `Local Custom HTTP` shows **Connected** with `•••••••• stored` and uploads cleanly while `Local S3 Main` remains locked.
