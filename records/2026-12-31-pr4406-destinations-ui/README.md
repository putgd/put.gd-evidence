# PR #4406: Diagnostics upload target, SFTP warning, and Add credentials focus (#4391, #4393, #4392)

- **Before build:** `origin/nightly` commit `83cb57cedcc1cd230cecac5da11dc6607f5bc0e5` (`26.1231.12682-dev+g83cb57cedcc1`)
- **After build:** PR #4406 (`fix/4223-destinations`) commit `76bc631c9b2b4c75c7bb3eb8c4b65ff785051bda`
- **Environment:** Disposable Kubernetes container desktop `kde-x11` (KDE Plasma, X11 backend) on `lab74`, synthetic profiles and loopback test server only

## Images
- `before-diagnostics-unsuitable.png` / `after-diagnostics-unsuitable.png` (#4391): Before, Create diagnostics package offers to upload a `.zip` to an images-only custom HTTP destination with a bogus public-read bucket warning. After, it refuses upload upfront (`This destination doesn't accept .zip files…`).
- `before-sftp-warning-bleed.png` / `after-sftp-warning-bleed.png` (#4393): Before, switching from SFTP One to SFTP Two leaves the red border and userinfo warning bleeding onto SFTP Two's empty Link address. After, switching clears both.
- `before-sxcu-add-credentials-focus.png` / `after-sxcu-add-credentials-focus.png` (#4392): Before, clicking **Add credentials…** after importing an `.sxcu` secret body focuses the empty Body text box. After, it scrolls to Credentials and focuses **Use for this session**.
