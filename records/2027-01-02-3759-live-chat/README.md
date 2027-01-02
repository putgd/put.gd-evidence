# Live side chat scrolling capture before and after #3759

Issue: putgd/put.gd-desktop#3759
Fixture: synthetic `side_chat.html` ("Trail chat", 1620x2280 capture, `long_no_shared` mode with 22 chat updates)
Desktop: disposable lab `kde-x11` container

- `before-broken-chat.png`: nightly `27.102.13383` (`putgd:27.102.13383-nightly-ubuntu26.04`) — the "Write a message" input box is missing from its place beneath message 20 (split off to the bottom of the capture) and the capture finished with a mismatch warning. Crop `(1200, 0, 1620, 1600)`.
- `after-whole-chat.png`: commit `71ce035a6cd800d9e47bdb35b1e8922c0f6e271f` (CI build `53255678255`) — the opening chat snapshot (heading, messages 1–20, and intact "Write a message" box) is kept whole at the top with plain background below and zero warnings. Crop `(1200, 0, 1620, 1600)`.
