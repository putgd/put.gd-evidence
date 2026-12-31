# What a click on a notification opens on Omarchy

put.gd nightly 26.1231.12790 (AppImage) on Omarchy 4.6.3 with Hyprland, in a lab container. Each notification was clicked once with real mouse input on its title. The programs started afterwards, and the address they were given, were read from the process list. Uploads went to a made-up S3 server on the same desktop.

| Notification | Default action it offers | What the click opened |
| --- | --- | --- |
| put.gd, "3 files uploaded" | none | Chromium with https://put.gd/ |
| put.gd, one file uploaded, with a link | open in browser | Chromium with the uploaded file's link |
| put.gd, "Upload failed", with a Save diagnostics button | none | Chromium with https://put.gd/ |
| put.gd, "3 files uploaded", while put.gd's Settings were open | none | Chromium with https://put.gd/ |
| another program, "Lab Notes" | none | nothing |
| another program, "notes.example" | none | Chromium with https://notes.example/ |

- `before-the-click.png`: the notification of the failed upload.
- `after-the-click.png`: after the click on it.
- `after-the-click-with-put-gd-open.png`: after a click on "3 files uploaded" while put.gd's window was open.
