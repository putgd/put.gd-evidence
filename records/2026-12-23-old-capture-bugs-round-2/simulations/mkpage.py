from PIL import Image, ImageDraw, ImageFont
import glob
def raw(im,p): r,g,b=im.convert("RGB").split(); open(p,"wb").write(b"%d %d\n"%im.size+Image.merge("RGBA",(b,g,r,Image.new("L",im.size,255))).tobytes())
raw(Image.open("p100.png"),"p125.raw")
w,n=1280,100; im=Image.new("RGB",(w,n*40)); d=ImageDraw.Draw(im); f=ImageFont.truetype(sorted(glob.glob("/usr/share/fonts/**/*Sans*Regular*.ttf",recursive=True))[0],23)
for r in range(n):
    t=r*40; d.rectangle((0,t,w,t+39),fill=(round((.76+.16*(r%2))*255),212,247)); d.text((24,t+6),f"Synthetic row {r:03}",fill=(10,15,28),font=f)
    for b in range(10): v=20 if r>>b&1 else 247; d.rectangle((360+b*56,t+3,360+b*56+51,t+36),fill=(v,v,v))
    for c in range(max(19,(w-965)//16)):
        l=((r*571+c*941+r*c*47)%997)/997; d.rectangle((965+c*16,t,965+c*16+15,t+39),fill=(round(l*255),round((1-l)*255),79))
raw(im,"p100pc.raw")
