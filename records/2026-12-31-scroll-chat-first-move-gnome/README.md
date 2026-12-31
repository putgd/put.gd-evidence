# A scrolling capture repeats the first line beside a live chat on GNOME Wayland

Reproduction for putgd/put.gd-desktop#4430. Firefox, 100% scale, Ubuntu 26.04 GNOME Wayland container, native DEB 26.1231.12739-dev+g491257334125 at 491257334125505061313e7600c3bae540407488. The page and all messages are invented. Manual wheel down, up, down, then Done.

- expected.png and saved.png show the same upper left region of the rendered page and the saved picture. The first line appears twice in the result. The picture is 2,301 rows high instead of 2,280.
- frame-0.png and frame-1.png are a minimal pair reconstructed from the rendered article and chat. Feed them at 0 and 861 ms, in RGB32 at 1,620 × 892, with no hint. The article moved 1 pixel and the chat changed once. Both the build above and 3e95ba1e35c77495439a8ec635f877b0ed949b47 count 22 pixels. If the rightmost 364 pixels stay still, both count 1.
