# Whole-screen Konsole scrolling capture at 200 % (#4674)

Sanitized before/after crops from a Kubuntu 26.04 (Plasma Wayland, 200 % scale, virtual `1920x1080` display) Kubernetes lab container showing a synthetic ANSI compiler log in maximized Konsole (`1920x7500` saved capture).

- **Before:** nightly `27.102.13383-nightly` (`a2babd702ef007879ae0da44bcc14093d03f8462`)
- **After:** branch `fix/4674-konsole-whole-screen` (`98cd47cc55b0deaa01252a117114c3ab9a3f5788`, CI `ubuntu26.04` run `53256069977`)

## Images (crop `(776, 2598, 520, 260)`: left = Auto-scroll, right = by-hand reference)

- `before-konsole-200.png`: On nightly `27.102.13383`, Auto-scroll (left) erases the bottom of the letter `e` in `ter_invoice.cpp.o` (4 damaged 8x8 blocks in every one of 5 Auto-scroll runs; `0 right, 5 wrong without warning`), while scrolling by hand (right) keeps every letter whole.
- `after-konsole-200.png`: On `98cd47cc55b0`, Auto-scroll (left) matches the by-hand capture (right) pixel-for-pixel across all 7,500 rows (`5 right, 0 damaged blocks` across 5 Auto-scroll runs).
