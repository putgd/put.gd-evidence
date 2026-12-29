# Auto-scroll waits when a small movement looks like four more lines

For [put.gd-desktop #4195](https://github.com/putgd/put.gd-desktop/issues/4195). The two release tracker builds received the same 358 frames reconstructed from a synthetic Fedora 45 GNOME Wayland test in the lab. The pictures are matching 1,000 × 800 crops starting 240 pixels down. Video timing was inferred from the frame log and playback position.

- [Before](before.png) at `59659de4592effc9a670faeb6e6381f1430b8b2d` turned a 3-pixel step into 163. Line 0017 follows 0020 and the picture is 4,160 pixels tall.
- [After](after.png) at `f39e3965848741ee6daf673fc8ea94d35455a32a` skipped two ambiguous frames, recovered and saved 4,000 pixels. Line 0021 follows 0020. Every pixel outside the video matches the reference.
