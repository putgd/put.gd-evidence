# Scrolling captures of ten public pages with parts that stay in place (#2819)

**Question.** #2819 was shown on drawn test pages only. Does it happen on pages people really open?

**Tested.** put.gd 26.1223.10743-nightly (`0c2818e198c7dba1671bf5626025015fcb90e064`), the DEB from the releases page, SHA-256 `a6dfcf6f737b70bd98aac8205edd801ea128b6662f8a4ce01b8f1476ae7e4f47`, on 2026-12-23.

**Where.** A new Kubuntu 26.04 guest (Plasma on Wayland, 1920×1080, 100%, 4 processors, drawn in software) on nixos66. Firefox 157.0.1 (snap) and Google Chrome 159.0.8154.112. Chrome stands in for Chromium. A virtual machine shows what put.gd does with these pages; it says nothing about speed on real hardware.

**How.** The whole page area without its scroll bar was selected (1900×941 in Firefox, 1885×939 in Chrome). "By hand" is the guest's own mouse wheel in uneven bursts of 3 to 7 notches with one short look back. Every capture starts at the top and ends at the page's end or after about 15,000 px.

Each saved picture was compared with the screen: the page was scrolled again in half screens and photographed, and cells of 60×16 px were compared outside everything that is fixed or sticky (`scripts/judge.py`). Every difference, and all parts that stay in place, were then looked at by eye. Adverts and pictures that simply changed between the capture and the comparison don't count.

**Pages.** Picked before the first capture (`pages.json`). Replaced: The Verge (a sign-up layer locks the page). Not used as its spare: The Guardian and NPR (their headers scroll away), CNN (terms have to be accepted first), AP News (bot check). TechCrunch took the place.

## The 30 planned captures

One by hand and one with auto-scroll per page and browser. ⚠️ means that put.gd warned. **Bold** means that something of the page itself is hidden, repeated or missing.

| Page | What stays in place | Firefox, by hand | Firefox, auto-scroll | Chrome, by hand | Chrome, auto-scroll |
| --- | --- | --- | --- | --- | --- |
| [React docs](https://react.dev/learn/thinking-in-react) | header, two side bars | right | right | right | **strips of the header over a heading** and a line of text |
| [Kubernetes docs](https://kubernetes.io/docs/concepts/workloads/pods/) | header, two side bars | **a word cut** in the last line | right | – | – |
| [Bootstrap docs](https://getbootstrap.com/docs/5.3/components/navbar/) | header, two side bars | right | right | – | – |
| [Al Jazeera article](https://www.aljazeera.com/news/2026/12/23/israeli-attacks-kill-at-least-four-people-in-gaza) | header, cookie bar at the bottom, advert at the side | article right, scraps of the advert | article right, scraps of the advert | article right, scraps of the advert | stripes of the advert, **part of the page's footer gone** ⚠️ |
| [TechCrunch article](https://techcrunch.com/2026/12/23/cloudflare-reports-3000-jump-in-cyberattack-response-calls-in-december-as-ai-hacking-takes-off/) | header, share button | article right, then **stops** where the site loads the next one ⚠️ | right | – | – |
| [Keychron keyboard](https://www.keychron.com/products/keychron-q1-max-qmk-via-wireless-custom-mechanical-keyboard) | header, price bar at the bottom | **white blocks over headings and text**, ends at the shop's popup ⚠️ | **the same** ⚠️ | **the same** ⚠️ | **stops** after 1,659 px ⚠️ |
| [Framework laptop](https://frame.work/products/laptop13-diy-amd-ai300) | header, slideshow at the side, headings in the list | scraps of the slideshow | scraps of the slideshow, **a product name and price gone** | – | – |
| [Python source on GitHub](https://github.com/python/cpython/blob/v3.13.0/Lib/json/decoder.py) | header, file list | code right | code right | code right | **strip of the header over a line of code** |
| [Stack Overflow question](https://stackoverflow.com/questions/11227809/why-is-processing-a-sorted-array-faster-than-processing-an-unsorted-array) | header, side bar, cookie box | right | right | **a comment drawn twice** where an advert opened ⚠️ | **a name box over an answer** where an advert opened, stripes of an advert |
| [Python forum topic](https://discuss.python.org/t/pep-703-making-the-global-interpreter-lock-optional/22606) | header, timeline | right | **a few words covered** by the page's grey loading blocks | – | – |

- **Side bars and file lists.** They are in the picture once at the top and once at the end, as designed. GitHub's file list has a few loose icons below its first screen in all four captures.
- **React docs.** The live code previews were still loading in the Firefox captures, so they look patchy there.
- **Keychron.** The wheel first scrolls the product details beside the photo, about 1,525 px. So the picture is that much longer than the page, and the comparison allows for it (`shift`). The shop's sale popup opens after about half a minute, dims the page and stops it from scrolling. put.gd then says "Lost track of the page". That warning is about the popup, not about the white blocks above it.
- **TechCrunch.** put.gd lost its place while the site put the next article under the first one. Its bar said "Lost the page", but the scripted scrolling didn't go back as the bar asks.

`facts.json` has the numbers for every capture: saved and expected height, cells compared and different, and put.gd's own result.

## More captures, to see how often

| Page | Captures | Result |
| --- | --- | --- |
| Keychron, popup closed or not shown yet | 4: by hand and auto-scroll, Firefox and Chrome | all 4 damaged, full height, **no warning** |
| Keychron, header hidden, by hand, Firefox | 1 | damaged the same way |
| Keychron, bottom bar hidden, by hand, Firefox | 1 | no white blocks, but headings and text still missing and smeared |
| Keychron, both hidden, by hand, Firefox | 1 | the same as with the bar hidden |
| Framework, Firefox | 2 more by hand, 2 more with auto-scroll | scraps of the slideshow in all; pieces of the heading "System" in 1 of the 2 with auto-scroll |
| React docs, Chrome, auto-scroll | 2 more | parts of lines covered in both |
| GitHub, Chrome, auto-scroll | 2 more | the same line of code covered in 1; in the other only a few red dots beside it |

**Keychron's text doesn't move by itself.** I scrolled the page in four steps without a capture and photographed it for 3 seconds after each (`scripts/reveal.py`). Its headings and paragraphs stood still as soon as the page did, and no animation was running there. So the cause of that damage is unknown.

## Pictures

- `fig-keychron.png`, `fig-keychron-no-bars.png`: the page, and the same rows as saved
- `fig-framework.png`, `fig-framework-side.png`: the page, and the same rows as saved
- `fig-react.png`: the page, and the same rows as saved
- `fig-aljazeera.png`: the page's end, and the same rows as saved; `fig-aljazeera-side.png`: the advert's column higher up
- `fig-stackoverflow.png`: the page, and the same rows as saved

"The page" is put together from photographs of the guest's screen, taken after the capture.

`traces` has put.gd's own log of seven of the captures. Times in them are US Central. `scripts` has the programs that made and judged the captures.
