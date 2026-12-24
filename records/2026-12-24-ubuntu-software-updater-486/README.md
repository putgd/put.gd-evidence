# Ubuntu Software Updater (`update-manager`) for Open software updates (#486)

Live before/after verification of PR #3918 (head `706f78e1f0b0cfa108153d0820d9497cb6790fa2`) on stock Ubuntu 26.04.1 LTS (GNOME on Wayland, `XDG_CURRENT_DESKTOP=ubuntu:GNOME`).

## Environment

- **Guest:** fresh disposable Ubuntu 26.04.1 LTS GNOME Wayland overlays (`gnome-provisioned-20261016-trimmed-20261113`), retired after evidence export.
- **Installed updaters:** `/usr/bin/update-manager` present; `gnome-software`, `plasma-discover` and `mintupdate` not installed.
- **Repository:** `/etc/apt/sources.list.d/putgd.sources` enabled (`nightly` suite).
- **Update feed:** loopback test feed advertising a newer nightly (`26.1225.99999-nightly`).

## Results

- **Before (`26.1224.11448-nightly` DEB):** `update.check` reported `action.kind: "software-updates"` and `action.updater: null`. **Settings → General → Updates** showed **Release notes** and **Or in a terminal** (`sudo apt update && sudo apt upgrade`), with no **Open software updates** button (`before-nightly-26.1224.11448.png`).
- **After (CI `planned_nightly` DEB `26.1224.11479-nightly`, head `706f78e1f0b0cfa108153d0820d9497cb6790fa2`):** `update.check` reported `action.updater` `{id: "update-manager", name: "Software Updater", program: "/usr/bin/update-manager", arguments: []}`. **Settings → General → Updates** showed the **Open software updates** button beside **Release notes** (`after-ci-settings.png`).
- **Real click:** Clicking **Open software updates** launched `/usr/bin/update-manager` within one second, and Software Updater opened and listed pending updates with **Details of updates** expanded (`after-ci-software-updater.png`). No updates were installed.
