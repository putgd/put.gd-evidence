# The review closes at a Plasma logout while its discard question is open

Pull request 4641 for issue 4640. Kubuntu 26.04, KDE Plasma on Wayland, in a lab container. Build 27.101.13225-dev of 4970363e73d575bf76adbdeaa47650d9e1722926. The recording shows made-up text.

- `question-open-before-logout.png`: the review asks whether to discard the recording.
- `only-the-other-window-holds-the-logout.png`: 18 seconds after the logout was asked for. The question and the review have closed; Plasma names only a test window that refuses to close.
- `logout-cancelled-review-back.png`: after Cancel Logout the review is back without the question.
- `after-logout-recording-kept.png`: the next login after a real logout with the question open.

Three logouts ended the session after 0.3, 0.4 and 0.3 seconds. Three cancelled ones brought the review back without the question.
