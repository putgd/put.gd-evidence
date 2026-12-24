# Destinations list credential state on open (#3916)

Before and after screenshots in the same Linux Mint Cinnamon X11 guest with three synthetic S3 destinations (`Stored S3` with a keychain login, `No Creds S3` without credentials, and `Session S3` stored for this session only), captured after restarting put.gd and opening Destinations without selecting the second or third row.

- Before: nightly `26.1224.11448` (`before-unlocked.png`, `before-locked.png`)
- After: CI build `26.1224.11480~dev+g1d9e95446f87` from PR #3923 (`after-unlocked.png`, `after-locked.png`)
