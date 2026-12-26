# Working on put.gd evidence

This public repository holds sanitized test results and the tools that check and index them.

- [put.gd-desktop](https://github.com/putgd/put.gd-desktop) owns the app, builds and release decisions.
- [test-harness](https://github.com/putgd/test-harness) owns desktop checks, map generation and the [retention rules](https://github.com/putgd/test-harness/blob/trunk/docs/testing/evidence-retention.md).
- [lab](https://github.com/putgd/lab) owns Kubernetes jobs, the nightly controller and the [guide to running checks](https://github.com/putgd/lab/blob/main/docs/bug-checks.md).

Read the [record rules](README.md#rules) before publishing. Use the approved publisher and verify the committed files at their exact revision. Let the index workflow update the record list.

Keep the build, source, workload, desktop and session type with each result. Preserve failures and distinguish checks that could not run. Private diagnostic runs and deliberate faults stay private. Keep raw logs, credentials, host addresses, personal paths and unreviewed pictures out of this repository.

Use sparse checkouts for changes to the guides or validators. Run tests in the lab. Keep documentation changes separate from results and code.
