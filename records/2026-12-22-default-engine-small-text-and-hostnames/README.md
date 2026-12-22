# What Copy text reads from a 3 px line and from hostnames

put.gd 26.1221.9027 (rpm) in a Fedora 45 Budgie virtual machine. Each page was given to both text engines with put.gd's own recognition call.

- `tiny-a.png`, `tiny-b.png`: two readable lines with a line of text 3 px high between them (Noto Sans). The default engine (PaddleOCR) also returns stray letters for the 3 px line. Tesseract leaves it out.
- `hosts-14.png` to `hosts-24.png`: five hostnames in Noto Sans Mono at 14, 16, 18, 20 and 24 px. The default engine puts a space after a dot in some of them.
- `paddle.json`, `tesseract.json`: the text returned for each page, with every word's box and confidence.
