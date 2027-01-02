# Selection and recording bounds ring at fractional display scales (#4680)

Sanitized before/after crops from an Omarchy (Hyprland Wayland) Kubernetes lab container showing a synthetic solid `#c8d6e5` canvas.

- **Before:** nightly `27.102.13383-nightly` (`a2babd702ef007879ae0da44bcc14093d03f8462`)
- **After:** branch `fix/4680-ring-fractional-scale` (`27faf49de034b634ee1efbd5e31c865dc4b08117`, CI archlinux run `53251602227`)

## Images (4x nearest-neighbor zoom)

- `before-capture_150_right_edge.png` / `after-capture_150_right_edge.png`: Right 40x40 px edge of the 150 % scroll capture of `(41, 41, 867, 401)` (`1301x602` px). Before shows the 1 px dark grey hairline (`rgb(54, 54, 55)`) from put.gd's own selection ring in the rightmost column (`301/301` px); after is pure `#c8d6e5` (`0/301` bad).
- `before-ring_150_corner.png` / `after-ring_150_corner.png`: Screen capture (`grim`) of the top-right corner of the 150 % scroll selection ring at the same screen coordinates `(1344, 42, 40, 40)`. Before starts at `x=1362` (touching captured pixel `1362`); after starts at `x=1364` (1 logical px outward, 2 physical px clear).
- `before-rec_ring_150_corner.png` / `after-rec_ring_150_corner.png`: Screen capture (`grim`) of the top-right corner of the 150 % recording bounds ring and dim strip for `(41, 41, 501, 301)` at `(796, 42, 40, 40)`. Before starts at `x=813`; after starts at `x=815` (1 logical px outward).
- `before-ring_100_corner.png` / `after-ring_100_corner.png`: Screen capture (`grim`) of the top-right corner of the 100 % selection ring for `(40, 40, 500, 300)` at `(520, 20, 40, 40)`. Byte-for-byte identical (`x=540..542`, zero pixel movement at 100 %).
