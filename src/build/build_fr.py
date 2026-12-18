"""Build the French site: i18n.js (EN->FR dictionary + translator) and fr/index.html.
Usage: python3 build_fr.py  (reads the translation docx, writes into /home/claude/sd/site)"""
import docx, json, re, os
S='/home/claude/sd/site'
d=docx.Document('/home/claude/sd/build/copy_EN-FR.docx')
norm=lambda s:re.sub(r'\s+',' ',s).strip()
def frtypo(s):
    s=re.sub(r' ([:;?!»])',' \\1',s); s=s.replace('« ','« '); return s
D={}
for t in d.tables:
    for r in t.rows[1:]:
        c=[x.text for x in r.cells]
        if len(c)<3: continue
        en,fr=norm(c[1]),norm(c[2])
        if en and fr and en!=fr: D[en]=frtypo(fr)
# homepage captions are "Discipline. Subtitle" in the doc; on the site they're two pieces
for en,fr in list(D.items()):
    pass
# journal entries: split tag / title / teaser
J=[('Process','Processus','Time, money, ideas','Temps, argent, idées'),
   ('Launches','Lancements','Bringing a brand to a new market','Introduire une marque sur un nouveau marché'),
   ('Industry','Industrie','Why a brand should send its team to Milan','Pourquoi une marque devrait envoyer son équipe à Milan')]
for en_full,fr_full in list(D.items()):
    for te,tf,he,hf in J:
        if en_full.startswith(te+' · '):
            D[te]=tf; D[he]=hf
            D[norm(en_full.split(he+'.',1)[1])]=frtypo(norm(fr_full.split(hf+'.',1)[1]))
            del D[en_full]
for en_full,fr_full in list(D.items()):
    a,b=en_full.split(' · '),fr_full.split(' · ')
    if len(a)==len(b)>1:
        for x,y in zip(a,b): D.setdefault(norm(x),frtypo(norm(y)))
D.update({'Ongoing direction':'Direction en continu','Project direction':'Direction de projet',
'Portrait of Alain Courchesne':'Portrait d’Alain Courchesne',
 'Keith Haring’s artwork, in the home':'L’œuvre de Keith Haring, à la maison',
 'Altea campaign':'Campagne Altea',
 'The installation at the Interior Design Show, Toronto':'L’installation à l’Interior Design Show, Toronto',
 'Open office and coffee bar':'Aire ouverte et comptoir à café',
 'Living room':'Salon',
 'Console in polished steel and glass':'Console en acier poli et verre',
 'Three disciplines, directed as one.':'Trois disciplines, une seule vision.',
 'Brand':'Marque','Space':'Espace','Object':'Objet',
 'Identity, packaging and campaigns':'Identité, emballage et campagnes',
 'Interiors, retail and booths':'Intérieurs, commerces et kiosques',
 'Products, furniture and collections':'Produits, mobilier et collections',
 'Send a message':'Envoyer un message','Name':'Nom','Email':'Courriel','Company (optional)':'Entreprise (facultatif)',
 'Tell me about your project':'Parlez-moi de votre projet','Send message':'Envoyer',
 'Thank you. Your message is on its way, and I’ll reply shortly.':'Merci. Votre message est bien parti, je vous réponds sous peu.',
 'Something went wrong. Please try again in a moment.':'Une erreur est survenue. Veuillez réessayer dans un instant.'})
D.update({'A conceptual space that introduced the studio as one of the show’s featured studios.':'Un espace conceptuel qui a mis en lumière le studio, l’un des studios à l’honneur du salon.',
 'Exhibit design, Igloo Design. A conceptual space that introduced the studio as one of the show’s featured studios.':'Design d’exposition, Igloo Design. Un espace conceptuel qui a mis en lumière le studio, l’un des studios à l’honneur du salon.'})
