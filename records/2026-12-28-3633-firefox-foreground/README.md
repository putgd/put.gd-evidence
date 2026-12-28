# Firefox foreground verification for put.gd #3633

These screenshots compare the visible result of opening a synthetic History upload link with the result of deliberately hiding Firefox after the page loaded. [Desktop issue #3633](https://github.com/putgd/put.gd-desktop/issues/3633), [harness PR #101](https://github.com/putgd/test-harness/pull/101), and [desktop pin PR #4075](https://github.com/putgd/put.gd-desktop/pull/4075).

Both disposable Kubernetes desktops used put.gd 26.1227.11876-nightly, commit `d0c1d80eb3ec35f2b7e5bddb8775b7057c034580`. Fedora 45 Budgie used the native RPM on labwc Wayland. Kubuntu 26.04 used the native DEB on Plasma Wayland. Both used synthetic loopback S3 uploads.

- `budgie-firefox-in-front.png` and `kubuntu-firefox-in-front.png` show the image filling the center of the foreground Firefox kiosk after **Open in browser** in the History row menu. The production check also exercised **Open** in Details and the MCP action.
- `budgie-history-in-front.png` shows put.gd after the control minimized the loaded Firefox on labwc.
- `kubuntu-history-in-front.png` shows put.gd after the control raised History over the loaded Firefox on Plasma.

The foreground captures use harness revision `f226936ac005d6a6c12b89bd1916ed59872797c8`.

The private controls used the real-focus Firefox verifier. Each reported that the correct page had loaded but lacked focus, and failed as expected. The control harness revisions were `7c2d76df588107ecd192ab3466775356dc2118d2` for Budgie and `9cc5f064b090eeef49eccf0f0a2fbcafce877c80` for Kubuntu.
