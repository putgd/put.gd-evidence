"""Pages of ordinary text that looks like keys but holds none: gen_alike.py OUT SEED. Everything is made up."""
import json,random,string,sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
W='amber anchor basin beacon birch border bridge canvas carbon cedar cellar copper coral cotton delta drift ember fabric falcon fennel garden glacier harbor hazel island jasper kettle lagoon lantern ledger maple marble meadow mirror nickel orchard oxide pebble pepper plaza quartz ribbon river saddle silver summit timber tunnel velvet walnut willow window'.split()
def lines(r):
    w=lambda:r.choice(W); W2=lambda:w().capitalize(); d=lambda n:''.join(r.choice(string.digits) for _ in range(n)); hx=lambda n:''.join(r.choice('0123456789abcdef') for _ in range(n))
    al=lambda n:''.join(r.choice(string.ascii_letters+string.digits) for _ in range(n)); up=lambda n:''.join(r.choice(string.ascii_uppercase) for _ in range(n))
    cols=lambda *c:'\t'.join(c)
    return [
     f'/home/{w()}/projects/{w()}-{w()}/build/{w()}_{w()}_{d(4)}.cpp:{d(3)}',
     f'/usr/lib/x86_64-linux-gnu/{w()}/plugins/lib{w()}{w()}.so.{d(1)}.{d(2)}.{d(1)}',
     f'C:\\Users\\{w()}\\AppData\\Local\\{W2()}{W2()}\\Cache\\{w()}-{d(6)}.tmp',
     f'The regression came in with commit {hx(12)} and was reverted by {hx(8)} on Tuesday.',
     f'See commit {hx(40)} for the first version of the {w()} change.',
     f'git log --oneline {hx(9)}..{hx(9)} -- src/{w()}/{W2()}{W2()}.cpp',
     f'{W2()}{W2()}{W2()}RepositoryFactoryBeanConfigurationTest.java',
     f'{w()}_{w()}_{w()}_maximum_retry_interval_seconds = {d(4)}',
     f'gift-{w()}-{w()}-{d(4)}   girt-{w()}-{w()}-certificate-{d(3)}   git-{w()}-{w()}-installation-guide',
     f'gipatch-{w()}-{w()}-{d(4)}   glib-{w()}-{w()}-{d(5)}   glass-{w()}-{w()}-collection-{d(4)}',
     f'AKTA {w().upper()} {w().upper()} FOR {w().upper()}, AKTARILAMAMAKTADIR {w().upper()}',
     f'AKTIEBOLAGET {w().upper()} {w().upper()}   AKTIVITETSRAPPORT {d(4)}   AKTUELLT {w().upper()}',
     f'ASIA {w().upper()} EUROPE {w().upper()} AFRICA {w().upper()} TOTAL',
     cols('Order',d(4)+' '+d(4)+' '+d(4)+' '+d(3),'Batch',d(12),'Shelf',up(2)+'-'+d(4)),
     cols(*[d(r.choice((3,5,6,7))) for _ in range(8)]),
     cols(*[d(r.choice((2,3)))+'.'+d(2) for _ in range(9)]),
     cols(*[f'{d(1)},{d(3)},{d(3)}' for _ in range(6)]),
     cols(W2(),hx(7),W2()+' '+w(),d(4)+'-0'+d(1)+'-1'+d(1),hx(7),w()+' '+w()),
     cols('ghp','classic token','gho','OAuth token','npm','registry','hf','hub'),
     f'npm install @{w()}/{w()}-{w()}@{d(1)}.{d(2)}.{d(1)} --save-dev && npm run {w()}:{w()}',
     f'IMG_{d(8)}_{d(6)}_{al(10)}.jpg   {al(11)}.webp   {w()}.{hx(8)}.chunk.js',
     f'{w()}-{hx(8)}-{al(5)}.tar.gz   {al(16)}.bin   thumb_{al(12)}_large.png',
     f'https://example.test/{w()}/{w()}-{w()}-{d(5)}/{w()}?page={d(2)}&sort={w()}_{w()}',
     f'pod/{w()}-{w()}-{hx(9)}-{"".join(r.choice("bcdfghjklmnpqrstvwxz2456789") for _ in range(5))}   1/1   Running   {d(1)}   {d(2)}h',
     f'device-{d(3)}: serial {up(3)}{d(8)}, model {up(2)}-{d(4)}{up(1)}, part {d(3)}-{d(5)}-{d(2)}',
     f'{W2()} {w()} {W2()} {d(2)}: xoxo from the {w()} team, sk the {w()} and pat the {w()}.',
     f'sha256 {hx(64)}  {w()}-{d(2)}.iso',
     f'Tracking {d(4)} {d(4)} {d(4)} {d(4)} {d(4)} {d(2)}, invoice {d(4)}-{d(4)}-{d(4)}, meter {d(9)}',
    ]
FONTS=('DejaVuSans.ttf','DejaVuSerif.ttf','DejaVuSansMono.ttf','LiberationSans-Regular.ttf')
paths={n:next(Path('/usr/share/fonts').rglob(n)) for n in FONTS};k=0
for font in FONTS:
    for dark in (False,True):
        for size in (11,14,20):
            k+=1;r=random.Random(f'{sys.argv[2]}:{k}');im=Image.new('RGB',(2200,1400),'#202124' if dark else 'white');dr=ImageDraw.Draw(im)
            face=ImageFont.truetype(str(paths[font]),size);y=12;truth=[];ls=lines(r);r.shuffle(ls)
            for line in ls:
                x=12
                for cell in line.split('\t'):
                    box=dr.textbbox((x,y),cell,font=face);dr.text((x,y),cell,font=face,fill='white' if dark else 'black')
                    truth.append(dict(category='clean',text_codepoints=list(map(ord,cell)),box=list(map(int,box))));x=int(box[2])+size*r.choice((3,4,6))
                y+=size+9
            name=f'alike-{font}-{size}-{dark}';im.save(out/(name+'.png'));(out/(name+'.truth.json')).write_text(json.dumps(dict(words=truth)))
