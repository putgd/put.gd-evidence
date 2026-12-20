# Choose a shortener for each public destination

These pictures show put.gd on Kubuntu 26.04 with Plasma Wayland. The original build came from c7564618736f5843b375cb9c4b93c45a2c62273d. The destination menu came from c11b8c73f708424a67603f532c22f893d6a96a8b. The Settings and History pictures came from a75f73fb5901ddbdcd432950d91205b3923cdf2c. The pictures use a disposable profile and synthetic files. put.gd’s editor added the labels and arrows.

The live checks below used development builds of [the shortener change](https://github.com/putgd/put.gd-desktop/issues/2788). They cover the link in History, the clipboard and the response from the short address. Published nightly acceptance is separate.

| Service | Target | Result |
| --- | --- | --- |
| Shlink | Local test server | 302 to the original |
| YOURLS | Local test server | 301 to the original |
| Kutt | Cloudflare R2 | 302 to the original |
| Bitly | Cloudflare R2 | 301 to the original |
| TinyURL | Cloudflare R2 | 301 to the original |
| Short.io | Cloudflare R2 | 302 to the original |
| is.gd | Backblaze B2 | 301 to the original |
| v.gd | Backblaze B2 | 200 with the original in the preview |

Kutt refused a loopback address. is.gd and v.gd refused the test bucket’s r2.dev address. A local test server accepted a connection and never answered. In all four cases the upload completed, the clipboard held the original address and History kept the result. The timeout was recorded as unknown. The server saw one attempt.

The eight test objects in R2 and B2 were deleted through History. No account details or private request data are included.
