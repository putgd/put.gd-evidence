# Going back to Match the desktop and turning off debug logs (PR #2817)

Real pointer clicks in the normal desktop session of the Debian 13 lab machine (Plasma, Wayland, light desktop theme) on 2026-12-21, 18:55Z to 18:59Z. Each build started with its own new, empty profile.

Builds, both AppImages:

| | Version | Commit or SHA-256 |
| --- | --- | --- |
| Before | 26.1221.9027 (stable draft) | `d2ce772234c7deec8d3f3500a7f73a6364df2a79629967eebe26b0895f8f77a2` |
| After | 26.1221.9019-nightly, a test build of the PR | commit `f7e7b013f3600fb3792267a39e5b198d69549615`, `1ddc48f51f035e5f790a4fa4d2d40eaecad85aa82dd322bb802d7af8d802c4f1` |

The settings file was read after each click.

| Click | Before: saved value | After: saved value |
| --- | --- | --- |
| Dark | `dark` | `dark` |
| Match the desktop | `dark`, with an error | `system` |
| Light | not tried | `light` |
| Match the desktop | not tried | `system` |
| Settings closed and opened again | not tried | `system` |
| Keep detailed debug logs on | `true` | `true` |
| Keep detailed debug logs off | `true`, with an error | `false` |
| Settings closed and opened again | not tried | `false` |

- `theme-before-after.png`: Settings after Dark, then Match the desktop.
- `debug-before-after.png`: Settings after turning debug logs on, then off. The before window is dark because its theme was stuck on Dark; 9027 was restarted before this step.

The clicks went through the machine's VNC server. Reopening Settings after closing it used `putgd-cli ui.show`. The pictures are cropped to put.gd's window; the captions and red boxes were added afterwards.
