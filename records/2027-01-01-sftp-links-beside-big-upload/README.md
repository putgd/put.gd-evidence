# Screenshots get their link during a big SFTP upload (#4619)

put.gd with the change from put.gd-desktop #4619 (c651286a4c68da8cc4c3918156f8dfe51734b07a), the .deb from its CI run, Kubuntu 26.04, KDE Plasma (Wayland), in a container. The server, the files and the History rows are made up.

`links-beside-big-upload.png`: a 2.93 GB file goes to a server that signs in with an SSH key and stands at 25%. Two screenshots taken for the same server already say "Shared link", and the one above them, which is only saved on this computer, is done too. The failed rows counted at the top come from earlier tests that quit put.gd on purpose.

Before the change: `records/2027-01-01-sftp-key-waits-behind-big-upload`.
