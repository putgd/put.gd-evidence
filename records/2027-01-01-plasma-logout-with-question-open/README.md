# A logout waits two minutes when the review's discard question is open

Kubuntu 26.04, KDE Plasma on Wayland, in a lab container. Build 27.101.13209-dev of 529d2b1a1b4c9f845e8b341a25163df1813de872, which has the fix for issue 4609. The recording shows made-up text.

- `plasma-waits-after-the-question-closed.png`: 15 seconds after the logout was asked for with the question "Discard this recording and its edits?" open. Plasma has closed the question, the review is still open, and Plasma says it will log out anyway in 2 minutes.

The same on Plasma on X11 didn't wait.
