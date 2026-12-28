# Quick redact and three-letter home logins

Synthetic evidence for putgd/put.gd-desktop#3841. These images show the same inputs before and after Quick redact. The replay used the real putgd-ocr helper and Quick redact matcher with Qt 6.10.2 offscreen in an Ubuntu 26.04 Kubernetes build container. Tesseract 5.5.0 read the paths as `/home/1liz/notes` and `/home/lLee/notes`. The images draw the masks returned by Quick redact.

- Baseline `4633c1748d8aa8670db6480785d5096932d0466e`. `before-liz.png` and `before-lee.png` show the paths that stayed readable.
- Candidate `374e3cfcd4a1504d81d9f4421d37c4c75d450582`. `after-liz.png` and `after-lee.png` show the same paths covered.
- `control-lea.png` shows the different account path `/home/lea/notes` with `lee` as the login. It stayed readable on both builds.
