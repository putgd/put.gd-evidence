# v27.101.13331 stable acceptance

put.gd 27.101.13331 was published on GitHub on 2027-01-01 at 23:19:08 UTC. These are the results of checking exactly those files while they were still a draft. 15 of the rows required before publishing aren't green. The owner knew them and decided to publish, see [Release exception](#release-exception).

[results.json](results.json) has every row with its status, every attempt of every desktop check, and the SHA-256 of all 18 files.

- Commit: `8d5cb4bf6742b4644ba65253d99169e339f80384`
- Test harness: [`ff03e7ea72`](https://github.com/putgd/test-harness/commit/ff03e7ea726ec03f8de20036b7f4dfede630df26), frozen before the run
- Package update check (21 rows): [`73a32a4fe5`](https://github.com/putgd/test-harness/commit/73a32a4fe5a3759e3fc2ca72c793f21a531730ff), for the reason below
- Lab: [`55da1981b9`](https://github.com/putgd/lab/commit/55da1981b97a90afbc314a9c6b89e8d0ba0dd169)

Everything ran in containers with real desktops and the draft's own packages. No virtual machine or physical desktop was used, and none counts as tested.

## Release exception

The runbook allows a receipt to say "passed" only when every row required before publishing passed. That wasn't so here. The receipt said "pending" until the owner decided at 23:18 UTC:

> yes, mark it passed with those 15 known problems and publish v27.101.13331

The receipt's "passed" records that decision and nothing more. Every row keeps its own status, here and in `results.json`. These are the 15 rows:

| Row | Desktop and package | Status | Issue |
| --- | --- | --- | --- |
| `N-F-debian-debian13` | Debian 13 Plasma Wayland, debian13 | failed | [#3692](https://github.com/putgd/put.gd-desktop/issues/3692) |
| `P-F-debian-appimage` | Debian 13 Plasma Wayland, appimage | failed | [#3692](https://github.com/putgd/put.gd-desktop/issues/3692) |
| `S-ways-mint-ubuntu24.04` | Mint 22.3 Cinnamon X11, ubuntu24.04 | failed | [#2821](https://github.com/putgd/put.gd-desktop/issues/2821) |
| `S-ways-gnome44-fedora44` | Fedora 44 GNOME Wayland, fedora44 | failed | [#2821](https://github.com/putgd/put.gd-desktop/issues/2821) |
| `S-sticky-debian-debian13` | Debian 13 Plasma Wayland, debian13 | not run or not finished | [#2831](https://github.com/putgd/put.gd-desktop/issues/2831) |
| `S-text-debian-debian13` | Debian 13 Plasma Wayland, debian13 | failed | [#2831](https://github.com/putgd/put.gd-desktop/issues/2831) |
| `S-ways-debian-debian13` | Debian 13 Plasma Wayland, debian13 | not run or not finished | [#2831](https://github.com/putgd/put.gd-desktop/issues/2831) |
| `S-text-aurora-appimage` | Aurora 45 Plasma Wayland, appimage | failed | [#3121](https://github.com/putgd/put.gd-desktop/issues/3121) |
| `S-ways-budgie-appimage` | Fedora 45 Budgie Wayland, appimage | failed | [#2821](https://github.com/putgd/put.gd-desktop/issues/2821) |
| `S-ways-omarchy-archlinux` | Omarchy 4.6 Hyprland Wayland, archlinux | failed | [#2821](https://github.com/putgd/put.gd-desktop/issues/2821) |
| `T-redact-gnome44-fedora44` | Fedora 44 GNOME Wayland, fedora44 | failed | [#2825](https://github.com/putgd/put.gd-desktop/issues/2825) |
| `T-redact-budgie-fedora45` | Fedora 45 Budgie Wayland, fedora45 | failed | [#2825](https://github.com/putgd/put.gd-desktop/issues/2825) |
| `T-read-omarchy-archlinux` | Omarchy 4.6 Hyprland Wayland, archlinux | failed | [#4708](https://github.com/putgd/put.gd-desktop/issues/4708) |
| `T-redact-omarchy-archlinux` | Omarchy 4.6 Hyprland Wayland, archlinux | failed | [#2825](https://github.com/putgd/put.gd-desktop/issues/2825) |
| `G-long-aurora` | Aurora 45 Plasma Wayland, appimage | failed | [#4710](https://github.com/putgd/put.gd-desktop/issues/4710) |

What each one means is under [Not green at the last run](#not-green-at-the-last-run).

## Counts

| Rows | Passed | Failed | Not run or not finished |
| --- | --- | --- | --- |
| Required before publishing | 342 | 13 | 2 |
| Only possible after publishing | 10 | 0 | 7 |
| No working route | 0 | 0 | 26 |

One more row is retired. Behind the rows are 871 desktop checks. At their last run 856 were green and 15 were not.

## Not green at the last run

| Row | Desktop and package | Check | Attempts | What it means |
| --- | --- | --- | --- | --- |
| `N-F-debian-debian13` | Debian 13 Plasma Wayland, debian13 | `links.notification_open` | failed | Known, and the same on the current stable 26.1221.9027: after Show desktop, a click on the upload notification loads the page, but the browser stays hidden. Plasma 6.3 takes the permission to come forward away when it closes the notification. A fix passed in a trial and comes after this stable. [#3692](https://github.com/putgd/put.gd-desktop/issues/3692) |
| `P-F-debian-appimage` | Debian 13 Plasma Wayland, appimage | `links.notification_open` | failed | Known, and the same on the current stable 26.1221.9027: after Show desktop, a click on the upload notification loads the page, but the browser stays hidden. Plasma 6.3 takes the permission to come forward away when it closes the notification. A fix passed in a trial and comes after this stable. [#3692](https://github.com/putgd/put.gd-desktop/issues/3692) |
| `S-ways-mint-ubuntu24.04` | Mint 22.3 Cinnamon X11, ubuntu24.04 | `scroll.full_screen` | failed | On a drawn test page a 16-pixel column keeps one colour over about twelve rows. Not seen on 213 real pages. The same on the current stable (tried on Fedora 44). [#2821](https://github.com/putgd/put.gd-desktop/issues/2821) |
| `S-ways-gnome44-fedora44` | Fedora 44 GNOME Wayland, fedora44 | `scroll.full_screen` | failed | On a drawn test page a 16-pixel column keeps one colour over about twelve rows. Not seen on 213 real pages. The same on the current stable (tried on Fedora 44). [#2821](https://github.com/putgd/put.gd-desktop/issues/2821) |
| `S-sticky-debian-debian13` | Debian 13 Plasma Wayland, debian13 | `scroll.sticky` | couldn't run | Debian's KWin 6.3.6 paints the mouse pointer into the picture when it draws the pointer in software, as in our container. [#2831](https://github.com/putgd/put.gd-desktop/issues/2831) |
| `S-text-debian-debian13` | Debian 13 Plasma Wayland, debian13 | `scroll.text_views` | failed | Debian's KWin 6.3.6 paints the mouse pointer into the picture when it draws the pointer in software, as in our container. [#2831](https://github.com/putgd/put.gd-desktop/issues/2831) |
| `S-ways-debian-debian13` | Debian 13 Plasma Wayland, debian13 | `scroll.full_screen` | couldn't run | Debian's KWin 6.3.6 paints the mouse pointer into the picture when it draws the pointer in software, as in our container. [#2831](https://github.com/putgd/put.gd-desktop/issues/2831) |
| `S-text-aurora-appimage` | Aurora 45 Plasma Wayland, appimage | `scroll.text_views` | failed | Auto-scroll stops in a long Qt text view after 4,200 of 31,500 pixels and says Lost the page. The same on the current stable. [#3121](https://github.com/putgd/put.gd-desktop/issues/3121) |
| `S-ways-budgie-appimage` | Fedora 45 Budgie Wayland, appimage | `scroll.full_screen` | failed | On a drawn test page a 16-pixel column keeps one colour over about twelve rows. Not seen on 213 real pages. The same on the current stable (tried on Fedora 44). [#2821](https://github.com/putgd/put.gd-desktop/issues/2821) |
| `S-ways-omarchy-archlinux` | Omarchy 4.6 Hyprland Wayland, archlinux | `scroll.full_screen` | failed | On a drawn test page a 16-pixel column keeps one colour over about twelve rows. Not seen on 213 real pages. The same on the current stable (tried on Fedora 44). [#2821](https://github.com/putgd/put.gd-desktop/issues/2821) |
| `T-redact-gnome44-fedora44` | Fedora 44 GNOME Wayland, fedora44 | `text.redact_own` | failed | With Tesseract, which isn't the default, a saved name and a saved pattern stay readable in the saved picture. In the pattern, 17 is read as i7. The same checks fail on the current stable 26.1221.9027. [#2825](https://github.com/putgd/put.gd-desktop/issues/2825) |
| `T-redact-budgie-fedora45` | Fedora 45 Budgie Wayland, fedora45 | `text.redact_own` | failed | With Tesseract, which isn't the default, a saved name and a saved pattern stay readable in the saved picture. In the pattern, 17 is read as i7. The same checks fail on the current stable 26.1221.9027. [#2825](https://github.com/putgd/put.gd-desktop/issues/2825) |
| `T-read-omarchy-archlinux` | Omarchy 4.6 Hyprland Wayland, archlinux | `text.unusual_pictures` | failed | With Tesseract, which isn't the default, a 24-megapixel page comes back with gaps and without a warning. The current stable has gaps in the same places but stops early and says the text was cut short. On the final nightly, 2 of 3 counted runs failed. [#4708](https://github.com/putgd/put.gd-desktop/issues/4708) |
| `T-redact-omarchy-archlinux` | Omarchy 4.6 Hyprland Wayland, archlinux | `text.redact_known` | failed | With Tesseract, which isn't the default, 4 of 439 private items stay readable. The current stable leaves more. [#2825](https://github.com/putgd/put.gd-desktop/issues/2825) |
| `G-long-aurora` | Aurora 45 Plasma Wayland, appimage | `recording_long.whole_monitor` | failed, failed | Single torn pictures in a two-minute recording on a busy computer: 1 of 3,734 and, in the repeat, 4 of 3,663. The recordings are complete otherwise. Alone on a machine the draft had none in 3 runs, and 26.1221.9027 none in 3. Whether it is new is open. [#4710](https://github.com/putgd/put.gd-desktop/issues/4710) |

## Red or not finished at first, green on the last run

| Row | Desktop and package | Check | Attempts | What it means |
| --- | --- | --- | --- | --- |
| `N-E-mint-ubuntu24.04` | Mint 22.3 Cinnamon X11, ubuntu24.04 | `recording.engine_ubuntu24` | failed, passed | The machine was too full, partly from extra trials beside the run. The exported mp4 had 80 different pictures in 120 frames. The counted repeat passed. Then, alone on the same machine, the draft passed 3 of 3 and 26.1221.9027 passed 3 of 3. Neither version was compared on a full machine. |
| `P-E-kubuntu-appimage` | Kubuntu 26.04 Plasma Wayland, appimage | `review.formats` | couldn't run, passed | Another program on the desktop (krfb) reset the graphics chip during the run, so that result doesn't count. It would have been red: a test tone wasn't heard to the end. The repeat passed. A recording can have a short hole in its sound on a busy computer, in the current stable too. [#4707](https://github.com/putgd/put.gd-desktop/issues/4707) |
| `P-H-kubuntu-appimage` | Kubuntu 26.04 Plasma Wayland, appimage | `settings_updates.theme_and_updates` | couldn't run, passed | Another program on the desktop (krfb) reset the graphics chip during the run, so that result doesn't count. It would have been red: the window didn't turn dark with the desktop. The repeat passed. |
| `B-text-budgie-appimage` | Fedora 45 Budgie Wayland, appimage | `outcomes.copy_image` | failed, passed | In the red run put.gd's first-start message "File manager menu" lay right under the three-dot button in History, where the menu opens, and the test's click most likely hit it. There is no picture of the click. The message goes away by itself. The same message and code are in 26.1221.9027. The counted repeat and one extra run passed. |
| `B-record-kde-x11-ubuntu26.04` | Kubuntu 26.04 Plasma X11, ubuntu26.04 | `recording.engine_ubuntu26` | failed, passed | The machine was too full, partly from extra trials beside the run. The recording was off from real time by 183 ms after 8.2 seconds. The counted repeat passed. Then, alone on the same machine, the draft passed 3 of 3 and 26.1221.9027 passed 3 of 3. Neither version was compared on a full machine. |
| `D-delay-mint-ubuntu24.04` | Mint 22.3 Cinnamon X11, ubuntu24.04 | `shell_menus.capture_delay` | couldn't run, couldn't run, passed, passed | The test itself gave up twice, at different steps: it asked Cinnamon about a piece of its interface that had just gone (NotImplementedError in the harness's shell_cover). put.gd answered every time. The next two runs on the same files passed, with delays of 5, 7 and 12 seconds for 3, 5 and 10. |

On a busy machine the recording checks can go red. These three were repeated with nothing else on the machine, three times on each version. That decides no row.

| Check | 27.101.13331 | 26.1221.9027 |
| --- | --- | --- |
| aurora recording_long.whole_monitor | 3 of 3 passed | 3 of 3 passed |
| mint recording.engine_ubuntu24 | 3 of 3 passed | 3 of 3 passed |
| kde-x11 recording.engine_ubuntu26 | 3 of 3 passed | 3 of 3 passed |

## Installing, updating and removing the packages

All seven packages passed a fresh install, an update from 26.1221.9027 and a removal on the last run. On the draft, Ubuntu 24.04, Arch and the AppImage had failed at first. The check asked put.gd something while it was still starting, and asked only once. The corrected check waits up to 15 seconds ([test-harness#192](https://github.com/putgd/test-harness/pull/192)). All seven packages then ran again with it. Every attempt is in `results.json`.

## Release day

The packages went live at 23:34 UTC. The 17 rows that are only possible after publishing then ran against the real feeds and repositories, from 26.1221.9027 to 27.101.13331. 10 passed, 0 failed and 7 are not run or not finished. A partly checked row counts as not finished, even when everything that ran was green.

| Row | What | Status | What is missing |
| --- | --- | --- | --- |
| `B-flake-nixos-plasma` | Flake in a Nix profile: revision, fresh start, smoke test | passed |  |
| `B-flake-nixos-hyprland` | Flake in a Nix profile: revision, fresh start, smoke test | passed |  |
| `U-U1` | U1. Feeds, mirror and repositories agree | passed |  |
| `U-U2` | U2. apt and dnf update through pkg.put.gd | passed |  |
| `U-U4` | U4. Settings on a repository install | not run or not finished | partly checked, all of it passed: what put.gd answers about the update is checked; nobody clicks in Settings |
| `U-U5` | U5. settings and history after a repository update | not run or not finished | partly checked, all of it passed: settings, history, saved pictures and previews compared over the real repository update, with put.gd running through it; no uploaded entry and no click on its link |
| `U-U6` | U6. DEB/RPM channel switch | passed |  |
| `U-U7` | U7. AppImage in-app update | not run or not finished | partly checked, all of it passed: the update ran through the command behind the button, by zsync; no real click, no forced full download, no look at the old version's mount |
| `U-U8` | U8. appimageupdatetool | passed |  |
| `U-U10` | U10. AppImage channel switch | passed |  |
| `U-U11` | U11. start at login after an update | not run or not finished | partly checked, all of it passed: started from its login entry after the in-app update; not after appimageupdatetool |
| `U-U12` | U12. refused updates | not run or not finished | partly checked, all of it passed: refused for a folder that is not writable, and while an update waits for its restart; the other reasons not tried |
| `U-U14` | U14. update notifications | not run or not finished | partly checked, all of it passed: Check now finds the version; the notification itself is not looked at |
| `U-U15` | U15. idle memory after the update | not run or not finished | partly checked. One of six desktops went red on its first reading, and the cause was the measuring, see evidence. Measured without a desktop. The 40 MiB limit was checked on real desktops with the same file before publishing, not after an update. Ubuntu read 34.5 MiB before the update and 54.5 MiB after it, over this check's limit of half as much again. So both versions were started three more times each on three machines, in turn. In all 9 pairs the memory that belongs to put.gd alone (RssAnon) was about 22.3 MiB with 26.1221.9027 and 11.8 MiB with 27.101.13331. On the machine of the red reading, the part that comes from files varied by itself (30 to 42 MiB for the old version), because Linux can drop such pages at any time. That made the old version look small. |
| `U-U16` | U16. clean-up | passed |  |
| `N-J-feeds` | J. Package manager view | passed |  |
| `N-L-feeds` | L. Fresh install from pkg.put.gd | passed |  |

- **Repositories:** the update, a fresh install from pkg.put.gd, and settings, history and saved pictures over the update passed on all six packages. Switching to nightly and back passed on five. It doesn't apply to Arch.
- **NixOS:** the package from the public cache passed on Plasma and Hyprland: install, fresh start, capture by shortcut and recording. Its content hash and signature match the cache.
- **AppImage:** updating itself, appimageupdatetool, switching channels and cleaning up passed on Kubuntu, GNOME on Fedora 44, Mint, Debian, Ubuntu and Budgie. Aurora wasn't tried.

## Not run

- **26 rows have no working way to check them in containers.** Each one says why in `results.json`, and what covers it instead. None counts as passed.
- Real upload services weren't tried on the draft. They were tried on the final nightly, 27.101.13313-nightly. Backblaze B2 passed on its second try, and the other seven passed on the first.

## Found beside the checks

- Copy text leaves out more spaces between words than 26.1221.9027, mostly in capitals. In hard sentences in capitals it left out 402 of 8,190 spaces, and 26.1221.9027 left out 259. In ordinary sentences it left out 10, and 26.1221.9027 none. That was measured on the final nightly. [#4330](https://github.com/putgd/put.gd-desktop/issues/4330)
- A capture hotkey pressed while put.gd is still starting can do nothing, without a message. It's in the code of both versions, and wasn't seen in 16 real starts. [#4709](https://github.com/putgd/put.gd-desktop/issues/4709)

Host names, addresses, local paths and private logs are left out.
