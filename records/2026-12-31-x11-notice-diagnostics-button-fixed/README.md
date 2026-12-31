# X11: the notice for a failed local save has its buttons (#4438, #4441)

Ubuntu 24.04 with GNOME on X11 and Kubuntu 26.04 with Plasma on X11, in lab containers. put.gd was
built from `8c40cbfcc08d980a4c1f3e4a3df816bf94e07390` (pull request #4441). The text that was saved is
made up, and the folder for saved files was blocked on purpose.

- `gnome-x11-local-save-failed.png`, `plasma-x11-local-save-failed.png`: the notice offers
  **Save diagnostics for this upload**.
- `gnome-x11-diagnostics-saved.png`, `plasma-x11-diagnostics-saved.png`: after a click on that
  button, the next notice offers **Show in folder**.

The state before the change is in `records/2026-12-31-x11-notice-no-diagnostics-button/`.
