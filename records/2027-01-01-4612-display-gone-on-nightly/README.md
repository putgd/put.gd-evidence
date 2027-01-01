# put.gd says why a recording ended when the display went away (#4604)

Pull request putgd/put.gd-desktop#4612, head `bf976d54dbe8031e5c95affb820454040e2baceb`, version 27.101.13160-dev, packages from CI run 53070152667. Ubuntu 26.04 containers, made-up content only.

- `kde-review-and-notification.png`: Kubuntu, Plasma on Wayland. The display was switched off by command during a recording and came back on. The review and the notification give the reason.
- `gnome-review.png`: Ubuntu, GNOME 50.1. Sharing was stopped with the button in GNOME's top bar during a recording. The review gives the reason.

Tries: Kubuntu, display off: 3 of 3 gave the reason in the review, the notification and the recording's status. GNOME, display off: the recording went on in 3 of 3, so there is nothing to explain. GNOME, sharing stopped: 3 of 3 gave the reason. A recording stopped by hand gave none on either desktop.

The button in GNOME's top bar was also there without a recording, because the test's own mouse is a remote connection. These runs don't show whether put.gd alone brings it up.
