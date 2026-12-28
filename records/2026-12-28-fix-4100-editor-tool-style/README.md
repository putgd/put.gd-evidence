# Fix #4100: Keep each editor tool's style when selecting or editing a mark

Sanitized after screenshots from Kubuntu 26.04 (KDE Plasma Wayland) running branch `fix/editor-selection-style-4100` (`0689dda670254aba3ce31b424afca371eacdf386`, package `putgd_26.1228.11959~dev+g0689dda67025_amd64.deb`).

- `after-highlight-stays-yellow.png`: After clicking an existing red rectangle while on Highlight, the next highlight still draws yellow (`#facc15`).
- `after-arrows-stay-red.png`: After clicking a yellow highlight and after clicking a black redaction box while on Arrow, new arrows still draw red (`#dc2626`).
- `after-edit-selected-keeps-tool-color.png`: After choosing blue on Arrow with nothing selected, drawing an arrow, and recoloring that selected arrow green, the next arrow still draws blue (`#3b82f6`).
