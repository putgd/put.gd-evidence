# Four scrolling capture faults with the test build of #2963

#2963 fixes captures that start with an empty picture. These runs show that four other faults are still there with it, as expected: it isn't meant to fix them.

- Build: 26.1222.9448-dev (`f5c0cdd2eafcb011c961968f866c06e0297522cd`), the test build of #2963. The running put.gd reported this version in each run.
- Desktop: Kubuntu 26.04, KDE Plasma on Wayland, a physical lab machine at 100% scale, with a real mouse wheel and pointer. Browser: Firefox.
- Date: 2026-12-22 (UTC).

The page is made up: numbered rows, a bar code per row, and coloured squares. In each picture the page is on the left and what put.gd saved is on the right. The fault is framed in orange.

- `2819-sticky-torn-columns.png`: a page with a fixed header and footer, scrolled by hand.
- `2829-row-99-after-38.png`: the scrollbar was dragged far down and put.gd didn't notice the jump.
- `2872-rows-13-19-above-row-0.png`: put.gd noticed the jump, the scrollbar was dragged back, and the capture went on.
- `2821-stripe-full-screen.png`: a region that fills the screen.
