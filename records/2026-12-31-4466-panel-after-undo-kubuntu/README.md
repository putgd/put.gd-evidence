# Image editor: the panel after undo

put.gd-desktop issue 4462, pull request 4466. Kubuntu 26.04, Plasma on Wayland, in a lab container, with real mouse clicks and a made-up shopping list.

Before: 26.1231.12790-nightly. After: 26.1231.12813-dev+g3c188b1e3864, built from the head of the pull request.

- `after-undo.png`: a blur changed to Pixelate, then a click on Undo. Before, the panel still says Pixelate and Block size. With the fix it says Blur and Blur radius.
- `size-after-undo.png`: then one click on +. Before, the mark turns back into blocks. With the fix it stays a blur.
