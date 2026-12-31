# PR #4398: Inline text box follows mouse-wheel pan (#4388)

- **Before build:** `origin/nightly` commit `83cb57cedcc1cd230cecac5da11dc6607f5bc0e5` (`26.1231.12682-dev+g83cb57cedcc1`)
- **After build:** PR #4398 (`fix/4223-editor-and-qr`) commit `c4f6c81e1fff7f3e22884f54af7385d222166d1d`
- **Environment:** Disposable Kubernetes container desktop `kde-x11` (KDE Plasma, X11 backend) on `lab74`, synthetic 1920x1200 grid image

## Images
- `before-editor-wheel-pan.png`: After scrolling 5 wheel notches down at 100% zoom, the open `Check alignment` inline text box stays stranded at row R7 while its amber anchor line stretches to the top of the canvas.
- `after-editor-wheel-pan.png`: After the same 5 wheel notches down, the open `Check alignment` inline text box moves smoothly with the image and stays attached to its anchor at row R4/R5.
