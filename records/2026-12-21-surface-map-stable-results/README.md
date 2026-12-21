# Surface map with the results of stable v26.1221.9027

Pictures of the surface map page (map.put.gd) before and after it learned to read a stable
release's acceptance record. All four were rendered offline with
`tools/lab/surface_map/surface_map.py build` from the UI catalog of v26.1221.9025-nightly
and photographed in headless Chrome. The pink marks were added afterwards.

- `before-map.png`: the page as nightly `b1a45d2eb` draws it, with October results only.
- `after-map.png`: the same view from the pull request's branch.
- `after-checks.png`: the new Checks view with all 632 checks.
- `after-failed-control.png`: the details of one failed control.
