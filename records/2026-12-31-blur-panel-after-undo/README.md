# The blur panel keeps the old style after undo

Found while using 26.1231.12790-nightly (built from 9a4f222d46) by hand on Fedora 45 GNOME Wayland, in a disposable container. All names and addresses are made up.

- `panel-after-undo.png`: the image editor after a blur was switched to Pixelate and then undone with Ctrl+Z. The mark in the image is a blur again. The panel says "Blur" at the top, but still shows Pixelate as the style, "Block size", and the warning about pixelated text.
