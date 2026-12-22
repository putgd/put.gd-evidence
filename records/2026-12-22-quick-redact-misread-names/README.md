# Quick redact covers names, addresses and passwords the text engine misreads

Desktop check for put.gd pull request #2961 on Debian 13, KDE Plasma (Wayland), 1920x1080, December 22, 2026.

- `page.html` holds an inbox, a web server log, a list of hosts and a settings file. Every name, address, host and secret is made up. It was drawn by Firefox at 1920x960 and opened in put.gd's editor.
- One pattern was saved for **My redaction list** before the editor was opened: `\b[a-z][a-z0-9-]*(?:\.[a-z0-9-]+)*\.(?:corp\.invalid|example)\b`.
- In the editor, **Quick redact**, **All of these** was chosen with the mouse.

| Picture | Build | Result |
| --- | --- | --- |
| `desktop-before.png` | nightly 26.1222.9395, Debian 13 package | 82 marks. Readable: `nadia.quillfeather@harborpost.example`, `printer.hollis.example` in the last row, `API_TOKEN=…`. 20 log lines have their status and size covered. |
| `desktop-after.png` | 26.1222.9483-dev+g9b0d59a8bfe2, Debian 13 package from CI | 65 marks. All three are covered, and no log number is. |

`before-after.png` shows both with the four places outlined. The page was picked from several made-up pages because the text engine misreads all three on it: `harborpostexample` without its dot, `printer.hollis .example` with a space, and `API_T0KEN` with a zero.
