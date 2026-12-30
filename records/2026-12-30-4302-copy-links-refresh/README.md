# Row menu in History after Copy links renewed an expired link

For issue putgd/put.gd-desktop#4302 and pull request putgd/put.gd-desktop#4316. Kubuntu 26.04, Plasma on X11, in a fresh lab container. The files are made up and the destination is a local S3 test server. The link of `harbour` was recorded as expired before History opened.

Steps in both pictures: select `harbour` and `desert`, use Copy links, then right-click `harbour`.

- `before-row-menu.png`: put.gd 26.1230.12459-nightly. The menu has no **Open in browser**, although the link was renewed.
- `after-row-menu.png`: a build of commit b8243d9d1e284e3641a1619885e4e04bfebbb3b4. The menu offers **Open in browser**.
