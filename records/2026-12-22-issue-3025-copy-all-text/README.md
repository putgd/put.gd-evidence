# Copy all text in the editor on a tall page with two columns (issue #3025, PR #3038)

22 December 2026. The change under test is commit 01973d63c05380c461caa1d1e0eb88df2298d903.

Linux Mint 22.3, Cinnamon on X11, AppImages from CI, the default text engine and the
[published two-column test page](https://github.com/putgd/put.gd-evidence/tree/dc524bf1619c851ddf96ff2af75afc5ddf840ef8/records/2026-11-13-issue-1428-final-357210d2-measurement/columns)
(45 lines on each side). Each run started put.gd with empty settings, copied the page's text with
Copy text, opened the page in the editor, ran Copy all text, and copied a selection from the first
word of the left column to the end of its second line. Another program read the clipboard each time.

| Build | Runs | Copy all text | Same as Copy text | The selection |
| --- | --- | --- | --- | --- |
| Before: PR #3007 without this change, 26.1222.9570, merge commit d5991195dd1fcffa6c6a296bc45066626b673ed4 | 1 | 45 lines, each with both columns | No | `LEFT LINE 000 RIGHT LINE 000`, then `LEFT LINE 001` |
| After: PR #3038, 26.1222.9581, merge commit 7020a6e18d35275f8dd73afa972d3c8679ffddcf | 3 | All 90 lines, left column and then right, in every run | Yes, byte for byte | `LEFT LINE 000`, then `LEFT LINE 001` |

- `copy-all-before.txt` and `copy-all-after.txt`: the clipboard after Copy all text. The three
  runs with the change gave the same text.
- `copy-from-region-after.txt`: the clipboard after Copy text on the same page.
- `desktop-receipt.json`: the four runs. In the run before the change, `columnChanges` is 0 only
  because it looks at the first word of each line.

Both builds read a few zeros as the letter O.

A first attempt at the run before the change stopped at a screenshot step of the test script, after
the text had been copied. That step was replaced and all four runs here are from the second attempt.
