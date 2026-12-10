"""Generate real, crawlable pages for every route (work index, each project, journal) in EN and FR,
plus sitemap.xml. Run after prerender index.html -> build_fr.py -> prerender fr/index.html.
Site served at localhost:8765 from /home/claude/sd/site."""
import re, os, json, html
from playwright.sync_api import sync_playwright
S = '/home/claude/sd/site'
BASE = 'https://studiodirective.com/'
EN_HOME = open(S + '/index.html').read()
FR_HOME = open(S + '/fr/index.html').read()

def clip(t, n=158):
    t = re.sub(r'\s+', ' ', t).strip()
    if len(t) <= n: return t
    return t[:n].rsplit(' ', 1)[0].rstrip(',;:') + '…'

def grab(pg, url, route):
    pg.goto(url + '#' + route); pg.wait_for_timeout(900)
    main = pg.evaluate("document.getElementById('app').innerHTML")
    return re.sub(r' style="font-size:[^"]*"', '', main)

def page(home, lang, route, path, alt_en, alt_fr, title, desc, image, main, lng_href, ld=None):
    s = home
    esc = lambda x: html.escape(x, quote=True)
    s = re.sub(r'<main id="app">.*?</main>', lambda m: '<main id="app">' + main + '</main>', s, count=1, flags=re.S)
    s = re.sub(r'<title>.*?</title>', '<title>' + esc(title) + '</title>', s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="' + esc(desc) + '">', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="' + BASE + path + '">', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="' + BASE + path + '">', s, count=1)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="' + esc(title) + '">', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="' + esc(desc) + '">', s, count=1)
    if image:
        s = re.sub(r'<meta property="og:image" content="[^"]*">', '<meta property="og:image" content="' + BASE + 'img/' + image + '.jpg">', s, count=1)
        s = re.sub(r'<meta property="og:image:(width|height)" content="\d+">\n?', '', s)
    s = re.sub(r'<link rel="alternate" hreflang="en-CA" href="[^"]*">', '<link rel="alternate" hreflang="en-CA" href="' + BASE + alt_en + '">', s, count=1)
    if alt_fr is None:
        s = re.sub(r'<link rel="alternate" hreflang="fr-CA" href="[^"]*">\n?', '', s, count=1)
    else:
        s = re.sub(r'<link rel="alternate" hreflang="fr-CA" href="[^"]*">', '<link rel="alternate" hreflang="fr-CA" href="' + BASE + alt_fr + '">', s, count=1)
    if ld:
        s = s.replace('</head>', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script></head>', 1)
    s = re.sub(r'<link rel="alternate" hreflang="x-default" href="[^"]*">', '<link rel="alternate" hreflang="x-default" href="' + BASE + alt_en + '">', s, count=1)
    s = re.sub(r'(<a class="lngm?" href=")[^"]*(")', lambda m: m.group(1) + lng_href + m.group(2), s)
    s = re.sub(r'(<base href="[^"]*">)', r'\1<script>window.SDROUTE=' + json.dumps(route) + r'</script>', s, count=1)
    out = S + '/' + path + 'index.html'
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(s)
    return path

urls = [('', 'fr/')]  # (en path, fr path) pairs for the sitemap
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1440, 'height': 900})
    pg.goto('http://localhost:8765/index.html'); pg.wait_for_timeout(800)
    projs = pg.evaluate("SDP.map(p=>({id:p.id,t:p.t,d:p.d,i:(p.txt||[''])[0],img:p.img[0][0]}))")
    # work index
    en = grab(pg, 'http://localhost:8765/index.html', 'work')
    fr = grab(pg, 'http://localhost:8765/fr/index.html', 'work')
    names = ', '.join(x['t'] for x in projs[:4])
    page(EN_HOME, 'en', 'work', 'work/', 'work/', 'fr/projets/',
         'Selected work · Alain Courchesne, Creative Director, Montréal | Studio Directive',
         clip('Selected projects by Montréal creative director Alain Courchesne: brand, space and object. ' + names + ', and more.'),
         None, en, 'fr/projets/')
    page(FR_HOME, 'fr', 'work', 'fr/projets/', 'work/', 'fr/projets/',
         'Projets choisis · Alain Courchesne, directeur de création, Montréal | Studio Directive',
         clip('Projets choisis d’Alain Courchesne, directeur de création à Montréal : marque, espace et objet. Doggy Bathroom, Altea, l’édition Keith Haring et plus encore.'),
         None, fr, '../work/')
    urls.append(('work/', 'fr/projets/'))
    for x in projs:
        en = grab(pg, 'http://localhost:8765/index.html', x['id'])
        fr = grab(pg, 'http://localhost:8765/fr/index.html', x['id'])
        info = pg.evaluate("({t:document.querySelector('.pp h1').textContent,i:(document.querySelector('.pp .intro')||{}).textContent||'',d:(()=>{const c=document.querySelector('.pm div').cloneNode(true);c.querySelector('.lab').remove();return c.textContent})()})")
        frd = info['d'].strip()
        page(EN_HOME, 'en', x['id'], 'work/%s/' % x['id'], 'work/%s/' % x['id'], 'fr/projets/%s/' % x['id'],
             '%s · %s | Alain Courchesne, Studio Directive' % (x['t'], x['d']),
             clip('%s: %s. %s' % (x['t'], x['d'], x['i'])), x['img'], en, 'fr/projets/%s/' % x['id'])
        page(FR_HOME, 'fr', x['id'], 'fr/projets/%s/' % x['id'], 'work/%s/' % x['id'], 'fr/projets/%s/' % x['id'],
             '%s · %s | Alain Courchesne, Studio Directive' % (info['t'].strip(), frd),
             clip('%s : %s. %s' % (info['t'].strip(), frd, info['i'].strip())), x['img'], fr, '../work/%s/' % x['id'])
        urls.append(('work/%s/' % x['id'], 'fr/projets/%s/' % x['id']))
    # service pages (EN + FR)
    svcs = pg.evaluate("SDSVC")
    for q in svcs:
        f = q['fr']
        ep, fp = q['id'] + '/', 'fr/' + f['id'] + '/'
        en = grab(pg, 'http://localhost:8765/index.html', q['id'])
        fr = grab(pg, 'http://localhost:8765/fr/index.html', f['id'])
        def ld(c, url, lang):
            return {"@context": "https://schema.org", "@type": "Service", "name": c['h1'], "serviceType": c['stype'],
                    "description": c['md'], "url": BASE + url, "inLanguage": lang, "areaServed": "Worldwide",
                    "availableLanguage": ["en", "fr"],
                    "provider": {"@type": "Person", "name": "Alain Courchesne", "url": BASE,
                                 "worksFor": {"@type": "Organization", "name": "Studio Directive", "url": BASE}}}
        page(EN_HOME, 'en', q['id'], ep, ep, fp, q['mt'], q['md'], None, en, fp, ld(q, ep, 'en-CA'))
        page(FR_HOME, 'fr', f['id'], fp, ep, fp, f['mt'], f['md'], None, fr, '../' + ep, ld(f, fp, 'fr-CA'))
        urls.append((ep, fp))
    # journal
    en = grab(pg, 'http://localhost:8765/index.html', 'journal')
    fr = grab(pg, 'http://localhost:8765/fr/index.html', 'journal')
    page(EN_HOME, 'en', 'journal', 'journal/', 'journal/', 'fr/journal/',
         'Journal · Notes on design, making and launching | Studio Directive',
         'Notes by Alain Courchesne, Montréal creative director, on design, making things and launching brands.', None, en, 'fr/journal/')
    page(FR_HOME, 'fr', 'journal', 'fr/journal/', 'journal/', 'fr/journal/',
         'Journal · Notes sur le design, la fabrication et les lancements | Studio Directive',
         'Des notes d’Alain Courchesne, directeur de création à Montréal, sur le design, la fabrication et le lancement de marques.', None, fr, '../journal/')
    urls.append(('journal/', 'fr/journal/'))
    posts = pg.evaluate("SDPOSTS")
    for q in posts:
        en = grab(pg, 'http://localhost:8765/index.html', 'journal/' + q['id'])
        fr = grab(pg, 'http://localhost:8765/fr/index.html', 'journal/' + q['fr'])
        first = lambda c: next(x for x in c['b'] if isinstance(x, str))
        ep, fp = 'journal/%s/' % q['id'], 'fr/journal/%s/' % q['fr']
        def bl(c, url, lang):
            return {"@context": "https://schema.org", "@type": "BlogPosting", "headline": c['t'],
                    "description": c.get('md') or clip(first(c)), "url": BASE + url, "inLanguage": lang,
                    "datePublished": q.get('pub'), "mainEntityOfPage": BASE + url,
                    "author": {"@type": "Person", "name": "Alain Courchesne", "url": BASE},
                    "publisher": {"@type": "Organization", "name": "Studio Directive", "url": BASE}}
        page(EN_HOME, 'en', 'journal/' + q['id'], ep, ep, fp, q['en'].get('mt') or '%s · Studio Directive Journal | Alain Courchesne' % q['en']['t'],
             q['en'].get('md') or clip(first(q['en'])), None, en, fp, bl(q['en'], ep, 'en-CA'))
        page(FR_HOME, 'fr', 'journal/' + q['fr'], fp, ep, fp, q['frc'].get('mt') or '%s · Journal Studio Directive | Alain Courchesne' % q['frc']['t'],
             q['frc'].get('md') or clip(first(q['frc'])), None, fr, '../' + ep, bl(q['frc'], fp, 'fr-CA'))
        urls.append((ep, fp))
    b.close()

import datetime
today = datetime.date.today().isoformat()
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for en, fr in urls:
    for loc in (en, fr):
        if loc is None:
            continue
        alt = ['    <xhtml:link rel="alternate" hreflang="en-CA" href="%s%s"/>' % (BASE, en)]
        if fr is not None:
            alt.append('    <xhtml:link rel="alternate" hreflang="fr-CA" href="%s%s"/>' % (BASE, fr))
        alt.append('    <xhtml:link rel="alternate" hreflang="x-default" href="%s%s"/>' % (BASE, en))
        sm += ['  <url>', '    <loc>%s%s</loc>' % (BASE, loc), '    <lastmod>%s</lastmod>' % today] + alt + ['  </url>']
sm.append('</urlset>')
open(S + '/sitemap.xml', 'w').write('\n'.join(sm) + '\n')
print('sitemap urls', sum((e is not None) + (f is not None) for e, f in urls))
