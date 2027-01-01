# Region capture on KDE Plasma Wayland keeps put.gd's own outline

Two region pictures taken by the same run on Debian 13 with Plasma on Wayland, from the DEB of 27.101.13266-nightly
(commit c0ff91e9d4794549ad4b5a336261ca7aae73a614), in a lab container. The page is a synthetic color pattern.

- `with-outline.png`: put.gd's selection outline, white and black, is in the picture along all four edges.
- `clean.png`: the same area taken a moment earlier, as it should be.
