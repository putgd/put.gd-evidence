from io import BytesIO
from itertools import groupby
from pathlib import Path
import subprocess

from PIL import Image

def marked(image, scale=1):
    left=image.width-round((1920-1552)*scale)
    positions=[]
    for y in range(130,995):
        rgb = [image.getpixel((x,y))[:3] for x in range(left-2,left+round((20 if scale>1 else 4)*scale))]
        if any(r>=180 and 45<=g<=196 and b+35<g for r,g,b in rgb):
            positions.append(y)
    starts=[]
    for _, values in groupby(enumerate(positions), lambda row:row[1]-row[0]):
        line=[y for _,y in values]
        if len(line)>=round(35*scale):
            starts.append(line[0])
    # The "Saved locally" notification has a horizontal blue timer line.
    # Only accept the known Plasma accent, and verify the put.gd title before clicking.
    blue_x=image.width-round((1920-1560)*scale)
    blue=[]
    for y in range(130,995):
        candidates=range(blue_x-20,blue_x+85)
        if sum(image.getpixel((x,y))[:3]==(61,174,233) for x in candidates)>=60:
            blue.append(y)
    for _, values in groupby(enumerate(blue),lambda row:row[1]-row[0]):
        ys=[y for _,y in values]
        if len(ys)>=2:
            starts.append(ys[0])
    return sorted(set(starts))

def clear(view, run, scale=1):
    for attempt in range(12):
        path=run/f"cards-{attempt:02d}.png"
        view.screenshot(str(path))
        with Image.open(path) as image:
            cards=marked(image,scale)
            if not cards:
                return attempt
            # Plasma's close target is 14 px above the orange warning divider.
            top=cards[0]
            x0=image.width-round((1920-1554)*scale)
            x1=image.width-round((1920-1760)*scale)
            close_x=image.width-round((1920-1869)*scale)
            close_y=top-round(14*scale)
            title=image.crop((x0,top-round(26*scale),x1,top-round(4*scale))).resize((500,66))
            buffer=BytesIO()
            title.save(buffer,format="PNG")
        output=subprocess.run(["tesseract","stdin","stdout","--psm","7"],input=buffer.getvalue(),
                              capture_output=True,timeout=8)
        normalized="".join(c for c in output.stdout.decode().lower() if c.isalnum())
        if "putgd" not in normalized and "notificationmanager" not in normalized:
            # At fractional scale OCR can misread the first glyph of put.gd.
            # Verify our known notification text before dismissing that card.
            with Image.open(path) as im:
                body=im.crop((x0,top+2,im.width-55,min(top+round(75*scale),im.height)))
                payload=BytesIO()
                body.save(payload,format="PNG")
            receipt=subprocess.run(["tesseract","stdin","stdout","--psm","6"],input=payload.getvalue(),
                                   capture_output=True,timeout=8)
            body_text=receipt.stdout.decode().lower()
            if not any(title in body_text for title in ("scrolling capture","saved locally","lost track of the page","unread notification","/usr/bin/kcmshell6")):
                raise RuntimeError(f"unknown visible card title at y={top}: {normalized}")
        view.click(round(close_x/scale),round(close_y/scale))
        import time
        time.sleep(.28)
    raise RuntimeError("could not clear owned put.gd cards")

if __name__=="__main__":
    import sys
    for item in map(Path,sys.argv[1:]):
        with Image.open(item) as image:
            print(item,marked(image))
