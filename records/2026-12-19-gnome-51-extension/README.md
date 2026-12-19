# GNOME 51 extension support: live proof on f44 (GNOME Shell 51.2)

PR: https://github.com/patrick-hudson/put.gd-desktop/pull/2770 (head e785ece2c54b4915c5a48e8daa79f0cae5a31967).

Host: f44 (192.168.68.70), Fedora 45, GNOME Shell 51.2, Mutter 51.2, gjs 1.90.2, Wayland, 1920x1080 at 100%.
Build: the PR's CI Fedora 45 RPM `putgd-26.1219.8904~dev+gc5a902b6f903-1.fc45.x86_64.rpm`
(SHA-256 fa11486cee5acda0bdb4332535894bf0c7cf3cc0f068204c88290ee3c90ef1dc, CI run 50510458243),
installed with `dnf install` over `putgd-26.1215.8680~nightly-1.fc45`. Extension version 28,
`shell-version` ["50", "51"]. Work ran 2026-12-19 16:29Z to 16:37Z under the f44 desktop lock.

## Before

With nightly 26.1215.8680 the Shell reported `putgd@put.gd` as `OUT OF DATE`, and put.gd's
error log recorded `gnome_shell_unsupported`: "put.gd's GNOME extension requires GNOME 50.
This session runs GNOME 51.2."

## Sequence and results

| Step | Result |
| --- | --- |
| Install the candidate RPM while the Shell still holds OUT_OF_DATE, start put.gd from its desktop entry | `desktop.setup` = `login_required`, notice "Log out and back in once to finish setting up put.gd." (g51-01) |
| One re-login (gdm restart, AutomaticLogin) | `gnome-extensions info`: State ACTIVE; `desktop.setup` = `ready` |
| Ctrl+Shift+3 (desktop) through the wall VNC | 1920x1080 PNG saved; clipboard image/png SHA-256 equals the file (g51-09) |
| Ctrl+Shift+1 (region) and a real drag 480,190 to 1380,640 | the extension's selector; result exactly 900x450; clipboard equals the file (g51-02, g51-03) |
| Ctrl+Shift+2 (window) with Ptyxis focused | window capture with rounded alpha corners; clipboard equals the file (g51-04). With put.gd's own window focused it refused as designed (`capture_target`). |
| Tray icon (AppIndicator host) and menu, Capture region from the menu | menu shown; region 720x490 captured (g51-05) |
| Clipboard import (`action.invoke clipboard`) of text set with wl-copy | saved text file holds exactly the copied text |
| Region recording over a terminal printing changing lines | 8.2 s MP4, H.264 730x540, 246 frames; 25 of 25 sampled frames differ; the bar stayed outside the region (g51-06, g51-07, raw/07-recording.mp4) |
| Auto-scroll capture of a 300-line file in GNOME Text Editor | `end_of_content`, not truncated, 900x7261, Line 001 to Line 300 at a 22 px pitch (g51-08, raw/08-scroll.png) |

The gnome-shell journal for the session has no JavaScript error or warning from the extension.
It logged `meta_window_set_stack_position_no_sync: assertion 'window->stack_position >= 0' failed`
five times; that Mutter assertion was not traced to put.gd.

Not covered here: GNOME 50 (the extension code is unchanged; `test_gnome_upgrade` covers setup
on 50 and 51), and the Tier 1 Fedora GNOME row. That row runs a Fedora 44 GNOME 50 guest and
installs only published builds, so it cannot take this candidate.

`raw/` holds the unannotated wall frames and outputs; `raw/SHA256SUMS` lists them.
