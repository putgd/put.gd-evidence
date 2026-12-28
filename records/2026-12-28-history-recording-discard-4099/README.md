# History asks before discarding a recording

Issue #4099 and pull request #4112. Before ran the shared nightly DEB
`26.1228.11914-dev+gcbb2cc8b7e67` from `cbb2cc8b7e6776cc418895b3fdf23306ced6eec8`.
After ran the candidate DEB `26.1228.11959-dev+ge2b0f6046db9` from
`e2b0f6046db94cabbda2876327984d70553278e9`.

Both builds ran in Kubuntu 26.04 Plasma Wayland and Ubuntu 26.04 GNOME Wayland
containers. The recordings used AMD VA-API H.264 (`vah264enc`). The separate Qt
OpenGL probe reported an AMD hardware renderer. The desktop and upload content
were synthetic, and the upload went to a loopback fixture.

Before, History showed **Cancel this upload** for both a live recording and a
recording in Review. One click ended the operation as cancelled in all four
cases. On the candidate, one click opened the existing question for every
recording. **Keep recording** and **Keep reviewing** preserved the clip. The
live check also confirmed discard with a second action. On the first Review
runs the driver could not return to History for the second click because the
Review window covered it. A normal upload kept its button and cancelled with
one click on both builds and desktops.

The `recording`, `reviewing` and `upload` files show those three cases. The
additional candidate `review-banner` frames show History immediately before
its Discard button opened the confirmation. The capture and Review clicks
used the same recipe steps in the before and candidate harness commits. The
candidate harness also ran a CLI and MCP check on Kubuntu, where both tools
opened the live question and reported that cancellation had not been requested.
