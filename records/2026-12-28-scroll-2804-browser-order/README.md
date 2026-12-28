# Browser scrolling capture keeps the second screen below the first (#2804)

Synthetic ruler images saved by the real app in disposable Kubuntu 26.04 Plasma Wayland containers at 100% scale through kde-screencast. Chrome 159.0.8154.112 and Firefox 162.0.2 reproduced the same before/after dimensions. No recording encoder was tested.

- Before Firefox: `63d2d435012331409df653da9fe071b42afbfca9`, DEB `26.1228.11895-dev+g63d2d4350123`; downward 86 pixels with a repeated 100-pixel band: offset -700, 800x1500, orderUnsure=1, skipped=0. AMD hardware renderer observed.
- After Firefox: reviewed `354435ba48df5330cbde2b74b744eb0fc57cd916`, DEB `26.1228.11897-dev+g354435ba48df`; same downward fixture: 800x886, orderUnsure=0, skipped=0; top and newly exposed tail checked against on-screen frames. Intel hardware renderer observed.
- Candidate DEB SHA-256: `213ec9f2ddad1701f041f8c73e7669e55733fd24ec0d91482a0f0ee9c3922c59`.
- Baseline harness `0de4eaf349145c731524aeaf6e588632866dbf3e`; candidate focused pixel harness `3f7a697086e7a9276d591634874605367b57592a`. Source identity, installed identity and package checksum checks remained active.

Limit: candidate build and catalog rendering completed, but archive collection truncated the catalog tail. The full catalog-dependent route was blocked. These are focused native desktop pixel checks with no catalog-comparison claim. A separate trial reversing the changing-overlay fixture still produced 1500 rows and remains a reported limitation; these images establish the original downward case only. Raw logs and run data remain private.
