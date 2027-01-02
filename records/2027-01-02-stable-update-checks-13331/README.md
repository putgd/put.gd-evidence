# Stable update checks for 27.101.13331

On 2 January 2027 UTC, the stable feed offered 27.101.13331 (8d5cb4bf6742b4644ba65253d99169e339f80384) to 26.1221.9027 (0dddb5d091ae16a0d9a7a04959e8435c7e762d68). These results cover the follow-up checks only. The first round ran in disposable Kubernetes containers on X11. GLX reported llvmpipe software rendering. The Wayland follow-up is below. These checks did not use an encoder.

| Row | Result | Desktop | Observation |
| --- | --- | --- | --- |
| U4 | Pass | Mint 22.3 Cinnamon | Check now found the stable APT update. After the upgrade and restart it said Up to date. |
| U5 | Pass | Mint 22.3 Cinnamon | The uploaded picture survived the upgrade and Open displayed it in Firefox. |
| U7 | Pass | Mint 22.3 Cinnamon | Both button-driven updates restarted into the published image with one new FUSE mount. |
| U11 | Pass | Kubuntu 26.04 Plasma | After appimageupdatetool wrote the new version alongside the old, the next Plasma login launched the new one. |
| U12 | Pass | Mint 22.3 Cinnamon | Each refusal explained the reason and left the installed file unchanged. See the status caveat below. |
| U14 | Fail | Plasma, GNOME and Budgie X11 | Correct notification, but no release notes on click. Cinnamon X11 passed. |
| U15 | Pass | Kubuntu 26.04 Plasma | Median anonymous RSS after updating was 124 KiB above a fresh start of the same version. |

## U4 and U5 · APT and History

The channel was read-only and set by the stable repository. Settings offered the terminal command on this desktop, which had no graphical updater. It did not offer an in-app install. The resident stayed running through the APT upgrade. After restarting, the configuration was byte-identical and the entire History record matched, including the link and preview. An isolated loopback S3 stand-in stored the synthetic lake picture. Clicking Open beside the link loaded that picture in Firefox. Delete from destination removed the object and a subsequent GET returned 404. The browser and History addresses are masked in these pictures.

[Before checking](u4-before.png) · [Update available](u4-available.png) · [Up to date](u4-after.png)

[History before](u5-before.png) · [History after](u5-after.png) · [Firefox](u5-firefox.png) · [After deletion](u5-deleted.png)

## U7 · AppImage

Each leg began with a fresh copy of 26.1221.9027 and fresh update state. Real clicks on Check now, Download and install and Restart put.gd took both copies to 27.101.13331. The first used zsync and received 42,256,942 bytes for a 210,778,616-byte image. The second used an isolated mirror with genuine release files that returned HTTP 200 for a range request. The installer recorded range_refused and verified the full download.

The new file kept the path, owner and executable mode. Its SHA-256 was 4c2c5466af66592417411022d76be103ae22dcfc03151cb733a76e5152c89d9a. Each restart retired the original runtime and mount. One runtime and one FUSE mount remained, descriptor 1023 pointed to the new mount and the hidden backup was gone.

[Offer](u7-offer.png) · [Zsync](u7-zsync.png) · [After zsync](u7-zsync-restarted.png) · [Full download](u7-full.png) · [After full download](u7-full-restarted.png)

## U11 · Start at login

Launch at login was enabled on the old AppImage. The continuous appimageupdatetool build with SHA-256 8d17a50e2f7502edacab48216d1b491de3669935858591ea0026cc2db375967c left the old image intact and wrote the published image beside it. Restarting the lab launcher alone left the existing Plasma session alive, so it did not test login. After a Plasma logout and fresh session, put.gd's own autostart service launched the new file without the lab launcher.

[Settings after login](u11-login.png)

## U12 · Refusals

The old AppImage refused another owner's file, a folder it could not write, insufficient space on a private tmpfs, an active upload, a second install pending restart, an unsigned checksum list, a changed checksum list and a changed download. The latter three used disposable copies on a loopback mirror. The old DEB refused self-installation with not_appimage and its binary matched the original package. Hashes before and after each AppImage refusal matched.

During the upload, Settings and the install reply explained that the upload had to finish. A separate update.status call still described the preceding failed attempt. This is a limitation of the status evidence.

