# Omarchy Folio file-list auto-scroll loses track on step 1

- Builds tested: `v27.101.13211-nightly` (`c2e08033a9`) and `v26.1231.13071-nightly` (pre-existing)
- Desktop: Omarchy (Hyprland Wayland, `image-copy` + `wlr-virtual-pointer`, `archlinux` pacman package)
- Synthetic content only: 150 varied-name synthetic files in a temporary folder opened in Omarchy's default Folio file manager.

## Images

- `folio-before-autoscroll.png`: Folio file-list column (`250x920` logical px) immediately before starting Auto-scroll.
- `folio-after-lost-track.png`: After 1 wheel notch scrolled rows 001–002 off the top, Auto-scroll lost track (`skipped no_match` / `contradicted` / `ambiguous`, `pausedBy: lost`, `placed: 1`).