D.update({'Art is design — design is art.':'L’art est design — le design est art.',
 'Talent is only the starting point. It takes discipline, technical knowledge and mastery of the creative process to turn imagination into something meaningful and functional. Good design looks effortless, as if it could never have been any other way.':'Le talent n’est qu’un point de départ. Il faut de la rigueur, des connaissances techniques et une maîtrise du processus créatif pour donner à l’imagination une forme qui ait du sens et une fonction. Le bon design semble aller de soi, comme s’il ne pouvait en être autrement.',
 'For twenty years, I’ve brought ideas to life through brands, interiors, furniture and products that people want in their lives. Along the way, I’ve earned awards in design, creative leadership and entrepreneurship, built brands and pitched on Dragons’ Den. I bring to every project the imagination of a designer, the vision of a creative director and the perspective of an entrepreneur.':'Depuis vingt ans, je donne vie à des idées en créant des marques, des intérieurs, du mobilier et des produits que les gens souhaitent intégrer à leur quotidien. Au fil de mon parcours, j’ai remporté des prix en design, en leadership créatif et en entrepreneuriat, bâti des marques et présenté mon entreprise à Dragons’ Den. J’aborde chaque projet avec l’imagination d’un designer, la vision d’un directeur de création et la perspective d’un entrepreneur.',
 'I work from my studio in Montréal, where my two Italian greyhounds watch the street from their beds by the window. I stop for coffee at 3 p.m. And I still vote for more dogs.':'Je travaille depuis mon studio à Montréal, où mes deux lévriers italiens regardent la rue depuis leurs lits, près de la fenêtre. À 15 h, c’est l’heure du café. Et je vote toujours pour plus de chiens.'})
D.update({'Send a message ↓':'Envoyer un message ↓','Send a message':'Envoyer un message','Close':'Fermer','Read →':'Lire →','Notes on design, making and launching things.':'Des notes sur le design, la fabrication et le lancement de projets.'})
H={'Let’s give<br>it life.':'Contact'}
D.update({'Dog Gear of the Year, Whole Dog Journal':'Accessoire pour chiens de l’année, Whole Dog Journal','Grands Prix du Design, Platinum and Gold':'Grands Prix du Design, platine et or','Launched at Maison&Objet, Paris':'Lancement à Maison&Objet, Paris','iF Home Style Award, furniture design':'iF Home Style Award, design de mobilier','Launched at the Interior Design Show, Toronto':'Lancement à l’Interior Design Show, Toronto','Best Booth Design, Interior Design Show, Toronto':'Meilleur design de kiosque, Interior Design Show, Toronto',
 'Product photography':'Photographie de produit','Sized for small dogs':'Conçu pour les petits chiens','The Nightfall collection':'La collection Nightfall','BIO•SPA, campaign photography':'BIO•SPA, photographie de campagne','The launch film':'Le film de lancement','Doggy Bathroom GO, retail packaging':'Doggy Bathroom GO, emballage de détail','Website design':'Conception du site Web','The black edition':'L’édition noire','Designed in the studio and built with local and Italian makers, from a polished steel console to a bar cart.':'Des pièces conçues en studio et fabriquées par des artisans locaux et italiens, de la console en acier poli au chariot de bar.'})
