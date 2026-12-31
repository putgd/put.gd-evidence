# The Password field is hidden on the WebDAV destination page

Issue: found while using 26.1231.12790-nightly by hand for putgd/put.gd-desktop#4456.

Linux Mint 22 Cinnamon (X11) in a disposable container, the distro's Qt 6.4.2, the published `ubuntu24.04` packages. A made-up WebDAV server and a made-up login. Each picture is the Credentials card of the Destinations page, opened for the first time after starting put.gd.

| Picture | Nightly | What it shows |
| --- | --- | --- |
| `destinations-12657.png` | 26.1231.12657 (17804a7b23) | User, Password and Credential storage, each on its own row |
| `destinations-12790.png` | 26.1231.12790 (9a4f222d46) | "Password" drawn over "Credential storage", no password field, an empty strip at the bottom of the card |
| `destinations-12823.png` | 26.1231.12823 | the same as 12790 |
