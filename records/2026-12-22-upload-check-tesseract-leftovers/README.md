# What the check before an upload leaves readable with Tesseract

The 24 published redaction pages (made-up text only) were uploaded one by one to a local S3 server on Linux Mint 22.3, Cinnamon X11, with the published nightly 26.1222.9658 `.deb` (commit 9d59db7c1). All five kinds were on Warn, the text engine was Tesseract, and each question was answered with Redact and upload. The bytes on the server were compared with the page.

14 of 816 items were left, on 13 pages: seven access key IDs, four Slack tokens (only the first letters), two GitHub tokens and one card number.

`left-by-tesseract.png` shows four of them, the original above and the uploaded picture below, enlarged four times. The captions were added.

The checks are `albums.known_pages`, code f4c7adbba, and a second upload of the same 13 pages, code ac0f56eb4, that kept the pictures.