D['Let’s give it life.']='Contact'
D.update({'Design and creative direction require the ability to recognize these relationships, identify patterns and articulate the reasoning behind design decisions. Together, they establish a common language through which creative teams can develop, refine and execute a shared vision.': 'La direction du design et de la création consiste à reconnaître ces relations, à dégager des constantes et à expliquer les choix de design. Elle établit un langage commun qui permet aux équipes créatives de développer, d’affiner et de concrétiser une vision commune.', 'For twenty years, I’ve brought ideas to life through brands, interiors, furniture and products that people want in their lives. Along the way, I’ve earned awards in design, creative leadership and entrepreneurship, built brands and pitched on Dragons’ Den. I bring to every project the imagination of a designer, the judgment of a design director, the vision of a creative director and the perspective of an entrepreneur.': 'Depuis vingt ans, je donne vie à des idées en créant des marques, des intérieurs, du mobilier et des produits que les gens souhaitent intégrer à leur quotidien. Au fil de mon parcours, j’ai remporté des prix en design, en leadership créatif et en entrepreneuriat, bâti des marques et présenté mon entreprise à Dragons’ Den. J’aborde chaque projet avec l’imagination d’un designer, le jugement d’un directeur du design, la vision d’un directeur de création et la perspective d’un entrepreneur.', 'Design and creative director': 'Directeur du design et de la création'})
D.update({'Design and creative direction for brands, their collections and the spaces they live in. Based in Montréal, working worldwide in English and French.': 'Design et direction artistique pour les marques, les collections et les espaces. Basé à Montréal, je travaille partout dans le monde, en français et en anglais.', 'Identity, packaging and collaborations': 'Identité, emballage et collaborations', 'Commercial interiors, retail and exhibits': 'Intérieurs commerciaux, commerces et expositions', 'As a design director, I provide creative leadership within a brand, establishing a cohesive vision that carries across its products, spaces and identity.': 'En tant que directeur du design, j’assure la direction de création au sein d’une marque en définissant une vision cohérente qui se traduit dans ses produits, ses espaces et son identité.', 'How a brand looks and feels, from its identity and packaging to its products and spaces. I define its creative identity and direct the teams behind it, ensuring consistency across every expression of the brand.': 'L’apparence d’une marque et ce qu’elle évoque, de son identité et de son emballage à ses produits et à ses espaces. Je définis son identité créative et dirige les équipes qui lui donnent vie, en assurant la cohérence de toutes ses expressions.', 'Commercial spaces shaped around the people who use them: retail, hospitality, showrooms and offices. From spatial planning and material selection to technical drawings, custom furnishings and construction. NCIDQ certified.': 'Des espaces commerciaux pensés pour ceux qui les occupent\xa0: commerces, hôtellerie, salles d’exposition et bureaux. De la planification spatiale et du choix des matériaux aux dessins techniques, au mobilier sur mesure et à la construction. Certifié NCIDQ.', 'Design direction is the ability to recognize these relationships, identify patterns and articulate the reasoning behind design decisions. It establishes a common language through which creative teams can develop, refine and execute a shared vision.': 'La direction du design consiste à reconnaître ces relations, à dégager des constantes et à expliquer le raisonnement derrière les décisions de design. Elle établit un langage commun qui permet aux équipes créatives de développer, d’affiner et de concrétiser une vision commune.', 'For twenty years, I’ve brought ideas to life through brands, interiors, furniture and products that people want in their lives. Along the way, I’ve earned awards in design, creative leadership and entrepreneurship, built brands and pitched on Dragons’ Den. I bring to every project the imagination of a designer, the judgment of a design director and the perspective of an entrepreneur.': 'Depuis vingt ans, je donne vie à des idées en créant des marques, des intérieurs, du mobilier et des produits que les gens souhaitent intégrer à leur quotidien. Au fil de mon parcours, j’ai remporté des prix en design, en leadership créatif et en entrepreneuriat, bâti des marques et présenté mon entreprise à Dragons’ Den. J’aborde chaque projet avec l’imagination d’un designer, le jugement d’un directeur du design et la perspective d’un entrepreneur.', 'Alain Courchesne is a Montréal-based design director. Design and creative direction for products, furniture and collections, brands and commercial interiors, ongoing or by the project, in English and French.': 'Alain Courchesne, directeur du design à Montréal. Design et direction artistique pour les produits, le mobilier et les collections, les marques et les intérieurs commerciaux, en continu ou par mandat, en français et en anglais.', 'Design director': 'Directeur du design'})

D.update({'Soft-touch tray, polished enclosure, textile mat':'Plateau au toucher doux, boîtier poli, tapis d’entrée textile','Campaign photography':'Photographie de campagne','A one-piece moulded enclosure':'Un boîtier moulé d’une seule pièce'})
D.update({'Designed to sit in the room like furniture':'Conçu pour s’intégrer à la pièce comme un meuble','Front-only access, scaled to small dogs':'Accès par l’avant seulement, à l’échelle des petits chiens','Made in Montréal':'Fabriqué à Montréal','Rails hold the pee pads upright for dogs that lift a leg':'Des rails maintiennent les tapis de propreté à la verticale pour les chiens qui lèvent la patte','Towels and grooming':'Serviettes et toilettage','BIO•SPA, a care line: identity and labels':'BIO•SPA, une gamme de soins : identité et étiquettes','In the rooms at the Kimpton Saint George, Toronto':'Dans les chambres du Kimpton Saint George, à Toronto','The Keith Haring Special Edition':'L’édition spéciale Keith Haring'})
D.update({'At home in the bathroom':'Chez soi, dans la salle de bain'})
D.update({'Designed to be seen, not hidden away':'Conçu pour être vu, pas caché','The Doggy Bathroom towel':'La serviette Doggy Bathroom'})
D.update({'The Tray, which also works on its own':'Le plateau de propreté, qui s’utilise aussi seul','A one-piece enclosure':'Un boîtier d’une seule pièce'})
D.update({'Four colourways':'Quatre coloris'})
D.update({'Soft radius where the enclosure meets the Tray':'Un rayon doux là où le boîtier rencontre le plateau'})
D.update({'Grands Prix du Design, Platinum':'Grands Prix du Design, platine','Platinum':'Platine','Corner detail':'Détail d’angle','BIO•SPA care line':'Gamme de soins BIO•SPA','Kimpton Saint George, Toronto':'Kimpton Saint George, Toronto','Offices for a Montréal financial services and wealth management firm, designed at Igloo Design.':'Des bureaux pour une firme montréalaise de services financiers et de gestion de patrimoine, conçus chez Igloo Design.','Custom pieces designed for homes and businesses.':'Des pièces sur mesure conçues pour des résidences et des entreprises.','Designed in the studio and built by local makers in Montréal, from a polished steel console to a bar cart.':'Des pièces conçues en studio et fabriquées par des artisans montréalais, de la console en acier poli au chariot de bar.','Time, Money, Ideas':'Temps, argent, idées'})
D.update({'Brand and art direction':'Image de marque et direction artistique','Commercial interior design':'Design intérieur commercial','Furniture and product design':'Design de mobilier et de produits','Brand identity and art direction: how a brand looks and feels, from its identity to its products and spaces. I define the creative direction and guide the teams behind it, so every expression of the brand feels like it comes from the same place.':'Identité de marque et direction artistique : l’allure et l’esprit d’une marque, de son identité à ses produits et à ses espaces. J’en définis la direction créative et je guide les équipes qui l’entourent, pour que chaque expression de la marque semble venir du même endroit.','Interior design for restaurants, cafés, retail stores, showrooms and offices, and the installations where a brand meets people in person. From space planning and materials to construction documents and custom furniture, as an NCIDQ-certified interior designer.':'Design intérieur pour restaurants, cafés, boutiques, salles d’exposition et bureaux, ainsi que les installations où une marque rencontre son public. De la planification de l’espace et du choix des matériaux aux plans et devis et au mobilier sur mesure, à titre de designer d’intérieur certifié NCIDQ.','Furniture design, product development and collections, with equal consideration for aesthetics, function and manufacturing. I work directly with manufacturers, from first concept through to production.':'Design de mobilier, développement de produits et de collections, avec autant d’attention à l’esthétique qu’à la fonction et à la fabrication. Je travaille directement avec les fabricants, du premier concept jusqu’à la production.','Identity, art direction and collaborations':'Identité, direction artistique et collaborations','Hospitality, retail and commercial interiors':'Restauration, commerce et design intérieur commercial'})
open('/tmp/fr_dict.json','w').write(json.dumps(D,ensure_ascii=False,indent=0))
print(len(D),'entries')

