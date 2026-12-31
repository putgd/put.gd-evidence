# What a click on a notification opens on Omarchy, with the fix for #4457

put.gd-desktop commit 68d6a9e4c8d7395c592698af29b84336018cd611 (AppImage from GitHub's package build, run 52938745403) on Omarchy 4.6.3 with Hyprland, in a lab container. Test files went to a made-up S3 server on the same desktop. Each notification was clicked once with real mouse input on its title.

| Notification | What the click opened |
| --- | --- |
| "Finished with errors", with a Save diagnostics button, no put.gd window open | put.gd on History |
| "Upload complete" for two files, no put.gd window open | put.gd on History |
| "Upload complete" for two files, while put.gd's Settings were open | put.gd on History, in the same window |

No other program opened a window, and put.gd's window had the keyboard each time. The Save diagnostics button was clicked in a separate check and still did its work.

- `before-the-click.png`: the notification of the failed uploads.
- `after-the-click.png`: after the click on it.
- `after-the-click-with-settings-open.png`: after the click while Settings were open.

What the clicks opened before the fix: record `2026-12-31-omarchy-notification-click-opens-website`.
