# Screen recording bug hunt on Kubuntu 26.04 and Ubuntu 26.04 GNOME

Captured on nightly `26.1228.11926-nightly` (commit `eb1720651`) in disposable Kubernetes desktop containers (Kubuntu 26.04 Plasma Wayland and Ubuntu 26.04 GNOME Wayland) with synthetic content.

- `gnome-stop-sharing-error.png`, `gnome-stop-sharing-error-2.png`: clicking GNOME's top-bar Stop Screen Sharing indicator while recording a region or desktop fails with `Capture failed: Internal data stream error.` and discards the clip.
- `review-local-only-kubuntu.png`, `review-local-only-popup-ubuntu.png`: the recording review window displays `local · Local only`, `Destination: local`, `Not uploaded`, and an `Upload` button when configured for Local only.
- `history-cancel-recording-kubuntu.png`, `history-cancel-recording-ubuntu.png`, `history-cancel-reviewing-ubuntu.png`: History labels an active or reviewing screen recording with `Cancel this upload`, and one click discards the recording without confirmation.
