# A recording whose encoder refuses a picture (#4589, #4591)

Ubuntu 26.04 GNOME on Wayland in the container lab, Intel graphics, encoder `vah264lpenc`, 2026-12-31. The page on screen is made up for the test. After about 13 seconds of recording, a small library loaded into put.gd made the video encoder's `vaEndPicture` answer with an error; everything else on the card went on.

- `before-encoder-refuses.png`: nightly 26.1231.13023. "Finished with errors", and the recording is deleted. 2 of 2 tries.
- `after-encoder-refuses.png`: #4591 at 7a0b79837913a1ed0de3d2b4b204ce854c618f66. The clip so far is in the review, with the reason.
- `after-pipewire-restart.png`: the same build when PipeWire is restarted during the recording.
