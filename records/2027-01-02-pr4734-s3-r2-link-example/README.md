# PR #4734 (#4698) — S3 and R2 link example slash

Before/after screenshots on Kubuntu 26.04 Wayland (`kubuntu` lab container, `ubuntu26.04` `.deb`, synthetic destinations with no credentials).

- **Before:** nightly `27.102.13383-nightly` (`a2babd702ef007879ae0da44bcc14093d03f8462`)
- **After:** PR #4734 (`fix/4698-s3-link-example`, `b499afc81d744b5901c4e950b87d6ddd9c8a3cf3`, CI run `53236362121`)

## Images

- `before-s3-public.png` / `after-s3-public.png` — Amazon S3 with `Folder in bucket` set to `draft/prefix`: `/draft/prefixScreenshot.png` → `/draft/prefix/Screenshot.png`.
- `before-r2-public.png` / `after-r2-public.png` — Cloudflare R2 with `Folder in bucket` set to `shots` and Link domain `https://pub-demo.r2.dev`: `/shotsScreenshot.png` → `/shots/Screenshot.png`.
- `before-s3-expiring.png` / `after-s3-expiring.png` — Amazon S3 with expiring links and `Folder in bucket` set to `shots`: `/shotsScreenshot.png?X-Amz-Signature=…` → `/shots/Screenshot.png?X-Amz-Signature=…`.
