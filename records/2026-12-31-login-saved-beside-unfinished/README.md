# A login is saved beside an unfinished destination, after the change

put.gd-desktop pull request #4489 (issue #4487), package 26.1231.12858-dev built from 5c32b63e7, on Linux Mint (Cinnamon, X11) in a lab container. Made-up servers and logins. In every picture a Cloudflare R2 destination without an Account ID is waiting to be finished.

- `s3-saved-after.png`: Save to keychain worked on the finished S3 destination, and the window says "Credentials stored."
- `s3-test-after.png`: Test upload and link ended with an answer. The error is right: the small test server has no multipart upload.
- `google-cloud-storage-after.png`: a new Google Cloud Storage destination without a bucket. The line beside Save to keychain says "Enter a bucket name to finish setting up this destination."
