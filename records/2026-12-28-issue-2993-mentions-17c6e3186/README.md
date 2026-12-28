# Quick redact keeps dotted mentions readable

Issue #2993; PR putgd/put.gd-desktop#4071.

Before: b045dacb53a0a394f77aa11e1569fc2bef06214a.
After: 17c6e31863fec918b48db358f163636d472557a6.

Synthetic fixtures through the real OCR helper, matcher and markBoxes in disposable Kubernetes build containers. Qt offscreen, Qt 6.10.2, Tesseract 5.5.0, PaddleOCR through ONNX Runtime 1.23.2. No desktop session, renderer or encoder claim.

- before-chat.png / after-chat.png: PaddleOCR, 19 px DejaVu Sans, `thanks @milo.falcon, see you`. Before covers the mention and preceding word; after covers zero ink pixels.
- before-decorator.png / after-decorator.png: PaddleOCR, 19 px DejaVu Sans Mono, Python import and route decorator. Before covers the decorator and preceding word; after covers zero ink pixels.
- before-split-email.png / after-split-email.png: Tesseract, 19 px DejaVu Sans, made-up split email control. Both cover all 1,385 ink pixels. This example establishes preservation for this fixture; it does not claim perfect OCR across sizes or fonts.

The broader replay retained baseline misses in some literal-space email and small-type controls. No baseline-covered secret ink became exposed in the candidate replay. Raw OCR rows and operational logs remain private.

Current-head replay: 159 synthetic fixtures, two real OCR engines and two category profiles (636 profile results, 780 ink probes). All tested mention/decorator probes have zero covered pixels. Across 84 common baseline fixtures, no baseline-covered secret ink became exposed. The extra tight-gap fixtures also retain explicit OCR misses; they are not a claim of perfect recognition.

The exact-head dev Quick redact suite passed 1,571 Qt test cases with zero failures or skips. Full dev and sanitizer results are tracked separately on the PR.

The supplemental original Stripe-key replay still falsely covers publishable keys with Tesseract. These are reported as control failures, not passes. This change is scoped to email matching.
