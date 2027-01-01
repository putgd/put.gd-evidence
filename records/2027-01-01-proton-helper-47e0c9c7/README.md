# Proton helper 47e0c9c7: small desktop and resource check (P6)

For put.gd-desktop #3310. The receipt is `tools/proton/native_relink/evidence/desktop-resource-47e0c9c7.json` there.

- **Build:** the published 27.101.13251-nightly (641b1694fbf0fa7204723ef48e4194afb7cdb8c1), Ubuntu 26.04 package
- **Helper:** `47e0c9c74cf0f5a41d056012e72ba93797c04feeb4793145f1f00165715cfd0a`
- **Desktop:** Kubuntu 26.04, Plasma 6.6.7 on Wayland, in one lab container with a virtual display. Not a physical desktop.
- **When:** 2027-01-01, 16:00 to 16:20 UTC (10:00 to 10:20 AM CST)

## With the real lab account

Signed in from 16:01 to 16:05 UTC: one sign-in, three made-up uploads, three links, one sign-out. All steps passed.

- An 8 MB file took 140 seconds through a local proxy that lets 62 kB/s out. It finished, and it was then shared, inspected
  and revoked.
- A 64 KB file with a link password, and a delayed picture of a made-up desktop, each with a link that was revoked.
- Each link was opened in a new browser profile without an account. Before the revoke the page showed the file, or asked for
  the password. After it the page said that the link was gone.
- The sign-out ended put.gd's session at Proton and deleted the login from the keychain.

Proton's share page answers HTTP 200 even for a link that never existed. So the HTTP status proves nothing about a link, and
these checks read the page instead.

Then the same put.gd sat idle, signed out: two windows of 301 seconds after 180 seconds of settling.

## Without an account

The 13 capture, batch and cancel cases and a private upload from the editor ran against a stand-in for the helper, with
put.gd's network cut. For that the checksum of the helper inside `/usr/bin/putgd` was replaced in the container; nothing else
was. These cases show put.gd's side only: starting, reusing and cancelling with a helper.

## Files

- `results-account.json`, `results-stand-in.json`: every step, as the script wrote it, without the names of the folders and
  the number of folders in the account
- `idle.json`: both idle windows
- `slow-proxy.json`: bytes through the slow proxy, by kind of host
- `installers.json`: the audit of the nightly's seven installers
- `scripts/`: the scripts. The part that typed the login into the browser is left out.