# ---- i18n.js: dictionary + translator (runs only on pages whose <html lang> is French)
js='''/* Studio Directive: French translation layer. Runs only when <html lang="fr-CA">. */

window.SDFR=%s;window.SDFRH=%s;
(function(){
  if(!/^fr/.test(document.documentElement.lang))return;
  var D=window.SDFR, norm=function(s){return s.replace(/\\s+/g,' ').trim()};
  function look(k){
    if(D[k])return D[k];
    var m=k.match(/^([—–·]\\s*)(.+)$/); if(m&&D[m[2]])return m[1]+D[m[2]];
    m=k.match(/^(.+?)(\\s*[→↗↑←]+)$/); if(m&&D[m[1]])return D[m[1]]+m[2];
    m=k.match(/^([←]\\s*)(.+)$/); if(m&&D[m[2]])return m[1]+D[m[2]];
    m=k.match(/^(.+?)(\\s*·)$/); if(m&&D[m[1]])return D[m[1]]+m[2];
    if(k.indexOf(' — ')>0){var p=k.split(' — '),hit=0,o=p.map(function(x){var t=D[x];if(t){hit++;return t}return x});if(hit)return o.join(' — ');}
    return null;
  }
  function tx(n){var k=norm(n.nodeValue); if(!k)return; var v=look(k); if(v){var a=n.nodeValue.match(/^\\s*/)[0], b=n.nodeValue.match(/\\s*$/)[0]; n.nodeValue=a+v+b;}}
  function walk(root){
    if(root.nodeType===3){tx(root);return}
    if(root.nodeType!==1)return;
    var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT),n; while((n=w.nextNode()))tx(n);
    [root].concat([].slice.call(root.querySelectorAll('br'))).forEach(function(b){var e=b.tagName==='BR'?b.parentElement:null; if(e&&window.SDFRH[e.innerHTML.trim()])e.innerHTML=window.SDFRH[e.innerHTML.trim()];});
    var els=[root].concat([].slice.call(root.querySelectorAll('[alt],[aria-label],[title]')));
    els.forEach(function(e){['alt','aria-label','title'].forEach(function(a){var v=e.getAttribute&&e.getAttribute(a); if(v){var t=look(norm(v)); if(t)e.setAttribute(a,t);}})});
  }
  new MutationObserver(function(ms){ms.forEach(function(m){m.addedNodes.forEach(walk)})}).observe(document.documentElement,{childList:true,subtree:true});
  document.addEventListener('DOMContentLoaded',function(){walk(document.body)});
})();
'''%(json.dumps(D,ensure_ascii=False),json.dumps(H,ensure_ascii=False))
open(S+'/i18n.js','w').write(js)

