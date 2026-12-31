# File windows that the automated checks don't find or can't use on Budgie, 2026-12-31

Pictures from the idle queue of putgd/lab, taken in containers with synthetic data when a check gave up.
Harness: putgd/test-harness 1ab38a545ab9fff0240867001dcb0a263c20d098.

| Picture | Desktop | Build | Check | What it shows |
|---|---|---|---|---|
| `budgie-wayland-save-window-open.png` | Fedora 44 Budgie, Wayland (labwc) | v26.1231.12896-nightly | `editor.mcp_editor` | The desktop's save window is open, with the right name and folder. The check says it isn't on the screen. |
| `budgie-x11-file-window-without-keyboard.png` | Ubuntu 24.04 Budgie, X11 | v26.1231.12934-nightly | `dialogs.edit_image_portal` | The desktop's file window lies in full view in front of put.gd, but is drawn as inactive. The check says put.gd covers it. |
