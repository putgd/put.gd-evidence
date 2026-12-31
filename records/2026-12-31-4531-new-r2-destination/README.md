# A new Cloudflare R2 destination without red errors (#4530), and the custom endpoint box (#4524)

Kubuntu 26.04, KDE Plasma on Wayland, in a lab container on 2026-12-31, with real mouse and key input. Names are made up. The address of the local test server and the bucket name are covered.

With the package CI built for pull request 4531 at ee9ea94178:

- `after-new-r2.png`: a new Cloudflare R2 destination right after it was added. Nothing is red.
- `after-wrong-account-id.png`: a wrong Account ID is still red, and the empty bucket below it isn't.
- Also seen: a correct Account ID clears the red. With a bucket the destination is saved. Emptying the bucket of the saved destination makes it red.

The picture from before the change is in [this record](../2026-12-31-new-r2-destination-red).

With the package CI built for pull request 4516 at b97222440f:

- `custom-endpoint-from-tray.png`: a saved destination with its own endpoint. The window was closed and opened again from the tray icon, and **Use a custom endpoint** is still ticked.

The box was also ticked after put.gd was restarted and its window opened from the tray, with the package of pull request 4531, which contains 4516.

Not tried by hand: a real Cloudflare account, and other desktops.