# ---- language link in the header (both pages), hreflang in both heads
def add_lang(h,lang):
    nav_link='<a class="lng" href="fr/" hreflang="fr-CA" lang="fr">FR</a>' if lang=='en' else '<a class="lng" href="../" hreflang="en-CA" lang="en">EN</a>'
    h=re.sub(r'<a class="lngm?"[^>]*>[A-Z]{2}</a>','',h)
    h=h.replace('<a href="#contact">Contact</a></nav>','<a href="#contact">Contact</a>'+nav_link+'</nav>'+nav_link.replace('class="lng"','class="lngm"'),1)
    h=re.sub(r'<link rel="alternate" hreflang[^>]*>\n?','',h)
    alt='<link rel="alternate" hreflang="en-CA" href="https://studiodirective.com/">\n<link rel="alternate" hreflang="fr-CA" href="https://studiodirective.com/fr/">\n<link rel="alternate" hreflang="x-default" href="https://studiodirective.com/">\n'
    h=h.replace('<link rel="canonical"',alt+'<link rel="canonical"',1)
    css='.rh nav a.lng{margin-left:clamp(10px,1.4vw,22px);padding-left:clamp(10px,1.4vw,22px);border-left:1px solid currentColor;opacity:.6}.rh nav a.lng:hover{opacity:1}.rh .lngm{display:none}@media(max-width:900px){.rh .lngm{display:block;font-size:14px;letter-spacing:.04em;opacity:.7}}'
    if 'a.lng{' not in h: h=h.replace('</style>',css+'</style>',1)
    # keep the section when switching language
    sw='<script>document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a.lng,a.lngm");if(a&&location.hash){e.preventDefault();location.href=a.getAttribute("href")+location.hash}});</script>\n'
    if 'a.lng,a.lngm");if(a&&location.hash' not in h: h=h.replace('</body>',sw+'</body>',1)
    return h
en=open(S+'/index.html').read()
en=add_lang(en,'en'); open(S+'/index.html','w').write(en)

fr=en
fr=fr.replace('<html lang="en-CA">','<html lang="fr-CA">',1)
fr=fr.replace('<base href="/">','<base href="/fr/">',1).replace('<a href="work/" id="nwork">','<a href="projets/" id="nwork">',1)
fr=fr.replace('<a class="lng" href="fr/" hreflang="fr-CA" lang="fr">FR</a>','<a class="lng" href="../" hreflang="en-CA" lang="en">EN</a>').replace('<a class="lngm" href="fr/" hreflang="fr-CA" lang="fr">FR</a>','<a class="lngm" href="../" hreflang="en-CA" lang="en">EN</a>')
T_EN='Alain Courchesne, Fractional Creative Director, Montréal | Studio Directive'
fr=fr.replace('<title>'+T_EN+'</title>','<title>'+D[T_EN]+'</title>')
desc_en=re.search(r'<meta name="description" content="([^"]*)">',fr).group(1)
fr=fr.replace('content="'+desc_en+'"','content="'+D[norm(desc_en)]+'"')
fr=fr.replace('<link rel="canonical" href="https://studiodirective.com/">','<link rel="canonical" href="https://studiodirective.com/fr/">')
fr=fr.replace('<meta property="og:url" content="https://studiodirective.com/">','<meta property="og:url" content="https://studiodirective.com/fr/">')
fr=fr.replace('content="en_CA"','content="fr_CA"')
fr=re.sub(r'<meta property="og:title" content="[^"]*">','<meta property="og:title" content="Alain Courchesne, directeur de création à temps partagé | Studio Directive">',fr)
fr=re.sub(r'<meta property="og:description" content="[^"]*">','<meta property="og:description" content="Marque, espace et objet : une seule vision. Design et direction artistique depuis Montréal, pour des marques partout dans le monde.">',fr)
fr=fr.replace('<meta charset="utf-8">','<meta charset="utf-8">\n<script src="i18n.js"></script>',1) if '<meta charset="utf-8">' in fr else fr.replace('<head>','<head>\n<script src="i18n.js"></script>',1)
# static header text
for k in ['Work','What I do','How I work','About','Contact']:
    fr=fr.replace('>'+k+'</a><',('>'+D[k]+'</a><') if k in D else ('>'+k+'</a><'),1)
os.makedirs(S+'/fr',exist_ok=True)
open(S+'/fr/index.html','w').write(fr)
for a in ['img','fonts','data.js','i18n.js']:
    p=S+'/fr/'+a
    if not os.path.islink(p): os.symlink('../'+a,p)
print('fr page written')
