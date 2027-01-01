# A logout on KDE Plasma no longer waits for the recording review (#4609)

Build 27.101.13208-dev, commit 6050b99b84ea6462cd0d4f8493e1a0deaca746bc, Kubuntu 26.04, KDE Plasma on Wayland, lab container with an AMD card, 2027-01-01. Made-up content only.

- `after-logout-recording-kept.png`: the next login after a logout with a review open. The session ended 0.2, 0.4 and 0.2 seconds after the logout was asked for, in three tries. Before the change it took 120.5 seconds (record 2027-01-01-plasma-logout-waits-for-review).
- `another-window-refuses.png`: another window refuses to close. The review has closed, and Plasma names only the other window.
- `logout-cancelled-review-back.png`: after Cancel Logout the review is back, in three of three tries.
- `close-button-still-asks.png`: a click on the review's close button asks as before.
