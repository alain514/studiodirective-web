"""Bake the rendered home page and footer into the HTML file, so the text is in the page source.
Usage: python3 prerender.py option5.html   (site served at localhost:8765). Safe to re-run."""
import sys,re
from playwright.sync_api import sync_playwright
f=sys.argv[1]; path='/home/claude/sd/site/'+f
# restore the empty footer slot first, so the footer is rebuilt from current data
src=open(path).read()
src=re.sub(r'<!--foot-->.*?<!--/foot-->','<div id="footslot"></div>',src,count=1,flags=re.S)
open(path,'w').write(src)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1440,'height':900})
    pg.goto(f'http://localhost:8765/{f}'); pg.wait_for_timeout(1200)
    main=pg.evaluate("document.getElementById('app').innerHTML")
    foot=pg.evaluate("document.querySelector('body>footer').outerHTML")
    b.close()
main=re.sub(r' style="font-size:[^"]*"','',main)   # fitted sizes are recomputed on load
foot=re.sub(r' style="font-size:[^"]*"','',foot)
s=open(path).read()
s=re.sub(r'<main id="app">.*?</main>',lambda m:'<main id="app">'+main+'</main>',s,count=1,flags=re.S)
if '<div id="footslot"></div>' in s: s=s.replace('<div id="footslot"></div>','<!--foot-->'+foot+'<!--/foot-->')
else: s=re.sub(r'<!--foot-->.*?<!--/foot-->',lambda m:'<!--foot-->'+foot+'<!--/foot-->',s,count=1,flags=re.S)
open(path,'w').write(s); print('baked',len(main),len(foot))
