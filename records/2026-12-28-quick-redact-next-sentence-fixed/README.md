# Quick redact leaves the next sentence readable after an email address

putgd/put.gd-desktop#4087, fixed in putgd/put.gd-desktop#4088. The same four made-up sentences at 16 px, Quick redact for emails only, in put.gd's image editor.

- Before: `26.1228.11920~dev+g6773939a98ba`, which has the source of `nightly` at `eb1720651`.
- After: `26.1228.11931-dev+gca41f3a031cf`, commit `ca41f3a031cfaeaa84f5ab8d82d73c255e347ca9`.
- Desktop: Kubuntu 26.04 container, Plasma on Wayland, default text engine (PaddleOCR).

| File | What it shows |
| --- | --- |
| `before.png` | The saved copy: "Reply" and "Lunch" are covered with the addresses before them |
| `after.png` | The saved copy: all four addresses are covered, "Reply" and "Lunch" stay readable |
| `after-editor.png` | The same in the editor |

All names and addresses are made up.
