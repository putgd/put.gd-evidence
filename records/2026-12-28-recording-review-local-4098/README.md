# Recording review in Local only mode

Before and after for putgd/put.gd-desktop#4098. Both desktops used native DEB packages on Wayland.
Each window shows a recording of a synthetic test pattern. The S3 destination is a loopback fixture.

Harness commits are `4fb8a5e362a4cf869f472e3e1059ab87ed3fcb82` before, `afa9a3e218c6a1490bdd47e7b0c34a68bb656202` for the Kubuntu candidate and archive-save checks, and `19e671b37aef08fc1301d28e6d00a3ca4ac8ce93` for the GNOME candidate pictures. The GNOME pictures use color bars in place of the numbered pattern. The label assertions are identical.

The first two candidate GNOME picture runs stopped before recording because the numbered pattern did not appear. The archive-save check passed in the first session.

The before pictures show the raw local identifier and upload controls. The after pictures show the local archive and Keep in archive.

## Kubuntu 26.04 Plasma

| Build | Commit | Qt probe | Recording encoder |
| --- | --- | --- | --- |
| Before `26.1228.11914~dev+gcbb2cc8b7e67` | `cbb2cc8b7e6776cc418895b3fdf23306ced6eec8` | hardware / Mesa Intel(R) HD Graphics 530 (SKL GT2) | vaapi / vah264lpenc |
| After `26.1228.11959~dev+gf29b76325cc8` | `f29b76325cc8487d7527f2ca15466e63f0cbda26` | hardware / AMD Radeon 740M Graphics (radeonsi, phoenix2, ACO, DRM 3.64, 7.3.6-300.fc45.x86_64) | vaapi / vah264enc |

The footer and destination popup were captured in light and dark themes for both routes. The popup frames show the portion inside the review window crop.

## Ubuntu 26.04 GNOME

| Build | Commit | Qt probe | Recording encoder |
| --- | --- | --- | --- |
| Before `26.1228.11914~dev+gcbb2cc8b7e67` | `cbb2cc8b7e6776cc418895b3fdf23306ced6eec8` | hardware / Mesa Intel(R) HD Graphics 530 (SKL GT2) | vaapi / vah264lpenc |
| After `26.1228.11959~dev+gf29b76325cc8` | `f29b76325cc8487d7527f2ca15466e63f0cbda26` | hardware / Mesa Intel(R) HD Graphics 530 (SKL GT2) | vaapi / vah264lpenc |

The footer and destination popup were captured in light and dark themes for both routes. The popup frames show the portion inside the review window crop.
