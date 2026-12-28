# Copy text across rows in a large table

This records the plain-table reproducer for [issue #3020](https://github.com/putgd/put.gd-desktop/issues/3020) and [PR #4067](https://github.com/putgd/put.gd-desktop/pull/4067).

The baseline was `143bce275a9126b0d042bce368f3c5ba0e2e99ee` (`26.1228.11897-dev+g143bce275a91`). The candidate was `171de071b28726a5fb14b321decfd89263ef8e23` (`26.1228.11900-dev+g171de071b287`). Both builds ran the OCR helper in Qt offscreen mode in an Ubuntu 26.04 Kubernetes container.

The two builds read the same 3840 × 2160 synthetic image rendered from the [pinned reproducer](https://github.com/putgd/put.gd-evidence/blob/f06603aa2785cd32fa138a823d60e16a0d3d2bfc/records/2026-12-22-issue-2852-copy-columns/pages.py). The screenshot shows the top of that image and the first nine lines returned for copying by PaddleOCR. The baseline starts down the first column. The candidate reads the first three rows across their columns.

![Source table and the first nine copied lines from each build](table-order.png)

PaddleOCR with ONNX Runtime 1.23.2 and Tesseract 5.5.0 each returned all 135 cells in row order for the plain, ruled, and zebra-striped versions on the candidate. The plain table was read down the columns by both baseline engines. The 15 control images per engine gave byte-identical text and word order on both builds.
