"""Does each page open, and does its header stay? Nothing is captured here."""
from host import *
LINKS = {'aljazeera': r'aljazeera\.com/(news|economy|sports|features)/20\d\d/', 'verge': r'theverge\.com/(tech|news|[a-z-]+)/\d{5,}/', 'cnn': r'cnn\.com/20\d\d/\d\d/\d\d/', 'apnews': r'apnews\.com/article/', 'techcrunch': r'techcrunch\.com/20\d\d/\d\d/\d\d/', 'npr': r'npr\.org/20\d\d/\d\d/\d\d/', 'guardian': r'theguardian\.com/[a-z/-]+/20\d\d/'}
P = json.loads((HERE/'pages.json').read_text()); s = Session('firefox'); urls = {}
(HERE/'survey').mkdir(exist_ok=True); s.a.js  # keep the agent
urls = json.loads((HERE/'urls.json').read_text()) if (HERE/'urls.json').exists() else {}
for p in [p for p in P['pages']+P['spares'] if p['id'] in sys.argv[1:]]:
    try:
        url = p['url']
        if url.startswith('first article on '):
            s.a.nav(url[17:]); time.sleep(4)
            url = s.a.js("const l=[...document.querySelectorAll('a[href]')].map(a=>a.href).filter(h=>new RegExp(%s).test(h));return l[0]||null" % json.dumps(LINKS[p['id']]))
        s.a.nav(url); time.sleep(4); a = s.a.js(STATE); s.a.js(TOP(1500)); time.sleep(1.2)
        urls[p['id']] = url; pins = s.a.js(PINNED); shot().save(HERE/f"survey/{p['id']}.png")
        print(p['id'], url, a['tall'], a['inner'], a['title'][:60], json.dumps(pins)[:900], flush=True)
    except Exception as e: print(p['id'], 'ERROR', e, flush=True)
(HERE/'urls.json').write_text(json.dumps(urls, indent=1)); s.a.shut('firefox'); s.a.cli('ui.quit'); print('surveyed', flush=True)
