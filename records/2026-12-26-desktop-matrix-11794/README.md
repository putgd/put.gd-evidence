# Linux desktop checks on Kubernetes, 26 December 2026

We ran 460 checks in 23 disposable desktop sessions on [v26.1225.11794-nightly](https://github.com/putgd/put.gd-desktop/commit/8dd91cc1a5889030fa2eb70e3f60c8d0f8a58033). Each row counts recipe executions. A check that could not run supplies no pass. A failed check still needs investigation before it can establish an app bug.

| Desktop and session | Passed | Failed | Could not run |
| --- | ---: | ---: | ---: |
| aurora-kde-wayland | 52 | 4 | 4 |
| debian-kde-wayland | 37 | 2 | 1 |
| fedora-gnome-wayland | 58 | 1 | 1 |
| fedora45-gnome-wayland | 18 | 2 | 0 |
| kubuntu-kde-wayland | 54 | 4 | 2 |
| mint-cinnamon-x11 | 59 | 1 | 0 |
| omarchy-hyprland-wayland | 36 | 1 | 3 |
| ubuntu-budgie-wayland | 19 | 0 | 1 |
| ubuntu-gnome-wayland | 56 | 0 | 4 |
| ubuntu-gnome-x11 | 25 | 4 | 11 |
| **Total** | 414 | 19 | 27 |

The first Mint transfer ended before the archive arrived in full. We excluded that incomplete transfer and ran its 20 checks once more with the transfer fix. Batch 5 includes all 20 replacement results. No other result was replaced.

## Published batches

Each link pins the evidence commit. The short revision identifies the [first harness](https://github.com/putgd/test-harness/commit/472c00625e90de34c93e88bc184764d9b7c1ca5d) or the [updated harness](https://github.com/putgd/test-harness/commit/8c3802782a43fc686afb3e27cf520627385261aa).

- [1](https://github.com/putgd/put.gd-evidence/blob/ca5e4ed8a7c7f90e55b3a6cfeba1ffbaba282792/records/2026-12-26-map-results-c711fa6470/README.md) · 80 checks · `472c0062`
- [2](https://github.com/putgd/put.gd-evidence/blob/9554acc78d03b43a5612e9e5777a96d2e51fc4a5/records/2026-12-26-map-results-6efcf3a621/README.md) · 80 checks · `472c0062`
- [3](https://github.com/putgd/put.gd-evidence/blob/f0528b4fc11e7dbcdae89ab7ab7f58af293007e9/records/2026-12-26-map-results-a9e4a9df9f/README.md) · 60 checks · `472c0062`
- [4](https://github.com/putgd/put.gd-evidence/blob/60dee743fef385bc2fa9861ecaa7fe212cc3c684/records/2026-12-26-map-results-64734f1577/README.md) · 40 checks · `472c0062`
- [5](https://github.com/putgd/put.gd-evidence/blob/e0bdd1bd5d125e7851130a19a9e8ce2e8a99d1bf/records/2026-12-26-map-results-6e84069e15/README.md) · 40 checks · `8c380278`
- [6](https://github.com/putgd/put.gd-evidence/blob/eb019607e87b69f0ace8014e6b752203e30f5daf/records/2026-12-26-map-results-a9728f5a6e/README.md) · 40 checks · `8c380278`
- [7](https://github.com/putgd/put.gd-evidence/blob/56ca1ab690166b2f042d25691fcd30ea6a21f00c/records/2026-12-26-map-results-4663c6414f/README.md) · 20 checks · `472c0062`
- [8](https://github.com/putgd/put.gd-evidence/blob/c69dd841f1bd0855b1d2c49f9cf8e2e9656f7c5b/records/2026-12-26-map-results-274a4a9d8a/README.md) · 40 checks · `8c380278`
- [9](https://github.com/putgd/put.gd-evidence/blob/5debbfc302d2a5a89df133d91e2a0f2214285827/records/2026-12-26-map-results-e827451ab2/README.md) · 40 checks · `8c380278`
- [10](https://github.com/putgd/put.gd-evidence/blob/164e1e0270a9e9dc2a38f2440854502161c8745d/records/2026-12-26-map-results-d41310695e/README.md) · 20 checks · `8c380278`
