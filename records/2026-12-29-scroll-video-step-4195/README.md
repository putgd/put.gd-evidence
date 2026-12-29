# Auto-scroll beside a playing video keeps lines in order

For [put.gd-desktop #4195](https://github.com/putgd/put.gd-desktop/issues/4195). Both PNGs show the same 1,000 × 800 crop starting 240 pixels down the saved picture. The release tracker builds received the same 578 reconstructed frames in a disposable lab container. This is a tracker replay of a synthetic Fedora 45 GNOME Wayland capture. The [original desktop pictures](https://github.com/putgd/put.gd-evidence/tree/f171cf22d10267afc53ff43ebda4b88d2ae4d586/records/2026-12-29-scroll-video-four-lines) show the live failure and hand-scrolled reference.

- [Before](before.png) at `76b7c564c72d50bca2a9128666d882db7954e293` placed a 17-pixel movement at 177, repeated lines 0017 through 0020 and saved 4,160 pixels of height.
- [After](after.png) at `6d8839b34e6450af0a5a34b004a8096919536de8` placed it at 17. Line 0021 follows 0020, the picture is 4,000 pixels tall and every pixel outside the playing video matches the reference.
