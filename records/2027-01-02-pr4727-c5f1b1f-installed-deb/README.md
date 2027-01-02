# Installed Ubuntu 26.04 `.deb` Verification for PR #4727 (Head `c5f1b1f7d6`)

- **Pull request:** `putgd/put.gd-desktop#4727` (`Fixes #4677`)
- **Exact commit:** `c5f1b1f7d6113dc27e8f9d1c48187dd90b0f8ac5`
- **Installed package:** `putgd 27.102.13372~dev+gc5f1b1f7d611` (`putgd-cli 27.102.13372-dev+gc5f1b1f7d611`) from CI `package_only=ubuntu26.04` run `53230936511`
- **Environments:** Disposable **Kubuntu 26.04 Plasma Wayland** and **Ubuntu 26.04 GNOME Wayland** lab containers (synthetic content and local mock HTTP server only; launched via `/usr/share/applications/putgd.desktop`)

## Verified Checks (all 8 passed on both desktops)

1. Single uploaded row: `Ctrl+C` copied the upload URL (`http://127.0.0.1:<port>/files/item-1.png`).
2. Mixed selection (1 uploaded + 1 local-only): `Ctrl+C` copied the upload URL.
3. Two local-only rows: `Ctrl+C` showed `"2 selected items have no link"` and kept the existing clipboard text (`"keep-existing-clipboard"`).
4. Single local-only image row: `Ctrl+C` copied the image and `Ctrl+V` pasted the `420x240` PNG image into a separate Qt window.
5. Search field: `Ctrl+C` copied the selected search text (`"search-copy-check"`).
6. Details pane link field: `Ctrl+C` copied the selected substring (`"http://127.0"`), not the full row URL.
7. Single failed upload row (no link, no local copy): `Ctrl+C` showed `"1 selected item has no link"` and kept the existing clipboard text (`"keep-single-clipboard"`).
8. `Ctrl+Insert` on a single uploaded row: copied the upload URL (`QKeySequence::Copy`).

## Screenshots

- `kubuntu-after-4727-ctrl-c-image.png`: Kubuntu 26.04 Plasma Wayland — pressing `Ctrl+C` on a local History image pastes the `420x240` PNG into another window.
- `kubuntu-after-4727-multi-local-notice.png`: Kubuntu 26.04 Plasma Wayland — pressing `Ctrl+C` with two local-only rows selected shows `"2 selected items have no link"`.
- `kubuntu-after-4727-single-no-link.png`: Kubuntu 26.04 Plasma Wayland — pressing `Ctrl+C` on a single failed upload row with no local copy shows `"1 selected item has no link"`.
- `ubuntu-after-4727-ctrl-c-image.png`: Ubuntu 26.04 GNOME Wayland — pressing `Ctrl+C` on a local History image pastes the `420x240` PNG into another window.
- `ubuntu-after-4727-multi-local-notice.png`: Ubuntu 26.04 GNOME Wayland — pressing `Ctrl+C` with two local-only rows selected shows `"2 selected items have no link"`.
- `ubuntu-after-4727-single-no-link.png`: Ubuntu 26.04 GNOME Wayland — pressing `Ctrl+C` on a single failed upload row with no local copy shows `"1 selected item has no link"`.
