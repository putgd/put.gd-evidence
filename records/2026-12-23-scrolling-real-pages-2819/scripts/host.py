"""Host side of issue #2819's look at real pages: the guest's mouse, its screen, and one capture after another.
host.py BROWSER PAGE:MODE...   MODE is hand or auto"""
import json, os, random, subprocess, sys, time, traceback
from pathlib import Path
HERE = Path.home()/'work/s2819'; sys.path.insert(0, str(HERE/'tree'))
from tools.lab import lab
from PIL import Image
RUN = Path((HERE/'out/keep').read_text()); W, H = 1920, 1080
CAP = 15000      # px down the page after which the person stops
PREFS = "".join(f"user_pref({json.dumps(k)},{json.dumps(v)});\n" for k, v in {
    "browser.shell.checkDefaultBrowser": False, "browser.startup.homepage_override.mstone": "ignore", "datareporting.policy.dataSubmissionEnabled": False,
    "termsofuse.bypassNotification": True, "browser.aboutwelcome.enabled": False, "browser.translations.enable": False, "browser.preonboarding.enabled": False,
    "app.normandy.enabled": False, "toolkit.telemetry.reportingpolicy.firstRun": False}.items())

class Agent:
    def __init__(self):
        self.p = subprocess.Popen([*lab.ssh_args(RUN), 'python3', '-u', 's2819/agent.py'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    def __getattr__(self, f):
        def call(*a):
            self.p.stdin.write(json.dumps({'f': f, 'a': a})+'\n'); self.p.stdin.flush()
            r = self.p.stdout.readline()
            if not r: raise RuntimeError('the agent went away')
            r = json.loads(r)
            if 'e' in r: raise RuntimeError(r['e'])
            return r['r']
        return call
def shot(name='s'):
    p = Path(lab.screenshot(RUN, 'x-'+name)['path'])
    with Image.open(p) as i: i = i.convert('RGB')
    p.unlink(); return i
def point(x, y): lab.pointer(RUN, x, y, W, H)
def notch(x, y, way=1):
    b = 'wheel-down' if way > 0 else 'wheel-up'
    lab.pointer(RUN, x, y, W, H, down=True, button=b); lab.pointer(RUN, x, y, W, H, down=False, button=b)

# What moves when this page scrolls: the document, or a pane under the middle of the window.
FIND = """let e=document.elementFromPoint(innerWidth*.55,innerHeight*.55);while(e&&e!==document.body&&e!==document.documentElement){const s=getComputedStyle(e);if(/auto|scroll/.test(s.overflowY)&&e.scrollHeight>e.clientHeight+200)break;e=e.parentElement}
const D=document.scrollingElement;const S=(!e||e===document.body||e===document.documentElement||D.scrollHeight>innerHeight+400)?D:e;"""
STATE = FIND+"return {y:S.scrollTop,max:S.scrollHeight-S.clientHeight,tall:S.scrollHeight,inner:S!==D,size:[innerWidth,innerHeight],client:document.documentElement.clientWidth,dpr:devicePixelRatio,ready:document.readyState,title:document.title}"
LOG = FIND+"globalThis.__log=[];clearInterval(globalThis.__timer);globalThis.__timer=setInterval(()=>{__log.push([Date.now(),S.scrollTop,S.scrollHeight])},100);return 1"
TOP = lambda y: FIND+f"S.scrollTo({{top:{y},behavior:'instant'}});return S.scrollTop"
# Everything fixed or stuck that can be seen now.
PINNED = """const out=[];for(const e of document.querySelectorAll('*')){const s=getComputedStyle(e);if((s.position==='fixed'||s.position==='sticky')&&s.visibility!=='hidden'&&+s.opacity>0){const r=e.getBoundingClientRect();
if(r.width>3&&r.height>3&&r.bottom>0&&r.top<innerHeight&&r.right>0&&r.left<innerWidth)out.push([s.position,e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+('.'+(e.className.baseVal??e.className)).slice(0,40),Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height)])}}return out"""

class Session:
    def __init__(self, kind):
        self.kind, self.a = kind, Agent()
        self.build = self.a.resident(); self.agent_name = self.a.browser(kind, PREFS)
        point(W//2, H//2); time.sleep(1)
        # Where the page is on the screen: ask it to be one colour.
        self.a.nav("data:text/html,<body style='background:%23c219a0'>"); time.sleep(2.5)
        im = shot(); im.save(HERE/f'out/{kind}-window.png'); px = im.load()
        near = lambda p: abs(p[0]-0xc2)+abs(p[1]-0x19)+abs(p[2]-0xa0) < 30
        xs = [x for x in range(W) if near(px[x, H//2])]; ys = [y for y in range(H) if near(px[W//2+200, y])]
        self.view = [xs[0], ys[0], xs[-1]-xs[0]+1, ys[-1]-ys[0]+1]
        s = self.a.js(STATE); print('view', self.view, s['size'], self.agent_name, self.build, flush=True)
    def open(self, url):
        self.a.nav(url)
        end = time.time()+45
        while self.a.js(STATE)['ready'] != 'complete' and time.time() < end: time.sleep(.5)
        time.sleep(6)
    def article(self, listing, pattern):
        self.open(listing)
        return self.a.js("const l=[...document.querySelectorAll('main a[href],article a[href],a[href]')].map(a=>a.href).filter(h=>new RegExp(%s).test(h));return l[0]||null" % json.dumps(pattern))
    def close_popup(self):
        """Wait for Keychron's sale popup, which dims the page, and press its x with the mouse."""
        dim = lambda: sum(shot().getpixel((400, 993))) < 600
        end = time.time()+75
        while not dim():
            if time.time() > end: return 'no popup in 75 s'
            time.sleep(1)
        time.sleep(1.5); lab.pointer(RUN, 1327, 326, W, H); time.sleep(.3)
        for down in (True, False): lab.pointer(RUN, 1327, 326, W, H, down=down)
        time.sleep(2); return 'still there' if dim() else 'closed'
    def hide(self, name):
        """A control: Keychron's page without its header (a name with -nohead) or its bottom bar (-nobar)."""
        css = ('[id*="__header"].shopify-section{display:none!important}' if '-nohead' in name else '')+('.convx__sticky-atc-panel{display:none!important}' if '-nobar' in name else '')
        if css: self.a.js('const s=document.createElement("style");s.textContent=%s;document.head.append(s);return 1' % json.dumps(css)); time.sleep(1)
        return css
    def capture(self, page, mode, url, out, popup=False):
        """Scroll URL from its top, once, and keep the picture, put.gd's own words and what the screen really showed."""
        a, r = self.a, {'page': page, 'mode': mode, 'browser': self.kind, 'url': url, 'at': time.strftime('%FT%TZ', time.gmtime())}
        out.mkdir(parents=True); x0, y0, vw, vh = self.view
        try:
            a.cards(); self.open(url); r['popup'] = self.close_popup() if popup else None; r['hidden'] = self.hide(out.name); a.js(TOP(0)); s = a.js(STATE); r['before'] = s; r['pinned0'] = a.js(PINNED)
            width = min(vw, s['client']) - 20                       # the page without its scroll bar
            rect = [x0, y0, width, vh]; r['rect'] = rect
            px, py = x0+int(width*.55), y0+int(vh*.55); point(px, py); time.sleep(1)
            shot().save(out/'before.png'); a.js(LOG); t0 = a.now(); at = a.trace(1 << 60)[0]
            tok = a.cli('scroll.prepare', {'rect': rect, 'driver': 'user' if mode == 'hand' else 'putgd'})['id']
            a.cli('scroll.start', {'id': tok}); time.sleep(1.5); began = time.monotonic(); stopped = False
            if mode == 'hand':
                rnd, turn, last, still = random.Random(page), 0, -1, 0
                while True:
                    for _ in range(rnd.randint(3, 7)): notch(px, py); time.sleep(rnd.uniform(.05, .11))
                    time.sleep(rnd.uniform(.35, .7)); turn += 1
                    if turn == 4:                                    # a look back, as people do
                        for _ in range(2): notch(px, py, -1); time.sleep(.1)
                        time.sleep(.5)
                    s = a.js(STATE); still = still+1 if s['y'] == last else 0; last = s['y']
                    if s['y'] >= s['max']-2 or s['y'] > CAP or still > 5 or time.monotonic()-began > 240: break
                    if turn == 6: shot().save(out/'during.png')
                time.sleep(1.2); r['end'] = a.js(STATE); shot().save(out/'end.png'); a.cli('scroll.stop', {'id': tok}); stopped = True
            asked = time.monotonic(); heights = []
            while (v := a.cli('scroll.inspect', {'id': tok}))['state'] not in ('done', 'failed', 'cancelled'):
                if not stopped:
                    if v.get('paused'): r['paused'] = [v.get('pausedBy'), v.get('height')]
                    if len(heights) == 6: shot().save(out/'during.png')
                    heights.append(v.get('height') or 0)
                    if v.get('paused') or heights[-1] > CAP+vh or time.monotonic()-began > 420:
                        time.sleep(1); r['end'] = a.js(STATE); shot().save(out/'end.png'); a.cli('scroll.stop', {'id': tok}); stopped = True; asked = time.monotonic()
                if stopped and time.monotonic()-asked > 60: raise RuntimeError('no result a minute after Done')
                time.sleep(.5)
            r['seconds'] = round(time.monotonic()-began); r['inspect'] = v; r.setdefault('end', a.js(STATE))
            time.sleep(1.5); shot().save(out/'after.png')
            r['log'] = [[round(t-t0*1000), y, h] for t, y, h in a.js("return __log")]; a.js("clearInterval(__timer);return 1")
            saved = None
            for _ in range(20):
                if saved := a.newest(t0): break
                time.sleep(.5)
            if saved:
                lab.get(RUN, saved, out/'saved.png'); r['size'] = Image.open(out/'saved.png').size
            text = a.trace(at)[1]; (out/'trace.log').write_text(text)
            r['words'] = [l[-300:] for l in text.splitlines() if any(w in l for w in ('missing or repeated', 'Lost track', 'wrong order', 'paused by', 'handed the wheel back'))][:8]
            if mode == 'auto': r['end'] = a.js(STATE) | {'at': 'after'}
            # What the screen itself shows of the page now, half a screen at a time.
            a.cards(); point(x0+width-4, y0+vh//2); time.sleep(.5); frames = []; y = 0; tall = (r.get('size') or [0, 0])[1]
            (out/'ref').mkdir(); s = a.js(STATE); step = vh//2
            while True:
                y = min(y, int(s['max'])); got = a.js(TOP(y)); time.sleep(.35); got = a.js("%sreturn S.scrollTop" % FIND)
                shot().crop((x0, y0, x0+width, y0+vh)).save(out/f'ref/{len(frames):03}.png', compress_level=1)
                frames.append({'y': got, 'pinned': a.js(PINNED)}); s = a.js(STATE)
                if y >= int(s['max']) or y+vh > tall+vh or len(frames) > 60: break
                y += step
            r['frames'] = frames; r['after'] = s
        except Exception as e:
            r['error'] = f'{type(e).__name__}: {e}'; traceback.print_exc()
            try: shot().save(out/'error.png')
            except Exception: pass
        (out/'result.json').write_text(json.dumps(r)); v = r.get('inspect') or {}; v = v.get('result') or v
        print(json.dumps({k: r.get(k) for k in ('page', 'browser', 'mode', 'seconds', 'size', 'paused', 'error')} | {'tall': (r.get('after') or {}).get('tall'), 'end': [r.get('end', {}).get(k) for k in ('y', 'max')]}
              | {k: v.get(k) for k in ('endReason', 'mismatched', 'foundAgain', 'orderUnsure', 'framesPlaced', 'framesSkipped')}), flush=True)
        return r

if __name__ == '__main__':
    urls = json.loads((HERE/'urls.json').read_text()); s = Session(sys.argv[1])
    try:
        for job in sys.argv[2:]:
            page, mode = job.split(':')[:2]; s.capture(page, mode, urls[page], HERE/'shots'/f'{sys.argv[1]}-{page}-{mode}{"".join(job.split(":")[2:])}', popup=':x' in job)
    finally: s.a.shut(sys.argv[1]); s.a.cli('ui.quit')
