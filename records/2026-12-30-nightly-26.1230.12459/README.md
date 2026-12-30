# Nightly checks for v26.1230.12459-nightly

Build 38e5c973426f61f91d28e3180ddcad5b730b85ac
Driver c775fe9b9dc8553cbc8fa35bb83fa92b1b681211

The lab ran these checks in Kubernetes desktop containers.

Release: **v26.1230.12459-nightly** · 2026-12-30T12:30:20Z

### Kubernetes desktop checks

| Desktop | Idle memory | Region | Window / desktop | Recording → upload | Edit → upload | Link → browser | History delete | Auto-copy | Upload clipboard | Copy image | Survives exit | Right-click upload | Window recording | Tray menu | Copy text / redact |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ubuntu (ubuntu26.04) | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 |
| kubuntu (ubuntu26.04) | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 |
| mint (ubuntu24.04) | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 |
| gnome44 (fedora44) | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 |
| budgie (fedora45) | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 |
| aurora (appimage) | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 |
| omarchy (appimage) | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🔴 |
| nixos-hyprland (appimage) | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 | 🟢 |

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
- ⚪ Backblaze B2
- 🟢 Google Cloud Storage

🟢 Passed · 🔴 Failed · ⚪ Not verified · ➖ Unsupported

The recording checks use virtual displays. Provider checks use synthetic files.

Retried on a fresh desktop: omarchy (appimage).

- omarchy (appimage) · Copy text / redact · 🔴 → 🔴
- Backblaze B2 · Provider setup did not finish

### Screenshots from passing checks

#### mint-cinnamon-x11 · Edit → upload

![mint-cinnamon-x11 · Edit → upload](mint-edit_upload.webp)

#### kubuntu-kde-wayland · Tray menu

![kubuntu-kde-wayland · Tray menu](kubuntu-tray_menu.webp)

#### ubuntu-gnome-wayland · Recording → upload

![ubuntu-gnome-wayland · Recording → upload](ubuntu-recording_upload.webp)
