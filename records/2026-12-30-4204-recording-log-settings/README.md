# Recording names, animation limits and log retention in Settings

Part of putgd/put.gd-desktop#4204. These cropped screenshots show the same two sections on a Kubuntu 26.04 KDE Plasma Wayland desktop in disposable Kubernetes containers with synthetic data.

- Before, 26.1230.12360-dev+g3caf71c1a6ef (3caf71c1a6ef149bebd9e4d33cf85536d4a6235b). The custom pattern list skipped recordings. Resource limits went from images directly to memory.
- After, 26.1230.12373-dev+g654144c27dbd (654144c27dbd74dc0bce5347a8551affef65e43d). The desktop check edited all five controls and read each saved setting back. It set a dated Demo recording name, 45 seconds and 960 pixels for animated exports, and 21 days and 80 MB per folder for logs.

The check covered Settings and persistence. It did not export recordings, delete logs or measure graphics or encoding performance.
