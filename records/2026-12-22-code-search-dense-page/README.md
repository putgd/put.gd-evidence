# A 4K page of dense text on which the search for QR codes takes all the time

`dense-4k-13px.png` is 3840×2160 pixels of random dictionary words in 13 px DejaVu Sans Mono, made for this measurement. It holds no code and nothing private.

The search for QR, Micro QR, Data Matrix and Aztec codes alone, with the options `src/ocr/CodeReader.cpp` uses, one run each on a 12-thread Ryzen 5 PRO 8500GE with ZXing 2.2.1:

| Page | Time |
| --- | ---: |
| 3840×2160, 10 px text | 64 ms |
| 3840×2160, 11 px text | 99 ms |
| 3840×2160, 12 px text | 123 ms |
| 3840×2160, 14 px text | 86 ms |
| 3840×2160, 13 px text (this picture) | 4,713 ms |
| 6000×4000, 13 px text | not done after more than 60 s |

On a four-core i5-6500T the whole recognition of this picture reached its 20 second limit.
