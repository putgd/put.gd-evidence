# Quick redact covers the first word of the next sentence after an email address

Four made-up sentences at 16 px, Quick redact for emails only, in put.gd's image editor.

- Build: `26.1228.11920~dev+g6773939a98ba`, which has the source of `nightly` after putgd/put.gd-desktop#4077 and putgd/put.gd-desktop#4079.
- Desktop: Kubuntu 26.04 container, Plasma on Wayland, default text engine (PaddleOCR).
- Text: "Write to corin@example.org. Reply by Friday, please." / "The report went to diego.reyes@example.com. Lunch is at noon." / "Ask mei@example.net about the invoice." / "Send it to nadia@example.org, then call Tomas."

| File | What it shows |
| --- | --- |
| `next-word-covered.png` | The saved copy: "Reply" and "Lunch" are covered with the addresses before them |
| `editor.png` | The same in the editor |

All names and addresses are made up.
