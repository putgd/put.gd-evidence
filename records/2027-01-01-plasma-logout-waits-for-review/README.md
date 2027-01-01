# The review's discard question holds up a Plasma logout

For the issue about the review holding up a logout. Nightly 26.1231.13071, Kubuntu 26.04, KDE Plasma on Wayland, in a lab container. Only made-up content was recorded.

- `plasma-waits-for-the-review.png`: about 20 seconds after the logout was asked for, with a recording in review. The review asks "Discard this recording and its edits?" and Plasma says it will log out anyway in 2 minutes.

Measured once on this build: the session ended 120.5 seconds after the logout was asked for. A logout during a recording, without the review window, ended after 3.4 seconds.
