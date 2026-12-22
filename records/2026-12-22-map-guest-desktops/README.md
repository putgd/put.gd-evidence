# The map's checks in the Budgie and Ubuntu guests

put.gd 26.1221.9027 in disposable virtual machines on 2026-12-22, driven with a real mouse and keyboard.

- `budgie-scroll-paused.png`: Fedora 45 Budgie (rpm) at 1920x1080. A scrolling capture is paused by the mouse; the page, the region and the bar all fit on the screen.
- `budgie-undo-pass.png`: `editor.undo` on Budgie. The redaction is gone after Undo, and the saved picture is the original.
- `budgie-undo-failure.png`: the same check's deliberate failure. The redaction that Undo took away is put back before the picture is saved, and the check finds it there.
