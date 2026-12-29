# Nightly checks for v26.1229.12248-nightly

Build a87cc39f6cc1e9a9e757bcbebb2649629afc9f86
Driver 02eb33be4cab56e5622460b1324613cc3fd69b98

The lab ran these checks in Kubernetes desktop containers.

Release: **v26.1229.12248-nightly** · 2026-12-29T12:30:34Z

### Kubernetes desktop checks

| Desktop | Idle memory | Region | Window / desktop | Recording → upload | Edit → upload | Link → browser | History delete | Auto-copy | Upload clipboard | Copy image | Survives exit | Right-click upload | Window recording | Tray menu | Copy text / redact |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ubuntu (ubuntu26.04) | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🔴 | 🟢 |
| kubuntu (ubuntu26.04) | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🔴 | 🟢 |
| mint (ubuntu24.04) | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🔴 | 🟢 |
| gnome44 (fedora44) | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🔴 | 🟢 |
| budgie (fedora45) | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🔴 | 🟢 |
| aurora (appimage) | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🔴 | 🟢 |
| omarchy (appimage) | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🔴 | 🟢 |
| nixos-hyprland (appimage) | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🔴 | 🟢 |

#### Two-minute monitor recording under load

- 🟢 kubuntu (appimage)
- 🟢 aurora (appimage)

#### Live destination tests on Mint

- 🟢 S3
- 🟢 R2
- 🟢 Proton Drive
- 🟢 Google Drive
- 🟢 Dropbox
- 🟢 Imgur (anonymous)

🟢 Passed · 🔴 Failed · ⚪ Not verified · ➖ Unsupported

The recording checks use virtual displays. Provider checks use synthetic files.

Retried on a fresh desktop: ubuntu (ubuntu26.04), kubuntu (ubuntu26.04), mint (ubuntu24.04), gnome44 (fedora44), budgie (fedora45), aurora (appimage), omarchy (appimage), nixos-hyprland (appimage).

- ubuntu (ubuntu26.04) · Tray menu · 🔴 → 🔴
- kubuntu (ubuntu26.04) · Tray menu · 🔴 → 🔴
- mint (ubuntu24.04) · Tray menu · 🔴 → 🔴
- gnome44 (fedora44) · Tray menu · 🔴 → 🔴
- budgie (fedora45) · Tray menu · 🔴 → 🔴
- aurora (appimage) · Window recording · 🔴 → 🟢
- aurora (appimage) · Tray menu · 🔴 → 🔴
- omarchy (appimage) · Tray menu · 🔴 → 🔴
- nixos-hyprland (appimage) · Tray menu · 🔴 → 🔴

### Screenshots from passing checks

#### fedora-gnome-wayland · Copy text / redact

![fedora-gnome-wayland · Copy text / redact](gnome44-copy_text.webp)

#### kubuntu-kde-wayland · Window recording

![kubuntu-kde-wayland · Window recording](kubuntu-window_recording.webp)

#### mint-cinnamon-x11 · Edit → upload

![mint-cinnamon-x11 · Edit → upload](mint-edit_upload.webp)
