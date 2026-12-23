"""Does Keychron's page change by itself after a scroll step? No capture: two wheel notches, then photographs of the screen."""
from host import *
urls = json.loads((HERE/'urls.json').read_text()); s = Session('firefox'); a = s.a
try:
    s.open(urls['keychron']); a.js(TOP(1700)); time.sleep(3); x, y = 1000, 600; point(x, y); out = HERE/'reveal'; out.mkdir(exist_ok=True); rows = []
    ANIM = "return document.getAnimations().filter(x=>x.playState==='running').map(x=>{const e=x.effect.target,r=e.getBoundingClientRect();return [(e.tagName+'.'+(e.className.baseVal??e.className)).slice(0,60),x.transitionProperty||x.animationName||'',Math.round(r.top),Math.round(r.width),Math.round(r.height),x.effect.getTiming().duration]}).filter(x=>x[2]<innerHeight&&x[2]+x[4]>0)"
    for step in range(4):
        for _ in range(4): notch(x, y)
        t = time.monotonic(); pics = []
        for k in range(5):
            if k == 1: an = a.js(ANIM)
            while time.monotonic()-t < [.1, .4, .8, 1.4, 3][k]: time.sleep(.02)
            pics.append((round(time.monotonic()-t, 2), a.js(STATE)['y'], shot().crop((0, 85, 1900, 1026))))
        for k, (w, top, i) in enumerate(pics): i.resize((475, 235)).save(out/f'{step}-{k}.png')
        rows.append({'step': step, 'at': [(w, top) for w, top, _ in pics], 'running': an[:12]}); print(json.dumps(rows[-1]), flush=True)
    sheet = Image.new('RGB', (5*485, 4*245), 'red')
    for st in range(4):
        for k in range(5): sheet.paste(Image.open(out/f'{st}-{k}.png'), (k*485, st*245))
    sheet.save(HERE/'q-reveal.png')
finally: a.shut('firefox'); a.cli('ui.quit')
