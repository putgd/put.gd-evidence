# Grey strips remain when a picture fades in during scrolling

A separate case from putgd/put.gd-desktop#3944. Firefox 162.0.2 in a Kubuntu Plasma Wayland container, 1920 × 1080 at 100%, kde-screencast, native DEB 26.1228.11914-dev+gcbb2cc8b7e67 from cbb2cc8b7e6776cc418895b3fdf23306ced6eec8. Private harness b3c5a0fd26bbe812d7e40f57bd557e3bb8f6726a, scroll_pane.fade3944.

The synthetic page places a 1360 × 480 illustration over a grey placeholder at page position (280, 1480). It fades from 0 to 100% opacity over 300 ms with CSS ease-in-out. The fade started when the top of the illustration was 251 px into the 892 px selection. The browser reported 19 animation frames before full opacity.

The independent test mouse turned the wheel 16 times in bursts. The user-driven capture finished with 155 placed frames, no skips, no mismatch and no recovery or order warning. The saved 1920 × 3600 image differed from the fully loaded browser reference at 7,760 pixels inside the illustration, all placeholder grey, and nowhere else.

[The saved image cropped to the illustration and adjacent rows](fade.png) shows the grey strips at both upper corners. All artwork and labels are synthetic.
