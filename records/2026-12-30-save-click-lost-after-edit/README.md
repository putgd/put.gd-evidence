# SFTP: a click on Save right after a changed folder does nothing

Kubuntu (KDE, Wayland) in a lab container, 2026-12-30, with the Ubuntu 26.04 package built by GitHub from
`f9e32a72e6cf0418fc6e97c4b83b281063fb2492`. The SFTP server, accounts, key and password were made up for this run and ran in
the same container.

- `save-lost.png`: some seconds after "Use for this session" was clicked, 0.8 s after the last letter in Folder on server. The
  password is still typed in and wasn't stored, and put.gd says nothing.
