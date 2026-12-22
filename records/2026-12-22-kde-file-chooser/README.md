# Choosing a file in KDE's file chooser, before and after the test driver was fixed

put.gd `v26.1221.9025-nightly` (AppImage) on Aurora KDE Wayland, 22 December 2026, map check "Edit an image file".
Before: the driver typed the whole path in the location bar, so Return only opened the folder and no file was chosen.
After: it types the path in the Name field. The image opens in put.gd's editor.
