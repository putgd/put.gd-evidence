# The nightly test report page

Pictures for [put.gd-site #67](https://github.com/putgd/put.gd-site/pull/67) and [#66](https://github.com/putgd/put.gd-site/issues/66), the page at app.put.gd/nightly-report.

Site commit `de4a79541a7ca72fad5c905e69d0a671489bd050`, taken by [this Check run](https://github.com/putgd/put.gd-site/actions/runs/52680520254) in headless Chrome on GitHub's Ubuntu runner. There is no desktop session. The time zone is America/Chicago, desktop is 1280 px wide and phone is 390 px wide.

These show the published record of 26.1229.12248, in which the Tray menu check failed on all eight desktops:

- `failure-dark-desktop.png`, `failure-light-desktop.png`: the whole page.
- `failure-dark-phone.png`: the whole page. `failure-light-phone.png`: its first screen.

These use a made-up record and a fixed clock:

- `late-dark-phone.png`: the daily run should have finished, but the newest nightly has no results.
- `out-of-date-dark-desktop.png`: the site hasn't refreshed the page since before the daily run.
- `destination-problem-dark-desktop.png`: a destination check failed after the nightly passed.
