# Copy text keeps the space in SOUP IN

For putgd/put.gd-desktop#4330, the same 16 px Noto Sans page went through the English PaddleOCR engine at 684a9575675fbfe2b9361beda8e89cb51cd51bd9 and b568e9229f6f8641e19f1d614532d225a21f6974. The picture renders a line of each returned text with the changed words highlighted.

The synthetic pages were drawn in the Kubuntu lab image. The Ubuntu 26.04 build container ran recognizeImage with the bundled Tiny model files. No graphical session, clipboard or desktop interaction was tested. On 48 pages with 8,190 spaces in capitals, the engine left out 402 before and 42 after. Neither build added a space on these pages.
