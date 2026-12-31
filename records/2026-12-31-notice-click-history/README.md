# A click on a capture's notification, before and after #4533

Desktops of the container lab with made-up captures: Budgie and Plasma on Wayland (Fedora 45). In each run put.gd's window was closed, a capture of the whole screen was saved, and its "Saved locally" notification was clicked.

- `budgie-before.jpg`, `kde-before.jpg`: nightly 26.1231.12831. Budgie shows put.gd's Settings, Plasma nothing.
- `budgie-after.jpg`, `kde-after.jpg`: the package built from c9747f84ba08ca324f3b01137cb8e01602d1512e. History opens with that capture selected.
