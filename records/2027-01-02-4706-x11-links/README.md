# Clicking a notification on X11

[Issue 4706](https://github.com/putgd/put.gd-desktop/issues/4706). I compared the published 27.101.13331 DEB (8d5cb4bf6742b4644ba65253d99169e339f80384) with DEBs built from 025198554e1d536692b43e12022ea7d653020cdb (27.102.13357-dev+g025198554e1d). These were disposable X11 containers. GLX reported llvmpipe on all four. No encoding was involved.

## Upload complete

The synthetic upload server stored a different PNG path for each upload. On GNOME, Budgie and Plasma the published build opened History. The branch opened Firefox with the matching picture. I clicked twice in quick succession and saw one request for each new picture. Budgie brought Firefox forward. On Mint both versions opened the picture.

The Firefox welcome dialog stayed open on Ubuntu and Kubuntu. For a clear view of the picture below that dialog I made the virtual screen and browser window taller. The local addresses are masked.

| Desktop | Published banner | Published click | Branch banner | Branch click |
| --- | --- | --- | --- | --- |
| Ubuntu 24.04 GNOME | [Before](gnome-x11-before.png) | [History](gnome-x11-history.png) | [After](gnome-x11-fixed.png) | [Firefox](gnome-x11-browser.png) |
| Ubuntu 24.04 Budgie | [Before](budgie-x11-before.png) | [History](budgie-x11-history.png) | [After](budgie-x11-fixed.png) | [Firefox](budgie-x11-browser.png) |
| Kubuntu 26.04 Plasma | [Before](kde-x11-before.png) | [History](kde-x11-history.png) | [After](kde-x11-fixed.png) | [Firefox](kde-x11-browser.png) |
| Mint 22.3 Cinnamon | [Before](mint-before.png) | [Firefox](mint-original-browser.png) | [After](mint-fixed.png) | [Firefox](mint-browser.png) |

## Other clicks

On the branch a simulated HTTP 403 opened the correct failed upload in [GNOME](gnome-x11-failure.png), [Budgie](budgie-x11-failure.png) and [Plasma](kde-x11-failure.png) History. The Save diagnostics button saved a local archive on each. No archive is included.

In separate private D-Bus checks the server offering only body text received “Uploaded. Link copied to clipboard.” and no actions. A server that closed a notice and a replacement server that reused an old action both received no close request for those stale clicks. Two activations of a fresh notice produced one close request. These checks used a stand-in and only tested message handling. I did not see the Qt balloon in the fallback check.

## Update available on Plasma X11

The [27.101.13331 notification](plasma-update-before.png) brought [History](plasma-update-history.png) back instead of opening the release page. The published build used an unmanaged DEB and a private feed that advertised a fictitious 99.101.7. No update was installed.

The branch was subsequently rebased to 9ef88954cd9e022496677ccc5df71e1ffc7cea44. Neither TrayController file nor NativeTray.cpp changed between those builds. The pictures above are from the pre-rebase build.

For the [comparison banner](plasma-comparison-update.png), a test-only build of 025198554e1d let the update checker treat the development DEB as stable 27.101.13331 only for the loopback feed. That change stayed in the container. A real click opened [Firefox](plasma-comparison-firefox.png) at the exact GitHub release tag URL for v99.101.7, confirmed in browser history. GitHub returned the expected 404 for the invented tag. The welcome prompt covers part of the page.
