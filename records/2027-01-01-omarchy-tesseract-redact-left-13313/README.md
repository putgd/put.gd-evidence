# Quick redact with Tesseract leaves a token and two card numbers readable on Omarchy (#2825)

put.gd 27.101.13313-nightly (commit 5459cf11ada979489b7df16683bc33cd41170c0a), pacman package, Omarchy (Hyprland, Wayland) in a lab container, 2027-01-01.

Each picture shows one line twice: on top as it is on the page, below as it is in the picture Quick redact saved. All tokens and numbers are made up.

- `token-left-readable.png`: a Slack-style token in 20 px JetBrains Mono. The black bars belong to the lines around it.
- `card-left-readable.png`: a card number in 11 px JetBrains Mono.

The check `text.redact_known` failed this way in 2 of 2 runs, always with Tesseract. With PaddleOCR, the default, all 439 private items were covered.
