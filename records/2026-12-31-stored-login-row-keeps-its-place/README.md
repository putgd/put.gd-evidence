# The Stored login row keeps its place while put.gd checks the keychain

For putgd/put.gd-desktop#4367 (issue #4366). Kubuntu 26.04 (KDE, Wayland) in a lab container. Everything shown is made up.

Each picture shows a WebDAV destination just after it was opened, before put.gd knows which login is stored. That moment normally lasts a fraction of a second, so put.gd's background process was held still for the picture.

- `before-dark.png`, `before-light.png`: package from CI run 52848910358 (commit 0f67e763b03445673d5d4ebfd603d90a1ec605f0, before the fix). The row is missing and everything below it sits 52 px higher.
- `after-dark.png`, `after-light.png`: package from CI run 52867882178 (commit c505929f10f5b491cfc611ff192d5171c0d4badf, the first version of the fix). The row says "Checking…" and nothing moves when the answer comes.
