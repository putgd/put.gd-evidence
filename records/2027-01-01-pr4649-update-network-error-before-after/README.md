# PR #4649 (#4647): Before and after screenshots for AppImage update network error wording

Captured on Kubuntu 26.04 (Plasma Wayland container) during a mid-download network drop test.

- `before-network-error-kubuntu.png`: Published `v27.101.13227-nightly` (`459b37de52`) AppImage. Settings -> General -> Updates shows `"The update wasn't installed: Can't download the new version: ConnectionRefusedError"` (raw Qt enum name).
- `after-network-error-kubuntu.png`: PR #4649 (`aeeea8e44657dde6117a058283c80fe63abbbec5`) built with `PUTGD_PACKAGE_TARGET=appimage`. Settings -> General -> Updates shows `"The update wasn't installed: Couldn't connect to download the new version. Check your internet connection and try again."` while `install.error.details.attempts` keeps `"network": "ConnectionRefusedError"` for logs and diagnostics.
