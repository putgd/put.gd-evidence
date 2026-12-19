# Proton upload with a locked oo7 keychain (#2772), and the GNOME 51 v28 to v29 upgrade (#2770)

Host: f44 (Fedora 45, GNOME Shell 51.2, oo7-daemon 0.7.3), physical desktop, 2026-12-19,
under the f44 desktop lock and, for the Proton step, the f44 Proton lock (17:35Z to 17:38Z).

## #2772: locked keychain

Build: the #2772 CI Fedora 45 RPM `putgd-26.1219.8909~dev+gb3d3b4194c42-1.fc45.x86_64.rpm`
(SHA-256 150659be43a99b6c990d771ec6f1ea32e1676da0e682ab3fbe45d606518d3c81, CI run 50516824981,
head 6fb8ae615), installed with `dnf install`.

State: after a gdm re-login (automatic login), oo7's default collection `login` is locked. It
holds the Proton session that the main profile signed in to at 16:01Z. The collection was not
unlocked or changed. For the test, the main profile's empty upload folder was set to the lab
account's folder, and the region action was pointed at the Proton profile; the config was then
restored byte for byte.

| Step | What the user sees |
| --- | --- |
| Ctrl+Shift+1, drag, upload to Proton Drive | Notification "Finished with errors. Upload failed: couldn't read the saved credentials from the keyring. A local copy was saved." (plk-01) |
| History | "Upload to Proton Drive failed · Your system keychain is locked, so put.gd can't read the saved Proton session. Unlock the keychain and try again. If Proton still asks you to sign in, reconnect the account. · Saved locally", with Retry upload (plk-02). The record's error is `keychain_unavailable`, details `{"locked": true}`, phase `preflight`. |
| Destinations, Test connection (`setup.testDestination`) and account inspection (`setup.inspectAccount`) | Both fail with `keychain_unavailable` and the same text, shown at the foot of the Proton page (plk-03) |

Before this change the same state reported `authentication_required`, which asks the user to
reconnect the account.

## #2770: extension 28 to 29 upgrade on GNOME 51.2

Build: CI run 50514392068, `putgd-26.1219.8905~dev+gb8bb90dd60cd-1.fc45` (SHA-256 1df6101e...),
installed over the e785ece2c build. Before the re-login, `desktop.setup` was `login_required`,
`gnome_extension_updated`, loaded 28 and packaged 29. After one re-login, `gnome-extensions info`
showed Version 29, State ACTIVE, and setup was `ready`. Ctrl+Shift+1 opened the live selector
(g51-v29-region-selector). A drag from 500,300 to 1400,750 saved a 900x450 PNG, and its SHA-256
matched the clipboard image (g51-v29-region-result-900x450).

`raw/` holds the unannotated frames; `raw/SHA256SUMS` lists them.
