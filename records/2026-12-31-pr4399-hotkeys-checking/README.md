# PR #4399: Hotkeys page shows one checking message (#4384)

- **Before build:** `origin/nightly` commit `83cb57cedcc1cd230cecac5da11dc6607f5bc0e5` (`26.1231.12682-dev+g83cb57cedcc1`)
- **After build:** PR #4399 (`fix/4223-texts-and-shortener`) commit `2252e0bb453eace4ca5a28d07178bc118023264b`
- **Environment:** Disposable Kubernetes container desktop `kde-x11` (KDE Plasma, X11 backend) on `lab74`, synthetic hotkey conflict on `Ctrl+Shift+F9`

## Images
- `before-hotkeys-checking.png`: Clicking **Check again** displays `Checking…` twice side-by-side (`Checking… Checking…`).
- `after-hotkeys-checking.png`: Clicking **Check again** displays a single `Checking desktop hotkeys…` status line with the duplicate button hidden.
