# Small bugs from the map tests: before and after

Real desktop runs on 2026-12-22. Before is the published nightly 26.1221.9027 (0dddb5d091ae). After is
26.1222.9267-dev+g2fa57ba3dbc3, a test build with the fixes of putgd/put.gd-desktop#2897 to #2901.

| Picture | Issue | Desktop |
| --- | --- | --- |
| crop-fields-before-after.png | putgd/put.gd-desktop#2857 | Aurora, KDE Plasma, Wayland (AppImage) |
| history-30-days-before-after.png | putgd/put.gd-desktop#2855 | Aurora, KDE Plasma, Wayland (AppImage) |

What a screen reader is given in Settings (putgd/put.gd-desktop#2862), same desktop, read over AT-SPI:

| Text on screen | 26.1221.9027 | Test build |
| --- | --- | --- |
| The update result | "Status" | the text on screen |
| "None recorded." | "Last unclean exit" | "None recorded." |
| "3 files · 0.03 MB · oldest record …" | "Log folder size, file count and oldest record" | the text on screen |
