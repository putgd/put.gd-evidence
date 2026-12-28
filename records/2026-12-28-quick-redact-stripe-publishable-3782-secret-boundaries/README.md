# Quick redact keeps Stripe publishable keys visible

[putgd/put.gd-desktop #3782](https://github.com/putgd/put.gd-desktop/issues/3782) · [PR #4062](https://github.com/putgd/put.gd-desktop/pull/4062)

The two images show the same synthetic scene with Quick redact marks applied. The replay ran in an Ubuntu 26.04 Kubernetes build container with Qt 6.10.2 offscreen and PaddleOCR with ONNX Runtime 1.23.2.

- **Before.** Build `26.1228.11893-dev+g27b1ce0b2224` at `27b1ce0b2224b4e92ca1af5129d77e487ef6a3f8` covers both Stripe publishable values, the editor line number, and the synthetic secret.
- **After.** Build `26.1228.11895-dev+gb80aa541830c` at `b80aa541830c8d0568500eeb43d087a70904a873` leaves both publishable values and the line number readable. It still covers all pixels of the synthetic secret.
