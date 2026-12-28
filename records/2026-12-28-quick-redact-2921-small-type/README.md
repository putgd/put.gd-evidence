# Quick redact on small type: IPv6 addresses misread by the text engine and an email cut at its tag

Pictures for putgd/put.gd-desktop#4077 (IPv6 addresses) and putgd/put.gd-desktop#4079 (emails), both part of #2921.

- Before: nightly at `cbb2cc8b7e6776cc418895b3fdf23306ced6eec8`, package `26.1228.11914~dev+gcbb2cc8b7e67`.
- After: one package with both changes, `09e21c236a246cc14d2fcea86a81db9aeb0f41e4` and `6e0e2349c9bb00d436824843e3fa9868314ad7af` merged on the same nightly, `26.1228.11920~dev+g6773939a98ba`.
- Desktop: Kubuntu 26.04 container, Plasma on Wayland, default text engine (PaddleOCR).
- The made-up pages were opened in put.gd's image editor and Quick redact ran through the app's own `editor.apply` command, which calls the same function as the menu. put.gd took the pictures of the desktop.

| File | What it shows |
| --- | --- |
| `before-screen.png`, `after-screen.png` | The editor after Quick redact for IP addresses: 1 suggested redaction before, 4 after |
| `before-ip.png`, `after-ip.png` | The saved copies: 1 of 4 IPv6 addresses covered before, all 4 after |
| `before-email.png`, `after-email.png` | Quick redact for emails on a second page, saved copies: 9 of 10 covered before, all 10 after |

All names and addresses are made up.
