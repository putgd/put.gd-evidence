# Saved login after switching to Session only and back

For [put.gd-desktop #4300](https://github.com/putgd/put.gd-desktop/issues/4300) and its fix, [#4308](https://github.com/putgd/put.gd-desktop/pull/4308). Kubuntu container, Wayland, native package. The WebDAV destination and its login are made up. The check put the login into a private keyring under the name put.gd uses, then changed Credential storage from System keychain to This session only and back in the Settings page.

| Picture | Build | What it shows |
| --- | --- | --- |
| `before-fix-back-to-keychain.png` | nightly 26.1230.12459 | "None stored", and no Unlock button, although the login is in the keyring |
| `after-fix-back-to-keychain.png` | `b643ca3bf3` | "Locked in the system keychain", with Unlock saved credentials |
| `after-fix-unlocked.png` | `b643ca3bf3` | the login after a click on Unlock saved credentials |

`b643ca3bf3` is the head of #4308, `b9a821c3b7`, with the test map repair from #4309, which changes no app code.
