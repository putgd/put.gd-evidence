# S3 credential Save names the missing fields

Evidence for [issue #4116](https://github.com/putgd/put.gd-desktop/issues/4116) and [PR #4117](https://github.com/putgd/put.gd-desktop/pull/4117). Every image shows a real click on **Save to keychain** with both fields blank on a disposable desktop. The destination uses a loopback S3 fixture and the pictures contain no credential values.

| Desktop and theme | Before | After |
| --- | --- | --- |
| Kubuntu 26.04, KDE Plasma Wayland, dark | [Before](before-kubuntu-dark.png) | [After](after-kubuntu-dark.png) |
| Ubuntu 26.04, GNOME Wayland, light | [Before](before-ubuntu-light.png) | [After](after-ubuntu-light.png) |

The before images use the native DEB from nightly source `cbb2cc8b7e6776cc418895b3fdf23306ced6eec8`, build `26.1228.11914-dev+gcbb2cc8b7e67`. The after images use the native DEB from `c4b453210ef775181323d43f55647890eca3e729`, build `26.1229.11965-dev+gc4b453210ef7`.

On both desktops, the fixed build named the missing field when only one was blank and named both when both were blank. All three refusals preserved credential state and added no entry to the Error log. On Ubuntu GNOME, the fixed build saved a complete pair to the disposable keychain, refused a later Save with the secret blank, and read the original pair back after a restart. The loopback server verified the credentials, served the test link and confirmed deletion. The Kubuntu keychain refused the separate complete-pair save control, so that run did not reach its connection test.
