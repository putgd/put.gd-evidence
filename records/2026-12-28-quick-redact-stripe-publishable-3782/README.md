# Quick redact keeps Stripe publishable keys visible

[putgd/put.gd-desktop #3782](https://github.com/putgd/put.gd-desktop/issues/3782)

The two images show the same synthetic scene with the app’s Quick redact marks applied. The replay ran in an Ubuntu 26.04 Kubernetes build container with Qt 6.10.2 offscreen and PaddleOCR with ONNX Runtime 1.23.2.

- **Before.** Build `26.1228.11893-dev+g27b1ce0b2224` at `27b1ce0b2224b4e92ca1af5129d77e487ef6a3f8` covers both Stripe publishable values, the editor line number, and the synthetic secret.
- **After.** Build `26.1228.11894-dev+g342de7e71733` at `342de7e71733e78677dd23cbfe544bff5130921b` leaves both publishable values and the line number readable. It still covers all pixels of the synthetic secret.
