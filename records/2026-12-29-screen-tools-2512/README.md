# Screen color picker and pixel ruler

Synthetic desktop checks for putgd/put.gd-desktop#2512 and PR #4125. All screenshots came from disposable Kubernetes desktops. The detail views were cropped in the containers at the original resolution.

- `before.png` shows the two reference colors, `#191919` and `#336699`, on Kubuntu Plasma Wayland without the tools. Build `26.1228.11914-dev+gcbb2cc8b7e67` at `cbb2cc8b7e6776cc418895b3fdf23306ced6eec8`.
- `plasma`, `gnome` and `budgie` show Kubuntu Plasma Wayland, Ubuntu GNOME Wayland and Ubuntu Budgie/labwc Wayland. Ubuntu 26.04 package `26.1229.11972-dev+gf71d8678d165` at `f71d8678d165f8c71984fd68278915535c09899d`.
- `cinnamon` and `hyprland` show Mint Cinnamon X11 using the Ubuntu 24.04 DEB and Omarchy Hyprland Wayland using the native Arch package. Both ran build `26.1229.11975-dev+gfac479cd8be3` at `fac479cd8be33c0ca29d5139f21b5ce468cf3f7f`, the same feature revision plus the package workflow patch in #4129.

Each desktop has a light and dark example of each tool. The picker shows its magnified sample, swatch, value and position. The ruler shows both endpoints, width, height and diagonal after the drag. Independent clipboard readers checked the results of real pointer and keyboard input.

On Plasma, the dark picker moved one pixel across the color boundary. The light picker and dark ruler show both units at 150%. The other single-display examples use 100%. `plasma-picker-hsl.png` shows the blue patch in HSL. `plasma-mixed-ruler.png` shows the 150% output at the end of a drag that started on a 100% output. Only logical pixels have a common scale across the pair.
