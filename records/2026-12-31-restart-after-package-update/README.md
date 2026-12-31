# A package update asks to restart put.gd

Pull request putgd/put.gd-desktop#4572 for issue #4571. Lab desktops in containers with made-up content.
Each one had stable 26.1221.9027 from its package running, used with hotkeys, and was then updated with
`apt` or `dnf` to the branch's package (4a8f1b5011). The later commit a08dae01f8 changes only a release check.
Nothing was run by hand.

- `kubuntu-notice.png`: Kubuntu 26.04, two seconds after `apt`: the new notice from the package's update step.
- `kubuntu-region-hotkey.png`: the old put.gd's region hotkey now also brings up the question.
- `ubuntu-hotkey-dialog.png`: Ubuntu 26.04 (GNOME), a monitor screenshot by hotkey after `apt`.
- `fedora-notice-in-list.png`: Fedora 45 (GNOME), the notice stays in the notification list after `dnf`.
- `fedora-unsaved-recording.png`: Fedora 45, a recording is still open in the review, so the restart waits and says why.
