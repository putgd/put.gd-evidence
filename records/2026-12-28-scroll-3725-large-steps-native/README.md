# Large-step scrolling beside a changing side panel

Issue putgd/put.gd-desktop#3725; PR #4074. These six unedited saved scrolling-capture PNGs show synthetic browser content only. Every image was visually inspected. No private run logs or archives are published.

Before: app commit `298d3de0954a726d3c2ee51df117ec132c7ca8e7`, build `26.1228.11906-dev+g298d3de0954a`.
After: app commit `8da4d97762c0c18d967d036d15b1e2aa454cbf37`, tree `556c9ada4194444eeb7e927566cf136a43b073ee`, build `26.1228.11911-dev+g8da4d97762c0`.

Both builds ran inside disposable Kubernetes Kubuntu Plasma Wayland containers on Ubuntu 26.04, using the actual app scrolling-capture session and its saved History image in native Firefox. Qt used Wayland; the separate Qt GL renderer probe reported AMD Radeon 740M hardware rendering. That probe does not establish Firefox's renderer. Still-image capture does not exercise an encoder.

| Files | Step | Non-white scrap pixels before / after |
|---|---:|---:|
| before-left160.png / after-left160.png | 160 px | 16728 / 0 |
| before-right180.png / after-right180.png | 180 px | 58080 / 0 |
| before-right270.png / after-right270.png | 270 px | 14328 / 0 |

The first image in each pair has torn pieces down the side column. The second has a clear measured middle column and keeps the initial slideshow/advert image. Full images also retain existing partial caption remnants in the initial and final viewports; those regions are outside the scrap metric. The metric counts pixels with any RGB channel below 245 in the side column below the first viewport and above the final viewport: x=24..335 on the left or 624..935 on the right; y=viewport height..(21*step-1). The viewport is 560 px high for 160/180 and 840 px for 270. No cropping or retouching was applied.

Main text has zero exact RGB differences from the browser reference in every case. Every pixel in the last 120 rows is RGB-identical to the checksum-bound baseline capture. The left160 baseline already has 8000 footer/source differences, retained by the fix; right180/right270 have zero. This is zero regression against baseline, not a claim that the preexisting left footer defect is repaired.

The two normal 80 px controls improve from 21760 / 21904 scrap pixels to 176 / 176; both retain preexisting footer/source differences (10608 / 10616) without any changed footer pixels. The normal-step images are not included in this record.

The dedicated private native harness at `9bab7132f752d4a7fe97c0dc3b843ea5be263556` drives the same synthetic HTML, 21 requested scroll steps and final capture for the comparison. The exact-head native receipt verifies saved-image checksums, dimensions, source identity and footer-baseline inputs. Raw receipts stay private. The historical 213-recording corpus is unavailable in Kubernetes and was not run.
