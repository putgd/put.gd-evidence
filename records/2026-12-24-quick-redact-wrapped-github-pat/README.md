# Quick redact leaves wrapped GitHub fine-grained token tail readable in git remote output

- **Build:** `putgd-26.1224.11138-nightly-x86_64.AppImage` (`v26.1224.11138-nightly`, commit `5255eea91f`)
- **Host:** `nixos66` (NixOS 26.11, Hyprland Wayland, 1920x1080)
- **OCR engine:** PaddleOCR (default)
- **Data:** 100% synthetic, made-up tokens and repository paths only

## What is shown

Both images stack the original Kitty window capture above the actual saved PNG after running Quick redact with all built-in categories (`email`, `phone`, `ip`, `card`, `key`, `name`).

- `wrapped-github-pat-150pct.png`: 150% display scaling (`917x474` physical window). Line 1 of the wrapped `git remote -v` URL is covered, while 30 characters of the made-up fine-grained token tail before `@github.com` stay readable on line 2.
- `wrapped-github-pat-100pct.png`: 100% display scaling (`931x496` physical window). Both `(fetch)` and `(push)` wrapped `git remote -v` lines leave 17 characters of the made-up token tail readable on line 2.