[Owner](u12-owner.png) · [Folder](u12-folder.png) · [Space](u12-space.png) · [Upload](u12-upload.png) · [Restart pending](u12-restart.png) · [Unsigned](u12-unsigned.png) · [Changed list](u12-rewritten.png) · [Changed download](u12-image.png)

## U14 · Scheduled notifications

The daily check on 26.1221.9027 found the live stable release on all four desktops. The notification said “Update available” and named 27.101.13331 with directions to Settings → General → Updates. Budgie shortened the last line. A pointer click on the notification should open that version’s release notes. On all four desktops a separate control notification with a default action responded to the same pointer input.

- Mint 22.3 Cinnamon passed. An initial manual launch omitted the desktop session variables and produced an inert notification. A repeat from the Cinnamon user session supplied the correct desktop environment. The [notification](u14-cinnamon.png) offered a default action and [Firefox opened the correct release](u14-firefox.png).
- Kubuntu 26.04 Plasma failed twice. The [banner](u14-plasma.png) offered no action and the browser stayed closed.
- Ubuntu 24.04 Budgie failed. The [notification](u14-budgie.png) had no action and disappeared on click.
- Ubuntu 24.04 GNOME showed the [expanded notification](u14-gnome-center.png) in the notification center. A system message obscured the first banner. On repeat, clicking the [visible banner](u14-gnome.png) failed to open Firefox. The notification had no default action.

For comparison, the upgraded 27.101.13331 AppImage on Budgie checked a private loopback feed advertising a fictitious later version. The [control banner](u14-budgie-control.png) offered Open put.gd and [the click opened Settings](u14-budgie-control-click.png). This comparison did not use the public feed or install a fictitious release. On the Qt tray path both versions drop the release URL. See [issue 4706](https://github.com/putgd/put.gd-desktop/issues/4706#issuecomment-8294780659).

## U15 · Anonymous memory

On Kubuntu 26.04 Plasma X11, the updated AppImage started through the login entry. After the Settings window closed, the resident settled for 30 seconds. A fresh background start of the same 27.101.13331 file on the same desktop used the same interval. Each reading below is the median of 180 samples one second apart. The ranges overlap. Total RSS was not used to judge the difference.

| Start | RssAnon (KiB) | Range (KiB) | PSS (KiB) |
| --- | ---: | ---: | ---: |
| After update | 6,712 | 6,696–6,940 | 13,776 |
| Fresh | 6,588 | 6,568–6,812 | 13,629 |

The difference was 124 KiB. Neither resident mapped libssl, libcrypto or Qt6Network at the end of sampling.

## U14 · Wayland follow-up

The scheduled check and banner click passed on both GNOME and Plasma Wayland in Ubuntu and Kubuntu 26.04 containers. With 26.1221.9027 the live feed offered 27.101.13331 and Firefox opened [its release page](https://github.com/putgd/put.gd-desktop/releases/tag/v27.101.13331). With 27.101.13331 a private feed named a fictitious 99.101.7. Firefox opened the matching GitHub tag URL, which returned the expected 404. No fictitious release was installed. The Firefox welcome prompt covers part of each page. Browser history confirmed each exact address.

| Desktop | Live feed | Private comparison |
| --- | --- | --- |
| GNOME | [Banner](wayland-gnome-live.png) · [Firefox](wayland-gnome-live-click.png) | [Banner](wayland-gnome-private.png) · [Firefox](wayland-gnome-private-click.png) |
| Plasma | [Banner](wayland-plasma-live-ff-notice.png) · [Firefox](wayland-plasma-live-ff-click.png) | [Banner](wayland-plasma-private-ff-notice.png) · [Firefox](wayland-plasma-private-ff-click.png) |

On Plasma the first clicks passed the correct URLs to Chrome, which stopped at its first-run dialog. We cancelled it and repeated both checks with Firefox. [Live banner](wayland-plasma-live.png) · [Chrome](wayland-plasma-live-chrome.png) · [Private banner](wayland-plasma-private.png) · [Chrome](wayland-plasma-private-chrome.png)

GLX reported Intel HD Graphics 530 except on the Plasma private-feed desktop, where it reported AMD Radeon 740M. This describes the GLX probe only. No encoding was involved.
