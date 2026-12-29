# History opens the Review confirmation when Review is covered

Pull request #4112 and issue #4099. This check ran the native DEB
`26.1228.11960-dev+g596b02e95964` from
`596b02e95964d7796ea0349a47cdc10ad3e43f21` with harness commit
`9f48a1aa017a2d0bf9c7f97e7389c93cfaf12b81`.

The driver put History in front of Review and verified the foreground window
before making a real click on Discard…. The existing Review confirmation
came forward. A repeated request left it open. Keep reviewing preserved the
clip. A separate click and explicit confirmation then discarded it.

The recordings and desktop content were synthetic.

Kubuntu 26.04 Plasma Wayland passed. Its separate Qt renderer probe reported
hardware Intel rendering, and the recorder used Intel VA-API H.264
(`vah264lpenc`). The Ubuntu 26.04 GNOME Wayland attempt timed out waiting for
the synthetic scene before it reached History. The earlier `e2b0f6046` build
passed the Review clicks on GNOME, as recorded in the primary evidence.
