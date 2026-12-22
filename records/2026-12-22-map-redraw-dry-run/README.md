# Map results from put.gd-evidence: dry run of the nightly's own steps

The fetch and render steps of nightly.yml's `surface-map` job, taken from the workflow file and
run on a copy of the branch with the UI catalog of v26.1221.9025-nightly. Nothing was published.

- `dry-run.txt`: a healthy run against the real repository, a run without the evidence
  repository, a run in which the fetched results crash the build, and a batch dated in the future.
- `automation-tab.png`: the Automation tab with MADE-UP results from one good and one broken
  file. The new line is the one under "Last automated run"; the numbers above it are not real.
