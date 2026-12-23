# Five small bugs, before and after on a real Plasma desktop

Tried on 2026-12-23 from 07:20 to 07:28 UTC on the lab's Kubuntu 26.04 machine: Plasma 6.6.7 on Wayland, one 1920 × 1080 screen at 100 %, Qt 6.10.2, Orca 50.3.

- **Before:** the nightly 26.1222.9898.
- **After:** the Ubuntu 26.04 package from [CI run 51269961201](https://github.com/putgd/put.gd-desktop/actions/runs/51269961201), commit `7f133d0d6dbb0bd722283399d08644fa52da0103`, SHA-256 `208e08fd30ee3c2d92af97ed1d208ed7e7217e6284e2eeca320b6e122d826b38`. This commit is the merge of the five pull requests at the heads below, not one of them alone.

| Pull request | Head | Issue |
|---|---|---|
| #3273 | `1b151ea18a747d188d2e0adc8968a71b064ed70a` | #3151 |
| #3277 | `7cda656b411e99dd9a9af285e4c31eaad543ae5c` | #2977 |
| #3278 | `13234089daa1b04518bd1a4a058a27c5abcf60ed` | #3106 |
| #3280 | `1ff17e97c54e100cbf49107591bdc00a76db649c` | #3174 |
| #3281 | `c9c447fb1521d34a36dc4caf407ad901e9c4705e` | #3223 |

Each try had its own home folder, message bus and settings. HTTPS went to a proxy that does not exist, so nothing reached Proton. The packages were unpacked, not installed. The keychain was a private gnome-keyring with made-up entries. A script worked put.gd through its accessibility interface and its command line, not with a mouse or keyboard. What Orca said comes from Orca's own log, with a silent voice.

## Results

| Issue | Before | After |
|---|---|---|
| #3151, removing one of two Proton Drive destinations | Its login and link password stay in the keychain. | Both are gone. The other destination's login and link password stay. Settings says that the sign-out wasn't confirmed, which is right, because Proton could not be reached. |
| #2977, a wrong folder in Settings → Save & share | Orca doesn't say the error. | Orca says "Archive settings require an absolute default folder and four category overrides." |
| #2977, a locked link and a failed deletion in History | Orca doesn't say the notices. | Orca says both. |
| #3106, focus on the backdrop color button | "Colors, button" | "Backdrop color, button". The second one is "Gradient end color" both times. |
| #3174, unlocking after a link, and after a deletion | The red notice stays, both times. | The notice goes, both times. |
| #3223, Package contents opened and the package saved | The window grows from 483 to 723 px and ends about 50 px below put.gd's window. | It grows to 640 px and ends inside put.gd's window. |

Orca said the wrong-folder error twice, 0.5 s apart. put.gd saves when typing pauses and again when the field is left, and both saves were refused.

## Not shown here

- Whether Proton accepts the sign-out. That needs a real login.
- The window behind the taskbar itself (#3223). In this run the nightly's window ended just above it. The issue has the case where it went behind.
- "Recording cancelled" in the hotkey editor (#2977): the private session has no hotkey service. Its automated test covers it.

## Pictures

- `locked-notice.png`, `locked-notice-deletion.png`: #3174
- `diagnostics-window.png`: #3223
- `proton-removed.png`: #3151
