# Quick redact with Tesseract: leftovers before and after the #2825 fix

Quick redact and the check before an upload left parts of private text readable when Tesseract was the text reader. This record holds the numbers and the picture for the fix.

Every address, number and token on these pages is made up.

## What was compared

- Before: nightly `3c0fe347b`. After: the same commit with the fix to `src/editor/QuickRedact.cpp`.
- Text reader: the `putgd-ocr` of nightly 26.1222.9658 for Ubuntu 24.04, with Tesseract 5.3.4 or PaddleOCR, in an Ubuntu 24.04 container that sees four processors.
- The fix changes only how the recognized words are matched, so each page was read once and both matchers got the same words.
- An item counts as left when any pixel of its text is outside every mark.

This is not a desktop run. That run is a separate step.

## Items left readable, Tesseract

| Pages | Before | After |
| --- | --- | --- |
| Fresh random tokens, measured once with the final code (`test3`, `test4`, `held3`) | 6 of 1,216 | 3 of 1,216 |
| Fresh random tokens, first set (`test1`, `test2`, `held2`) | 4 of 1,216 | 2 of 1,216 |
| Random tokens used while writing the fix (`dev1` to `dev6`, `held`) | 14 of 3,040 | 3 of 3,040 |
| Published `redact-*` pages, whole and cut to 1920×1080 | 14 of 816 | 4 of 816 |

The first fresh set showed one mark too many on a page of look-alikes: a long word in capitals that begins with `AKTA`. The rule for access key IDs was tightened, and the second set was made after that.

## Ordinary text covered, Tesseract

| Pages | Before | After |
| --- | --- | --- |
| Ordinary text without private items (`neg`) | 0 px | 0 px |
| Look-alikes: paths, commit hashes, long identifiers, number tables, base64-like file names (`alike-final2`) | 91,306 px | 91,306 px |
| Same, first set (`alike-final`) | 97,115 px | 97,115 px |
| Sentences around each item (`held3`) | 112,750 px | 112,963 px |
| Same, first set (`held2`) | 112,288 px | 112,809 px |

The extra pixels in the sentences are the words right after a token, such as "(expires next week)". They are covered with the token as they already are elsewhere, now also for tokens that were missed or cut short before.

## PaddleOCR

Unchanged on every set: 8 of 816 left on the published pages, 20 of 1,216 on the first fresh set, 10 of 304 on `held`, and the same ordinary text covered.

## Files

- `before-after.png`: five items as on the page, as covered before and as covered after.
- `pages/`: the scripts that draw the pages. `gen_more.py` takes the seed base: 1000 to 6000 for `dev1` to `dev6`, 11000 and 12000 for `test1` and `test2`, 910000 and 920000 for `test3` and `test4`. `gen_alike.py` takes the seed: 97 for `alike-final`, 1009 for `alike-final2`. `gen_held.py`, `gen_held2.py` and `gen_held3.py` have theirs inside.
- `measure.py`: runs `tools/lab/redact_fuzz/driver.cpp` on the pages and counts what is left.
