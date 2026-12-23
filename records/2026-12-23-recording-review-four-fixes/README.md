# Four fixes in the recording review, tried on a real desktop

2026-12-23, Fedora 45 GNOME (Wayland) on a physical machine, RPM from CI: `26.1223.10084-dev+geddd86ad91ad`. That test build holds the fixes of pull requests 3268, 3269, 3270 and 3271 together. The app ran with new, private settings folders, and the GIF limit was set to 4 s (normally 60 s). The clips show a generated test pattern. The buttons were clicked with real pointer input; the other steps went through the session interface.

- `gif-warning-before-any-edit.png`: a 6.6 s clip recorded as GIF, not edited. The length warning and its buttons show at once (issue 3085).
- `large-gif-no-size-warning.png`: the same with a 1600 x 900 region. Only the length is warned about, not the size (issue 3085).
- `warning-after-saved-copy.png`: half a second cut out, a copy saved as WebM, then GIF chosen. The warning shows, not the saved copy's line (issue 3086).
- `after-keep-the-first-4-s.png`: after a click on **Keep the first 4 s**. The clip is 4.0 s long and the saved copy's line is back (issue 3086).
- `still-showing-the-frame.png`: at 0:06.0 the recording's file was filled with rubbish, then the review went to 0:01.0. The message says "Still showing the frame from 0:06.0." (issue 3103).
- `after-retry-preview.png`: the file's content was put back and **Retry preview** clicked. The picture for 0:01.0 shows and the message is gone (issue 3114). A click while the file was still unreadable had kept the message.
