# Restore the original replay directory

[replay.tar.gz](replay.tar.gz) contains the full offline replay directory for [PR #2805](https://github.com/putgd/put.gd-desktop/pull/2805) at `263d3d6fafeba1eef7c8d3f128fe45732b0525c5`. It preserves the individual session logs, comparison tables, rerun helpers and original checksum manifest. The [record summary](README.md) also links the original input generator and base results.

Copy the archive and [its checksum](replay.tar.gz.sha256) to a fresh directory and run the following commands.

```sh
sha256sum -c replay.tar.gz.sha256
tar -xzf replay.tar.gz
(cd replay && sha256sum --quiet -c SHA256SUMS)
```

The original manifest covers 1,355 files. The other two files in the archive are the manifest itself and the input verification marker. The 648 fractional comparisons are in `replay/check263d3d6fa/compare.csv`, and the 216 whole-scale controls are in `replay/whole/checks.csv`. The recovery results are in `replay/evidence/recovery.log`.
