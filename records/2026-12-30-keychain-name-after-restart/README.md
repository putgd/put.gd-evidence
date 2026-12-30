# Saved login not found after a restart between two storage switches

Put.gd nightly 26.1230.12459, native package, Kubuntu container, Wayland. The WebDAV destination and its login are made up. The check put the login into a private keyring under the name put.gd uses. In the Destinations page, Credential storage went from System keychain to This session only, put.gd was restarted, and Credential storage went back to System keychain. `back-to-keychain-after-restart.png` then shows "None stored", because the settings name another keychain entry than the one with the login.
