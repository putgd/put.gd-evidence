# Auto-scroll says "Nothing scrolled here" on Budgie after eight working wheel steps

For issue #2820. put.gd v26.1221.9027 (rpm) in a Fedora 45 Budgie (labwc) virtual machine, 1920x1080 at 100%.
A GTK text view and a Qt text view with 1500 numbered lines, each 1000 and 440 px wide, were captured with auto-scroll.
All four captures stopped with `pausedBy: no_movement` after eight wheel steps, although each step moved the page.

- `nothing-scrolled-here.png`: the screen when the GTK view stopped. The page is at line 32, the bar says "Nothing scrolled here".
- `gtk-wide.log`: put.gd's own log of that capture, without the lines for unchanged frames.
