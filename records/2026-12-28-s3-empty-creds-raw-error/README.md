# Raw "Invalid setup fields or parameter types" error when saving incomplete S3 credentials

Build: `26.1228.11926-nightly` (commit `eb17206518fbcc0549790f30efe5526450b1138a`).
Storage: synthetic loopback S3 fixture inside disposable lab containers.

- `fedora-gnome-missing-access-id.png`: Fedora 45 GNOME Wayland (Light theme) after typing only a synthetic secret access key and clicking **Save to keychain**. The footer displays `Invalid setup fields or parameter types`.
- `kubuntu-dark-missing-access-id.png`: Kubuntu 26.04 Plasma Wayland (Dark theme) showing the same raw error when Access key ID is blank.
- `kubuntu-light-both-empty.png`: Kubuntu 26.04 Plasma Wayland (Light theme) showing the same raw error when both Access key ID and Secret access key are blank.
