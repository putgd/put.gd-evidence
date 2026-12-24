# A failed save's notification in Plasma 6.3's list

- Desktop: Debian 13, KDE Plasma 6.3 (Wayland), in a virtual machine, 1920 × 1080.
- Build: nightly 26.1224.11604, installed from its DEB.
- Date: 2026-12-24.

| Step | What happened |
| --- | --- |
| A picture can't be saved because of its folder | The popup has the button "Save diagnostics for this upload" (`1-popup-with-its-button.png`) |
| Nobody touches the popup, and it goes by itself. Then Plasma's list of notifications is opened | The notification is in the list, without its button (`2-in-the-list-without-its-button.png`) |
| For comparison, the test itself sent a notification with the same button and the hint `resident`, and waited until its popup was gone | In the list it still has its button (`3-the-same-sent-as-resident.png`) |
