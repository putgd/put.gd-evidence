# Auto-scroll keeps the last rows on striped pages

[Issue #3121](https://github.com/putgd/put.gd-desktop/issues/3121). Both native DEBs ran in disposable Kubuntu Plasma Wayland containers at 100% scale. Firefox displayed synthetic numbered rows. Each screenshot is a crop of the saved capture.

- Before, 26.1228.11892-dev+g97a6dc4356ae (97a6dc4356ae4c4106b7146cf50d789237a2ef93).
- After, 26.1228.11893-dev+g18538bdb0ce7 (18538bdb0ce78aff02342633e02490b02ca0376d).

The stripes pictures start at row 46. In a 560 × 800 view, the baseline jumped from row 47 to 58 and saved 1,600 px. The fix kept all 2,000 px, including rows 48 through 57.

The end pictures start at row 90. In a 1,000 × 720 view, each wheel turn moved 208 px until only 160 px remained. The baseline stopped at row 95 and saved 3,840 px. The fix reached row 99 and saved 4,000 px.
