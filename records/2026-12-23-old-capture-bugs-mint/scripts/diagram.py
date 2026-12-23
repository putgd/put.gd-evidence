"""Made-up page for #1558: tall diagrams that Firefox scales down, one line of text between them."""
import random; from pathlib import Path; from PIL import Image, ImageDraw, ImageFont
d=Path.home()/"work/rt101/diagram"; d.mkdir(exist_ok=True); r=random.Random(1558); f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",30); h="<!doctype html><title>Diagrams</title><body style='margin:0;background:#fff;font:18px sans-serif'>"
for i in range(4):
    im=Image.new("RGB",(2300,4500),"white"); g=ImageDraw.Draw(im); y=10
    while y<4490:
        g.line((150,y,2250,y),fill="black",width=r.choice([1,1,2,3])); g.text((20,y),str(i*4500+y),fill="black",font=f)
        x=r.randrange(200,1900); g.rectangle((x,y+8,x+r.randrange(60,320),y+r.randrange(20,60)),outline=tuple(r.randrange(0,190) for _ in "rgb"),width=3); g.line((r.randrange(150,2200),y,r.randrange(150,2200),y+70),fill=(60,60,60),width=2); y+=r.randrange(45,110)
    im.save(d/f"{i}.png"); h+=f"<p style='margin:20px 60px'>Diagram {i}, made up for a test</p><img src='{i}.png' style='display:block;width:1501px;margin-left:60px'>"
(d/"index.html").write_text(h+"<p style='margin:40px 60px 400px'>End of the made-up page</p>")
