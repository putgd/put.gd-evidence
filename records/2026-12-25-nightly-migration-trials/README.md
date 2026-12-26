# Kubernetes desktop trials before the nightly switch

The lab tested v26.1225.11794-nightly at build 8dd91cc1a5889030fa2eb70e3f60c8d0f8a58033 in Kubernetes desktop containers. Each trial ran 15 local checks on each of eight desktops. These early trials exclude the two recording checks and the six live destinations. The later scheduled record covers those checks.

Checks in order: idle_memory, region_upload, window_desktop, recording_upload, edit_upload, link_browser, history_delete, auto_copy, upload_clipboard, copy_image, survives_exit, file_manager_upload, window_recording, tray_menu, copy_text. A plus means passed, a minus means failed and a question mark means not run. Parentheses show first and final attempts for a retried check.

## 2026-12-25T20:37:35Z

Driver 24df4c093bf16bb5f705956d2b753676cc4493eb

~~~
ubuntu (ubuntu26.04) (?+)(?-)(?+)(?+)(?+)(?+)(?+)(?+)(?+)(?+)(?+)(?+)(?+)(?+)(?+)
kubuntu (ubuntu26.04) +++++++++++++++
mint (ubuntu24.04) +++++++++++++++
gnome44 (fedora44) +++++++++++++++
budgie (fedora45) +++++(??)(??)++++++++
aurora (appimage) ++++++(-+)++++++++
omarchy (appimage) +++++++++++++++
nixos-hyprland (appimage) (?+)(?+)(?+)(?+)(?+)(?+)(?+)(?+)(?+)(?+)(?+)(?+)(?+)(?+)(?+)
~~~

## 2026-12-25T21:11:13Z

Driver 8c7a5e5149a83cea498d66b994abd39fb1b6073f

~~~
ubuntu (ubuntu26.04) +++++++++++++++
kubuntu (ubuntu26.04) +++++++++++++++
mint (ubuntu24.04) (?+)(?+)(?+)(?+)(?+)(?+)(?+)(?+)(?+)(?+)(?+)(?+)(?+)(?+)(?+)
gnome44 (fedora44) +++++++++++++++
budgie (fedora45) +++++++++++++++
aurora (appimage) +++++++++++++++
omarchy (appimage) +++++++++++++++
nixos-hyprland (appimage) +++++++++++++++
~~~

## 2026-12-25T21:29:56Z

Driver 721000a3720ce2d68201c2433219b0ab53ff6d72

~~~
ubuntu (ubuntu26.04) +++++++++++++++
kubuntu (ubuntu26.04) +++++++++++++++
mint (ubuntu24.04) +++++++++++++++
gnome44 (fedora44) +++++++++++++++
budgie (fedora45) +++++++++++++++
aurora (appimage) +++++++++++++++
omarchy (appimage) +++++++++++++++
nixos-hyprland (appimage) +++++++++++++++
~~~
