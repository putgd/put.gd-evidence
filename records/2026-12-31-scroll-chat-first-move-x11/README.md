# Scrolling a page next to a changing chat on Plasma X11

Follow-up to putgd/put.gd-desktop#4154 and #3759. Two separate failures on a made-up Firefox page in a Kubuntu 26.04 Plasma X11 container. The native package was 26.1231.12739-dev+g491257334125, commit 491257334125505061313e7600c3bae540407488. Manual wheel, 100% scale, X11 capture, software rendering. The tracker at 3e95ba1e35c77495439a8ec635f877b0ed949b47 also reproduced both symptoms on the same inputs.

- article-expected.png and article-saved.png show the upper left of the article before capture and in the saved picture. Lines repeat in pieces without a warning. The result is 2,297 pixels high instead of 2,280.
- start.png and first-move.png are two reconstructed 1,620 × 892 inputs for that error. The article moves up 3 pixels and the chat advances one line. Use both at their original size in the order shown, 2,094 ms apart, with no wheel hint.
- chat-expected.png and chat-saved.png show the end of the chat and the column below it in another capture. The reference uses the closest complete chat frame. The saved picture contains broken pieces below the chat and put.gd warned about the result. The article was intact.
