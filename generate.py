#!/usr/bin/env python3
import os, json, html, re, shutil
from data import CATEGORIES, ARTICLES, BRAND_FOCUS, GLOSSARY, TOOLS, LEGAL, MODELS
from daily_articles import DAILY
ROOT=os.path.dirname(os.path.abspath(__file__))
SITE="https://automotive-teal.vercel.app"
PAGES=[]; SEARCH=[]
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower().replace('&','and')).strip('-')
CAT={c[0]:c for c in CATEGORIES}
ART=[]
for d in sorted(DAILY, key=lambda x: x.get('date',''), reverse=True):
    a=dict(d); a['type']=d['typ']; a['slug']=slug(d['title']); a['url']=f"/articles/{a['slug']}/"; a['points']=[s[0] for s in d['sections']]
    ART.append(a)
for title,cat,typ,dek,points in ARTICLES:
    ART.append(dict(title=title,slug=slug(title),cat=cat,type=typ,dek=dek,points=points,url=f"/articles/{slug(title)}/",date="2026-12-26",
                    img=f"/assets/thumbnails/{slug(title)}.svg",
                    alt=f"Automotive editorial illustration for {title}"))
def esc(s): return html.escape(str(s))
def write(path,content):
    full=os.path.join(ROOT,path); os.makedirs(os.path.dirname(full),exist_ok=True)
    open(full,'w',encoding='utf-8').write(content)
def add_search(title,url,desc,typ): SEARCH.append(dict(title=title,url=url,desc=desc,type=typ))
MEGA=["cars","reviews","buying-guides","maintenance","technology","electric-vehicles","performance","motorsports"]
NAV_LABEL={"cars":"Cars","reviews":"Reviews","buying-guides":"Buying","maintenance":"Maintenance","technology":"Technology","electric-vehicles":"EVs","performance":"Performance","motorsports":"Motorsports"}
def header():
    menus=""
    for slug_ in MEGA:
        c=CAT[slug_]; subs="".join(f'<a href="/{slug_}/{slug(s)}/">{esc(s)}</a>' for s in c[3][:7])
        feat=[a for a in ART if a['cat']==slug_][:2] or ART[:2]
        feats="".join(f'<a href="{a["url"]}">{esc(a["title"])}</a>' for a in feat)
        menus+=f'<div><button aria-haspopup="true" aria-label="{esc(c[1])}">{esc(NAV_LABEL[slug_])}</button><div class="mega"><div><strong>Popular subcategories</strong>{subs}<a href="/{slug_}/"><strong>View hub</strong></a></div><div><strong>Featured guides</strong>{feats}</div></div></div>'
    menus+='<a href="/brands/">Brands</a><a href="/tools/">Tools</a><a href="/glossary/">Glossary</a>'
    return f'''<div class="topbar"><div class="wrap"><span>Premium global automotive publication</span><span>US | UK | Canada | Australia | Europe | Global markets labelled</span></div></div>
<header class="site"><div class="wrap nav"><a class="logo" href="/"><span class="logo-mark">A</span>Auto<b>motive</b></a>
<button class="icon-btn burger" id="burger" aria-label="Open menu">Menu</button><nav class="menu" aria-label="Primary">{menus}</nav>
<button class="icon-btn" id="searchBtn">Search</button><button class="icon-btn" id="themeBtn" aria-label="Toggle theme">Theme</button></div></header>
<div class="search-overlay" id="searchOverlay" role="dialog" aria-label="Site search"><div class="search-box"><button class="icon-btn" id="closeSearch">Close</button>
<h2>Search Automotive</h2><label for="globalSearch">Search articles, categories, brands, glossary and tools</label>
<input id="globalSearch" placeholder="EV charging, Toyota, brake maintenance">
<label for="searchType">Filter by type</label><select id="searchType"><option value="all">All types</option><option value="article">Articles</option><option value="category">Categories</option><option value="brand">Brands</option><option value="glossary">Glossary</option><option value="tool">Tools</option></select>
<p id="recentSearches"></p><div id="searchResults"><p>Try EV charging, used car inspection, warning lights, Toyota or horsepower.</p></div></div></div><div class="progress" id="progress"></div>'''
def footer():
    return '''<footer><div class="wrap"><div class="foot"><div><a class="logo" href="/" style="color:#fff"><span class="logo-mark">A</span>Auto<b>motive</b></a>
<p>Everything Automotive. Explained. Independent education for buyers, owners and enthusiasts. Specifications, prices and regulations vary by market and model year.</p>
<form class="newsletter-form"><label for="footEmail">Newsletter email</label><input id="footEmail" type="email" placeholder="you@example.com"><button class="btn" type="submit">Save interest</button><p class="form-msg" aria-live="polite"></p></form></div>
<div><h3>Explore</h3><a href="/cars/">Cars</a><a href="/reviews/">Reviews</a><a href="/buying-guides/">Buying Guides</a><a href="/maintenance/">Maintenance</a><a href="/electric-vehicles/">EVs</a><a href="/technology/">Technology</a><a href="/performance/">Performance</a></div>
<div><h3>Discover</h3><a href="/brands/">Automotive Brands</a><a href="/comparisons/">Comparisons</a><a href="/motorsports/">Motorsports</a><a href="/automotive-history/">Automotive History</a><a href="/industry/">Industry Insights</a><a href="/glossary/">Glossary</a><a href="/tools/">Tools</a></div>
<div><h3>Company</h3><a href="/about-us/">About Us</a><a href="/contact-us/">Contact</a><a href="/authors/">Authors</a><a href="/editorial-policy/">Editorial Policy</a><a href="/fact-checking-policy/">Fact-Checking Policy</a><a href="/corrections-policy/">Corrections Policy</a></div>
<div><h3>Legal</h3><a href="/privacy-policy/">Privacy Policy</a><a href="/terms/">Terms &amp; Conditions</a><a href="/disclaimer/">Disclaimer</a><a href="/cookie-policy/">Cookie Policy</a><a href="/sitemap.xml">Sitemap</a><a href="/search/">Search</a></div></div>
<p>Copyright 2026 Automotive. Independent publication. Brand names belong to their owners. No affiliation with manufacturers is claimed.</p></div></footer>
<script src="/assets/app.js" defer></script>'''
def meta_desc(desc):
    desc=" ".join(str(desc).split())
    if len(desc)<=155: return desc
    cut=desc[:155].rsplit(" ",1)[0].rstrip(" ,;:")
    return cut
def seo_title_text(title):
    # Brand suffix only when the full title stays within 60 chars
    return title+" | Automotive" if len(title)+13<=60 else title
def page(path,title,desc,body,schema_type="WebPage",breadcrumbs=None,image=None,date="2026-12-26",seo_title=None,noindex=False,extra_schema=None,preload_image=None):
    url="/"+path.replace("index.html","")
    if path=="index.html": url="/"
    PAGES.append(url)
    crumbs=""
    if breadcrumbs:
        crumbs='<nav class="breadcrumbs" aria-label="Breadcrumb">'+' <span class="crumb-sep" aria-hidden="true">/</span> '.join(f'<a href="{u}">{esc(t)}</a>' if u else f'<span aria-current="page">{esc(t)}</span>' for t,u in [("Home","/")]+list(breadcrumbs))+"</nav>"
    schema={"@context":"https://schema.org","@type":schema_type,"name":title,"description":desc,"url":SITE+url,
      "publisher":{"@type":"Organization","name":"Automotive","url":SITE}}
    if schema_type=="Article":
        schema.update({"headline":title,"author":{"@type":"Person","name":"Automotive Editorial Team"},"datePublished":date,"dateModified":date})
        if image: schema["image"]=image
    bc=""
    if breadcrumbs:
        items=[{"@type":"ListItem","position":1,"name":"Home","item":SITE+"/"}]
        for i,(t,u) in enumerate(breadcrumbs,2): items.append({"@type":"ListItem","position":i,"name":t,"item":SITE+(u or url)})
        bc=f'<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":items})}</script>'
    st=seo_title_text(seo_title or title); md=meta_desc(desc)
    robots='<meta name="robots" content="noindex,follow">' if noindex else ""
    preload=f'<link rel="preload" as="image" href="{preload_image}" fetchpriority="high">' if preload_image else ""
    extra="".join(f'<script type="application/ld+json">{json.dumps(s)}</script>' for s in (extra_schema or []))
    doc=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(st)}</title><meta name="description" content="{esc(md)}">{robots}<link rel="canonical" href="{SITE}{url}">{preload}
<meta property="og:title" content="{esc(st)}"><meta property="og:description" content="{esc(md)}"><meta property="og:type" content="website"><meta property="og:url" content="{SITE}{url}">
<meta name="twitter:card" content="summary_large_image">{f'<meta property="og:image" content="{image}"><meta name="twitter:image" content="{image}">' if image else ""}<link rel="icon" href="/favicon.svg"><link rel="manifest" href="/manifest.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&family=Space+Grotesk:wght@500;700&family=IBM+Plex+Mono:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css"><script type="application/ld+json">{json.dumps(schema)}</script>{bc}{extra}</head>
<body>{header()}<main>{crumbs and f'<div class="wrap">{crumbs}</div>'}{body}</main>{footer()}</body></html>'''
    write(path,doc); return url
def card(a,cls="",eager=False):
    load='loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    thumb=f'<img class="thumb-img" src="{a["img"]}" alt="{esc(a.get("alt",""))}" {load} width="1200" height="800">' if a.get('img') else f'<div class="thumb {cls}"></div>'
    return f'<article class="card reveal" data-filter-item="{a["cat"]}">{thumb}<span class="mono">{esc(CAT[a["cat"]][1])}</span><h3><a href="{a["url"]}">{esc(a["title"])}</a></h3><p>{esc(a["dek"])}</p><a href="{a["url"]}">Read guide</a></article>'
def ad(): return ''  # no ad network connected: render nothing publicly
def newsletter():
    return '''<section class="block"><div class="wrap"><div class="newsletter"><div><span class="mono">Newsletter</span><h2>Stay Ahead of the Automotive World.</h2>
<p>Practical car advice, expert guides and the latest industry developments, selected by the Automotive editorial team. Save your interest and we will keep it on this device.</p></div>
<form class="newsletter-form"><label for="newsEmail">Email address</label><input id="newsEmail" type="email" placeholder="you@example.com"><button class="btn" type="submit">Save my interest</button><p class="form-msg" aria-live="polite"></p></form></div></div></section>'''
def article_cards(items,cls=""): return '<div class="grid">'+"".join(card(a,cls) for a in items)+"</div>"
def by_cat(cat,n=3):
    return [a for a in ART if a['cat']==cat][:n]
def by_slug(slugs):
    m={a['slug']:a for a in ART}; return [m[x] for x in slugs if x in m]
def related(cat,n=3,exclude=None):
    pool=[a for a in ART if a['cat']==cat and a['slug']!=exclude] or [a for a in ART if a['slug']!=exclude]
    return pool[:n]
# Homepage 19 sections, varied compositions
def homepage():
    cats="".join(f'<article class="card"><div class="thumb {"red" if i%5==0 else "blue" if i%3==0 else ""}"></div><span class="mono">Category {i+1:02d}</span><h3><a href="/{c[0]}/">{esc(c[1])}</a></h3><p>{esc(c[2])}</p></article>' for i,c in enumerate(CATEGORIES))
    brands="".join(f'<a class="brand" href="/brands/{slug(b)}/">{esc(b)}</a>' for b in CAT['brands'][3])
    latest=ART[:12]
    filters='<div class="filter-row"><button class="active" data-f="all">All</button>'+"".join(f'<button data-f="{s}">{esc(CAT[s][1])}</button>' for s in ["buying-guides","maintenance","electric-vehicles","technology","performance"])+"</div>"
    body=f'''
<section class="hero"><div class="wrap hero-grid"><div><span class="mono">Premium global automotive publication</span><h1>Everything Automotive. Explained.</h1>
<p>Discover the cars, technology, innovations, and practical knowledge shaping the world of automotive.</p>
<a class="btn" href="/cars/">Explore Cars</a><a class="btn ghost" href="/reviews/">Read Latest Reviews</a>
<div class="trending"><span class="chip">Trending: EV charging</span><span class="chip">Used car inspection</span><span class="chip">Warning lights</span><span class="chip">Horsepower vs torque</span></div></div>
<div class="car-visual" aria-label="Stylised automotive illustration"><span class="mono">Featured story</span><h2><a href="{ART[0]['url']}">{esc(ART[0]['title'])}</a></h2>
<svg class="car-svg" viewBox="0 0 600 180" role="img" aria-label="Sports car silhouette"><path d="M30 130 C90 118 130 70 230 58 C330 46 390 78 470 92 C540 104 570 118 575 132 L540 140 A42 42 0 0 0 455 140 L190 140 A42 42 0 0 0 105 140 L35 140 Z" fill="#0b0c0d" stroke="#D9272E" stroke-width="4"/><circle cx="148" cy="140" r="30" fill="#24282C" stroke="#B8BEC4" stroke-width="6"/><circle cx="497" cy="140" r="30" fill="#24282C" stroke="#B8BEC4" stroke-width="6"/></svg>
<div class="spec-strip"><div>20 categories</div><div>{len(ART)} guides</div><div>8 working tools</div></div>
<p>Supporting: <a href="{ART[1]['url']}">{esc(ART[1]['title'])}</a> | <a href="{ART[2]['url']}">{esc(ART[2]['title'])}</a></p></div></div></section>
<section class="block"><div class="wrap"><div class="section-head"><div><span class="mono">Top stories</span><h2>Top Automotive Stories</h2></div><p>Editorial, technology, industry and review education, clearly labelled by type.</p></div>
<div class="split"><article class="card"><div class="thumb red"></div><h3><a href="{ART[3]['url']}">{esc(ART[3]['title'])}</a></h3><p>{esc(ART[3]['dek'])}</p></article>
<ul class="list">{''.join(f'<li><a href="{a["url"]}">{esc(a["title"])}</a><span class="mono">{esc(CAT[a["cat"]][1])}</span></li>' for a in by_cat('technology',1)+by_cat('reviews',1)+by_cat('car-ownership',1))}</ul></div>{ad()}</div></section>
<section class="block darkband"><div class="wrap"><div class="section-head"><div><span class="mono">Explore</span><h2>Explore Categories</h2></div><p>All 20 primary categories, each with dedicated subcategory hubs.</p></div><div class="grid4">{cats}</div></div></section>
<section class="block"><div class="wrap"><div class="section-head"><div><span class="mono">Reviews</span><h2>Latest Car Reviews</h2></div><p>Review education with honest methodology. No fake road tests, ratings or ownership claims.</p></div>{article_cards(by_cat('reviews',3),"silver")}</div></section>
<section class="block"><div class="wrap split"><div><span class="mono">Buying</span><h2>Car Buying Guides</h2><p>First car, used car, family car, inspection and ownership cost guidance in one decision system.</p><a class="btn dark" href="/buying-guides/">Start buying research</a></div>
<ul class="list">{''.join(f'<li><a href="{a["url"]}">{esc(a["title"])}</a><span>Guide</span></li>' for a in by_cat('buying-guides',6))}</ul></div></section>
<section class="block darkband"><div class="wrap"><div class="section-head"><div><span class="mono">Electric</span><h2>Electric Vehicle Hub</h2></div><p>Batteries, charging, range, maintenance and buying checks.</p></div>{article_cards(by_cat('electric-vehicles',3),"blue")}</div></section>
<section class="block"><div class="wrap"><div class="section-head"><div><span class="mono">Ownership</span><h2>Car Maintenance &amp; Repairs</h2></div><p>Practical care with safety limits and professional repair boundaries.</p></div><div class="grid4">{''.join(card(a) for a in by_cat('maintenance',2)+by_cat('repairs',2))}</div></div></section>
<section class="block"><div class="wrap split"><div class="car-visual"><span class="mono">Technology</span><h2>Software, sensors and assistance</h2><p>ADAS, autonomy, connectivity, cybersecurity and AI explained without marketing labels.</p></div>
<div><span class="mono">Automotive Technology</span><h2>Technology that changes driving</h2><ul class="list">{''.join(f'<li><a href="{a["url"]}">{esc(a["title"])}</a></li>' for a in by_cat('technology',6))}</ul></div></div></section>
<section class="block darkband"><div class="wrap"><div class="section-head"><div><span class="mono">Speed</span><h2>Performance &amp; Motorsports</h2></div><p>Power, aerodynamics, handling and racing technology.</p></div>{article_cards(by_cat('performance',2)+by_cat('motorsports',1),"red")}</div></section>
<section class="block"><div class="wrap"><span class="mono">Comparisons</span><h2>Compare with a fair method</h2><div class="compare">
<article class="card"><h3>Electric Car</h3><p>Charging access, battery, range, energy cost and maintenance.</p><a href="/articles/electric-car-vs-hybrid-car-key-differences/">Read comparison</a></article><div class="vs">VS</div>
<article class="card"><h3>Hybrid Car</h3><p>Fuel flexibility, electric assistance, journey pattern and ownership cost.</p><a href="/comparisons/">All comparisons</a></article></div></div></section>
<section class="block"><div class="wrap"><div class="section-head"><div><span class="mono">Manufacturers</span><h2>Automotive Brands</h2></div><p>Twenty scalable brand hubs. Brand names belong to their owners, no affiliation claimed.</p></div><div class="brand-grid">{brands}</div></div></section>
<section class="block darkband"><div class="wrap split"><div><span class="mono">History</span><h2>Automotive History</h2><p>Iconic vehicles, inventions, design evolution and milestones in context.</p><a class="btn" href="/automotive-history/">Explore history</a> <a class="btn ghost" href="/timeline/">Timeline</a></div>
<div class="timeline"><div><strong>Mass production</strong><p>Manufacturing scale changed who could own a car.</p></div><div><strong>Safety engineering</strong><p>Crash testing and active safety reshaped design.</p></div><div><strong>Electric return</strong><p>Batteries and charging made electric mobility practical again.</p></div></div></div></section>
<section class="block"><div class="wrap"><div class="section-head"><div><span class="mono">Lifestyle</span><h2>Ownership &amp; Lifestyle</h2></div><p>Road trips, detailing, interior care and everyday driving.</p></div>{article_cards(by_cat('car-ownership',3))}</div></section>
<section class="block"><div class="wrap"><span class="mono">Evergreen</span><h2>Popular Guides</h2><ol class="list">{''.join(f'<li><a href="{a["url"]}">{esc(a["title"])}</a><span>{esc(CAT[a["cat"]][1])}</span></li>' for a in by_slug(['how-to-inspect-a-used-car-before-buying','understanding-common-dashboard-warning-lights','how-long-does-it-take-to-charge-an-electric-car','horsepower-vs-torque-explained','understanding-the-total-cost-of-car-ownership']))}</ol></div></section>
<section class="block"><div class="wrap"><div class="section-head"><div><span class="mono">Latest</span><h2>Latest Articles</h2></div><p>Filter the launch library by topic.</p></div>{filters}<div class="grid">{''.join(card(a,eager=(i==0)) for i,a in enumerate(latest))}</div></div></section>
<section class="block darkband"><div class="wrap"><div class="section-head"><div><span class="mono">Editor's Choice</span><h2>Editor's Choice</h2></div><p>High value explainers selected for decision quality, not invented scores.</p></div>{article_cards(by_slug(['how-to-compare-two-cars-properly','understanding-battery-degradation','understanding-vehicle-aerodynamics']),"red")}</div></section>
{newsletter()}'''
    page("index.html","Everything Automotive. Explained.","Premium global automotive publication covering cars, reviews, buying guides, maintenance, electric vehicles, technology, performance and motorsports.",body,preload_image=ART[0].get("img"))
    add_search("Automotive Home","/","Everything Automotive. Explained.","category")
# Category and subcategory pages
def category_pages():
    for c in CATEGORIES:
        slug_,name,desc,subs=c
        rel=related(slug_,6)
        sublinks="".join(f'<article class="card"><span class="mono">Subcategory</span><h3><a href="/{slug_}/{slug(s)}/">{esc(s)}</a></h3><p>{esc(s)} guides, beginner and advanced paths, related topics and FAQs.</p></article>' for s in subs)
        body=f'''<section class="page-hero"><div class="wrap"><span class="mono">Category hub</span><h1>{esc(name)}</h1><p class="lede">{esc(desc)}</p>
<p>Coverage is global with market differences labelled. Specifications, prices, regulations and availability must be checked for the exact country, model year and trim.</p>{ad()}</div></section>
<section class="block"><div class="wrap"><h2>Featured guide</h2>{article_cards(rel[:1])}<h2>Subcategories</h2><div class="grid">{sublinks}</div></div></section>
<section class="block darkband"><div class="wrap"><h2>Popular, beginner and advanced paths</h2><div class="grid">{''.join(card(a) for a in rel[:3])}</div>
<p><strong>Beginner path:</strong> start with the featured guide, then the glossary. <strong>Advanced path:</strong> compare sources, market variants and ownership costs before deciding.</p></div></section>
<section class="block"><div class="wrap"><h2>Latest in {esc(name)}</h2>{article_cards(rel[3:6] or rel[:3])}<h2>Related categories</h2>
<p>{' | '.join(f'<a href="/{x[0]}/">{esc(x[1])}</a>' for x in [y for y in CATEGORIES if y[0]!=slug_][:8])}</p>
<h2>FAQs</h2><h3>Is this advice country specific?</h3><p>General education is global. Prices, law, tax, emissions, licensing and specifications are labelled by market and must be verified locally.</p>
<h3>Are ratings or prices invented?</h3><p>No. Automotive does not publish fabricated ratings, prices, specifications or road test claims.</p></div></section>{newsletter()}'''
        page(f"{slug_}/index.html",name,desc,body,breadcrumbs=[(name,None)])
        add_search(name,f"/{slug_}/",desc,"category")
        for s in subs:
            if slug_=="brands": continue
            rel2=related(slug_,6)
            body2=f'''<section class="page-hero"><div class="wrap"><span class="mono">{esc(name)}</span><h1>{esc(s)}</h1>
<p class="lede">{esc(s)} explained for buyers, owners and enthusiasts, with practical checks, common mistakes and clear next steps.</p>
<p>This hub sits inside {esc(name)}. It separates general education from country specific rules and exact vehicle specifications. Always confirm model year, trim, market and manufacturer guidance before acting.</p>{ad()}</div></section>
<section class="block"><div class="wrap"><h2>Start here</h2>{article_cards(rel2[:3])}<h2>Beginner guide path</h2>
<p>Begin with definitions in the <a href="/glossary/">glossary</a>, then read the featured guide above. Write down your vehicle, market, budget and journey pattern before comparing options.</p>
<h2>Advanced guide path</h2><p>Compare primary sources, service history, safety evidence and total ownership cost. For repairs involving brakes, airbags, fuel, steering or high voltage systems, use a qualified professional.</p>
<h2>Popular and latest reading</h2>{article_cards(rel2[3:6] or rel2[:3])}
<h2>Related subcategories</h2><p>{' | '.join(f'<a href="/{slug_}/{slug(x)}/">{esc(x)}</a>' for x in subs if x!=s)}</p>
<h2>FAQs</h2><h3>What should I check first for {esc(s)}?</h3><p>Confirm the exact vehicle, market, model year and your use case. Then check manufacturer guidance, safety sources and total cost.</p>
<h3>When should I ask a professional?</h3><p>For safety critical systems, high voltage components, structural damage, persistent warning lights or any repair you cannot verify safely.</p>
</div></section>{newsletter()}'''
            page(f"{slug_}/{slug(s)}/index.html",s,f"{s} guides within {name}: practical education, checks, related articles and FAQs.",body2,breadcrumbs=[(name,f"/{slug_}/"),(s,None)],seo_title=f"{s} in {name}")
            add_search(s,f"/{slug_}/{slug(s)}/",f"{s} within {name}","category")
# Articles templates A-E
TEMPLATE={
 "review":("Review Guide","Vehicle overview, design, interior, comfort, performance, technology, safety, practicality, ownership and verdict framework. This is research based education unless a physical test is explicitly stated."),
 "buying":("Buying Guide","Who should consider it, buying considerations, comparisons, ownership costs, inspection checklist and evidence based pros and cons."),
 "maintenance":("Maintenance Guide","Symptoms, possible causes, tools, difficulty, safety, careful steps where appropriate and when to contact a professional."),
 "technology":("Technology Guide","How it works, components, applications, advantages, limitations, industry developments and sources."),
 "industry":("Industry Guide","Background, key development, companies involved, verified facts, market context, implications and sources.")}

def toc_html(items):
    lis=""
    for href,label,subs in items:
        sub=""
        if subs:
            sub="<ul>"+"".join(f'<li><a href="{h}">{esc(l)}</a></li>' for h,l in subs)+"</ul>"
        lis+=f'<li><a href="{href}">{esc(label)}</a>{sub}</li>'
    return ('<details class="toc-details"><summary aria-label="Table of Contents, expand or collapse">'
            '<span>Table of Contents</span><span class="toc-arrow" aria-hidden="true"></span></summary>'
            f'<nav aria-label="Table of Contents"><ul>{lis}</ul></nav></details>')

def daily_body(a):
    tname,tdesc=TEMPLATE[a['type']]
    toc_items=[]; secs=""
    for i,(h,html_) in enumerate(a['sections'],1):
        subs=[]
        def _h3(m,i=i,subs=subs):
            label=re.sub(r"<[^>]+>","",m.group(1)).strip()
            hid=f"section-{i}-{len(subs)+1}"
            subs.append((f"#{hid}",label))
            return f'<h3 id="{hid}">{m.group(1)}</h3>'
        html_=re.sub(r"<h3>(.*?)</h3>",_h3,html_,flags=re.S)
        secs+=f'<h2 id="section-{i}">{esc(h)}</h2>{html_}'
        toc_items.append((f"#section-{i}",h,subs))
    faqs="".join(f'<details class="faq-item" id="faq-{i}"><summary><span>{esc(q)}</span><span class="faq-icon" aria-hidden="true"></span></summary><div class="faq-answer"><p>{esc(ans)}</p></div></details>' for i,(q,ans) in enumerate(a['faqs'],1))
    toc_items+=[("#checklist","Checklist",[]),("#faqs","FAQs",[(f"#faq-{i}",q) for i,(q,_) in enumerate(a['faqs'],1)]),("#sources","Sources and method",[])]
    toc=toc_html(toc_items)
    srcs="".join(f'<li><a href="{u}" rel="noopener">{esc(l)}</a></li>' for l,u in a['sources'])
    links=" | ".join(f'<a href="{u}">{esc(l)}</a>' for l,u in a['internal'])
    words=len(re.sub(r"<[^>]+>"," ",a['intro']+" ".join(h+" "+x for h,x in a['sections'])).split())
    mins=max(4,round(words/200))
    safety=""
    if a['type']=="maintenance":
        safety='<div class="callout"><strong>Safety boundary:</strong> Brakes, steering, airbags, fuel systems and high voltage EV components require qualified professionals and manufacturer procedures. Educational information is not a workshop manual.</div>'
    if a['type']=="review":
        safety='<div class="callout"><strong>Review honesty:</strong> This is research based education. It does not claim a physical road test, ownership experience or rating.</div>'
    rel=related(a['cat'],3,a['slug'])
    import datetime as _dt
    _dstr=_dt.date.fromisoformat(a.get('date','2026-12-30')).strftime('%d %b %Y').lstrip('0')
    return f'''<section class="page-hero"><div class="wrap"><span class="mono">{esc(CAT[a['cat']][1])} | {esc(a.get('sub',''))} | {tname}</span><h1>{esc(a['title'])}</h1><p class="lede">{esc(a['dek'])}</p>
<p class="meta"><span>By Automotive Editorial Team</span><span>Published {_dstr}</span><span>Updated {_dstr}</span><span>Reading time {mins} minutes</span></p>
<button class="icon-btn" data-save="{a['url']}">Save guide</button></div></section>
<section class="block"><div class="wrap article-layout"><aside class="toc">{toc}</aside>
<article class="prose"><figure><img class="article-hero-img" src="{a['img']}" alt="{esc(a['alt'])}" width="1200" height="800" loading="eager" fetchpriority="high"><figcaption>{esc(a['alt'])}. {esc(a['credit'])}.</figcaption></figure>
<p>{esc(a['intro'])}</p>{safety}{secs}
<h2 id="checklist">Practical checklist</h2><ul>{''.join(f'<li>{esc(c)}</li>' for c in a['checklist'])}</ul>
<p>Keep exploring: {links}.</p>{ad()}
<h2 id="faqs">Frequently asked questions</h2>{faqs}
<h2 id="sources">Sources and method</h2><p>Researched {_dstr} against competitor coverage, People Also Ask style questions and the authoritative sources below. No fabricated statistics, prices, specifications, ratings or road test claims are used. Market, model year and trim differences are labelled where they matter.</p><ul>{srcs}</ul>
<h2>Author</h2><p><strong>Automotive Editorial Team.</strong> Independent automotive education covering buying, ownership, technology, safety and mobility. See <a href="/review-methodology/">review methodology</a> and <a href="/fact-checking-policy/">fact checking policy</a>.</p>
</article></div></section><section class="block darkband"><div class="wrap"><h2>Related content</h2>{article_cards(rel)}</div></section>{newsletter()}'''

def legacy_faqs(a):
    pts=a['points']
    return [
      (f"What does this guide cover?", a['dek']+" It works through "+"; ".join(p[0].lower()+p[1:] for p in pts)+"."),
      (f"Where should I start?", pts[0]+". Settle that first, in writing, before comparing models, prices or repair options, because every later decision depends on it."),
      ("Does this advice apply in my country?", "The principles are global, but prices, taxes, emissions rules, licensing, specifications and availability differ by market. This guide serves readers in the United States, United Kingdom, Canada, Australia, Europe and other markets, and each market must be checked separately with its own official sources. Units also differ: check whether figures are in miles or kilometres, and gallons or litres, before comparing."),
      ("What should I verify before deciding?", pts[2]+". Then confirm the exact vehicle, model year, trim and market against manufacturer documentation and at least one independent source, with dates. A claim without a source, date and market should be treated as unverified."),
      ("When should I ask a professional?", "For safety-critical systems such as brakes, steering, airbags, fuel systems and high-voltage EV components, and whenever a repair or purchase decision needs inspection equipment or legal knowledge you do not have. Educational guides do not replace a qualified professional or the manufacturer procedure for your exact vehicle."),
    ]

def article_body(a):
    if a.get('sections'): return daily_body(a)
    tname,tdesc=TEMPLATE[a['type']]
    sections=""
    for i,p in enumerate(a['points'],1):
        sections+=f'''<h2 id="section-{i}">{esc(p)}</h2><p>{esc(p)} is central to {esc(a['title'].lower())}. Treat it as a decision check, not a slogan: identify your market, vehicle type, journey pattern and budget first, then compare evidence from the manufacturer, regulator, safety body and independent inspection where relevant. Specifications and equipment can change by model year and trim, so a fact from one market must not be copied to another.</p>
<p>In practice, write down what you know, what you are assuming and what still needs verification. That simple separation prevents most expensive automotive mistakes, from buying the wrong trim to delaying a safety repair. If a seller, listing or summary cannot show its source, date and market, treat the claim as unverified.</p>'''
    safety=""
    if a['type']=="maintenance":
        safety='<div class="callout"><strong>Safety boundary:</strong> Brakes, steering, airbags, fuel systems, structural repairs and high voltage EV components require qualified professionals and manufacturer procedures. Educational information is not a workshop manual.</div>'
    if a['type']=="review":
        safety='<div class="callout"><strong>Review honesty:</strong> This launch guide is research based education. It does not claim a physical road test, ownership experience or rating.</div>'
    faqs=legacy_faqs(a)
    faq_html="".join(f'<details class="faq-item" id="faq-{i}"><summary><span>{esc(q)}</span><span class="faq-icon" aria-hidden="true"></span></summary><div class="faq-answer"><p>{esc(ans)}</p></div></details>' for i,(q,ans) in enumerate(faqs,1))
    verify=["Your own journeys, passengers, parking and budget, written down","Dated quotes and manufacturer figures for your exact market","Manufacturer documentation plus an independent safety or inspection source","Total ownership cost over the years you will keep the car"]
    glance_rows="".join(f'<tr><td>{esc(pt)}</td><td>{esc(verify[i])}</td></tr>' for i,pt in enumerate(a['points']))
    glance=f'<h2 id="at-a-glance">At a glance: the four checks</h2><p>Work through these checks in order. Each one is explained in its own section below, and each must be verified for your exact vehicle, market and model year.</p><div class="table-wrap"><table><thead><tr><th scope="col">Check</th><th scope="col">Verify it with</th></tr></thead><tbody>{glance_rows}</tbody></table></div>'
    toc=toc_html([("#at-a-glance","At a glance: the four checks",[])]+[(f"#section-{i}",p,[]) for i,p in enumerate(a['points'],1)]+[("#checklist","Checklist",[]),("#faqs","FAQs",[(f"#faq-{i}",q) for i,(q,_) in enumerate(faqs,1)]),("#sources","Sources and method",[])])
    rel=related(a['cat'],3,a['slug'])
    return f'''<section class="page-hero"><div class="wrap"><span class="mono">{esc(CAT[a['cat']][1])} | {tname}</span><h1>{esc(a['title'])}</h1><p class="lede">{esc(a['dek'])}</p>
<p class="meta"><span>By Automotive Editorial Team</span><span>Published 26 Dec 2026</span><span>Updated 26 Dec 2026</span><span>Reading time 6 minutes</span></p>
<button class="icon-btn" data-save="{a['url']}">Save guide</button></div></section>
<section class="block"><div class="wrap article-layout"><aside class="toc">{toc}</aside>
<article class="prose"><figure><img class="article-hero-img" src="{a['img']}" alt="{esc(a['alt'])}" width="1200" height="800" loading="eager" fetchpriority="high"><figcaption>{esc(a['alt'])}.</figcaption></figure>
<p>{esc(a['dek'])} This guide is written for a global audience across the United States, United Kingdom, Canada, Australia, Europe and other markets. Where price, specification, regulation, tax, emissions or availability can differ, the market must be named and checked separately.</p>
<p><strong>What this guide covers:</strong> {esc(tdesc)}</p>{glance}{safety}{sections}
<h2 id="checklist">Practical checklist</h2><ul>{''.join(f'<li>{esc(p)}: verify with a dated, market specific source.</li>' for p in a['points'])}</ul>
<p>Before deciding, compare at least two independent sources, keep dated records, and price the total ownership picture rather than a single headline figure. Use Automotive tools for estimates, and label every assumption.</p>{ad()}
<h2 id="faqs">Frequently asked questions</h2>{faq_html}
<h2 id="sources">Sources and method</h2><p>Method: manufacturer owner documentation for the exact vehicle, official regulator and safety sources for the relevant country, and reputable independent references. No fabricated statistics, prices, specifications, ratings, testimonials or expert quotes are used in this guide. Figures that require a live source are intentionally not invented.</p>
<h2>Author</h2><p><strong>Automotive Editorial Team.</strong> Independent automotive education covering buying, ownership, technology, safety and mobility. See <a href="/review-methodology/">review methodology</a> and <a href="/fact-checking-policy/">fact checking policy</a>.</p>
</article></div></section><section class="block darkband"><div class="wrap"><h2>Related content</h2>{article_cards(rel)}</div></section>{newsletter()}'''
def articles():
    for a in ART:
        _faqs=a.get('faqs') or legacy_faqs(a)
        faq_schema=[{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":ans}} for q,ans in _faqs]}]
        page(f"articles/{a['slug']}/index.html",a['title'],a.get('meta',a['dek']),article_body(a),schema_type="Article",breadcrumbs=[(CAT[a['cat']][1],f"/{a['cat']}/"),(a['title'],None)],image=(SITE+a['img'] if a.get('img','').startswith('/') else a.get('img')),date=a.get('date',"2026-12-26"),seo_title=a.get('seo_title'),extra_schema=faq_schema)
        add_search(a['title'],a['url'],a['dek'],"article")
# Brands and models
def brands():
    for b in CAT['brands'][3]:
        rel=related("buying-guides",3)
        body=f'''<section class="page-hero"><div class="wrap"><span class="mono">Manufacturer hub</span><h1>{esc(b)}</h1>
<p class="lede">{esc(b)} research hub covering {esc(BRAND_FOCUS[b])}, with model research paths, reviews education and verified specification rules.</p>
<p>Brand name belongs to its owner. Automotive is independent and claims no affiliation. Lineups, trims, prices and specifications vary by country and model year, so this hub does not invent a universal lineup.</p>{ad()}</div></section>
<section class="block"><div class="wrap"><h2>How to research {esc(b)}</h2><div class="grid">
<article class="card"><h3>Current lineup</h3><p>Confirm the current range on the official {esc(b)} site for your country. Record model year, trim, powertrain and market before comparing.</p></article>
<article class="card"><h3>Electric and hybrid models</h3><p>Check battery, charging connector, range test cycle and warranty terms for the exact market. Do not transfer figures between countries.</p></article>
<article class="card"><h3>Popular model research</h3><p>Use the vehicle discovery explorer and model template framework. Verified specifications require source, date, trim and market.</p><a href="/vehicle-discovery/">Vehicle discovery</a></article></div>
<h2>Reviews, comparisons and buying guides</h2>{article_cards(rel)}
<h2>Specification traceability</h2><table><tr><th>Field</th><th>Required source</th><th>Status</th></tr>
<tr><td>Engine, power, dimensions</td><td>Manufacturer data for exact year, trim and market</td><td>Verified source required</td></tr>
<tr><td>Safety rating</td><td>Official safety body report for market and year</td><td>Check official source</td></tr>
<tr><td>Price</td><td>Official local pricing with date and taxes stated</td><td>Not invented here</td></tr></table>
<h2>FAQs</h2><h3>Is {esc(b)} reliable?</h3><p>Reliability depends on model, year, powertrain, maintenance and market. Use dated owner data, recall records and inspection rather than brand reputation alone.</p>
</div></section>{newsletter()}'''
        page(f"brands/{slug(b)}/index.html",f"{b} Cars, Models and Research",f"{b} manufacturer hub: model research, electric and hybrid guidance, reviews education and verified specification rules.",body,breadcrumbs=[("Brands","/brands/"),(b,None)])
        add_search(b,f"/brands/{slug(b)}/",f"{b} manufacturer research hub","brand")
    for brand,model,name in MODELS:
        body=f'''<section class="page-hero"><div class="wrap"><span class="mono">Vehicle model framework</span><h1>{esc(name)}</h1>
<p class="lede">Structured model page framework for {esc(name)}. Verified specifications are published only with manufacturer, trim, model year, market and source date.</p></div></section>
<section class="block"><div class="wrap"><h2>Specification framework</h2>
<table><tr><th>Area</th><th>Fields supported</th><th>Verification rule</th></tr>
<tr><td>Identity</td><td>Manufacturer, model, model year, trim, market, body style</td><td>Never combine years or markets</td></tr>
<tr><td>Powertrain</td><td>Engine or motor, transmission, drivetrain, fuel or battery</td><td>Manufacturer source required</td></tr>
<tr><td>Performance</td><td>Power, torque, acceleration, range or economy</td><td>Label claimed, estimated or tested</td></tr>
<tr><td>Safety and features</td><td>Crash rating, assistance systems, standard and optional kit</td><td>Official report and trim list required</td></tr>
<tr><td>Dimensions</td><td>Length, width, height, wheelbase, cargo space</td><td>Exact variant source required</td></tr></table>
<p>No numbers are invented on this framework page. Each published value carries its source, date, trim and market.</p>
<h2>Related research</h2>{article_cards(related("buying-guides",3))}<p><a href="/brands/{brand}/">Back to brand hub</a> | <a href="/vehicle-discovery/">Vehicle discovery explorer</a></p></div></section>{newsletter()}'''
        page(f"cars/{brand}/{model}/index.html",f"{name} Model Research",f"{name} structured model research framework with verified specification rules by year, trim and market.",body,breadcrumbs=[("Cars","/cars/"),(name,None)])
        add_search(name,f"/cars/{brand}/{model}/",f"{name} model research framework","brand")
# Tools
TOOL_FORMS={
"car-loan-calculator":'<label>Vehicle price</label><input id="price" type="number" value="30000"><label>Down payment</label><input id="down" type="number" value="5000"><label>Interest rate percent</label><input id="rate" type="number" value="7" step="0.1"><label>Term months</label><input id="term" type="number" value="60"><label>Additional fees</label><input id="fees" type="number" value="500"><button class="btn" onclick="calcLoan()">Calculate</button>',
"car-depreciation-calculator":'<label>Purchase price</label><input id="price" type="number" value="30000"><label>Vehicle age years</label><input id="age" type="number" value="3"><label>Annual depreciation percent assumption</label><input id="rate" type="number" value="15"><label>Future ownership years</label><input id="years" type="number" value="3"><button class="btn" onclick="calcDep()">Calculate</button>',
"fuel-cost-calculator":'<label>Unit system</label><select id="unit"><option value="metric">Metric: km and litres per 100 km</option><option value="imperial">Imperial: miles and mpg</option></select><label>Distance</label><input id="distance" type="number" value="500"><label>Fuel efficiency</label><input id="efficiency" type="number" value="7" step="0.1"><label>Fuel price per litre or gallon</label><input id="price" type="number" value="1.6" step="0.01"><label>Trips in period</label><input id="frequency" type="number" value="4"><button class="btn" onclick="calcFuel()">Calculate</button>',
"ev-charging-calculator":'<label>Battery capacity kWh</label><input id="capacity" type="number" value="60"><label>Current percent</label><input id="from" type="number" value="20"><label>Target percent</label><input id="to" type="number" value="80"><label>Charger power kW</label><input id="power" type="number" value="50"><label>Charging efficiency percent</label><input id="efficiency" type="number" value="90"><label>Electricity price per kWh</label><input id="price" type="number" value="0.3" step="0.01"><button class="btn" onclick="calcEV()">Calculate</button>',
"car-maintenance-tracker":'<label>Vehicle</label><input id="vehicle" placeholder="My car"><label>Service</label><input id="service" placeholder="Oil and filter"><label>Date</label><input id="date" type="date"><label>Mileage</label><input id="mileage" type="number"><label>Next due date or mileage</label><input id="next"><button class="btn" onclick="addMaintenance()">Add local record</button><p>Records stay in this browser on this device.</p>',
"tire-size-explainer":'<label>Tire size code</label><input id="tireCode" value="205/55R16"><button class="btn" onclick="explainTire()">Explain code</button>',
"car-comparison-tool":'<label>Car A name</label><input id="carA" value="Car A"><label>Car B name</label><input id="carB" value="Car B"><label>Price A</label><input id="priceA" type="number"><label>Price B</label><input id="priceB" type="number"><label>Power A</label><input id="powerA" type="number"><label>Power B</label><input id="powerB" type="number"><label>Economy or range A</label><input id="ecoA" type="number"><label>Economy or range B</label><input id="ecoB" type="number"><label>Cargo A</label><input id="cargoA" type="number"><label>Cargo B</label><input id="cargoB" type="number"><button class="btn" onclick="compareCars()">Compare entered values</button>',
"running-cost-calculator":'<label>Annual fuel or electricity</label><input id="energy" type="number" value="1800"><label>Annual maintenance</label><input id="maintenance" type="number" value="700"><label>Annual insurance assumption</label><input id="insurance" type="number" value="1200"><label>Annual tax and registration</label><input id="tax" type="number" value="300"><label>Annual finance cost</label><input id="finance" type="number" value="0"><label>Annual depreciation estimate</label><input id="depreciation" type="number" value="3000"><button class="btn" onclick="calcRunning()">Calculate</button>'}
def tools():
    cards="".join(f'<article class="card"><span class="mono">Interactive tool</span><h3><a href="/tools/{s}/">{esc(t)}</a></h3><p>{esc(d)}</p></article>' for s,t,d in TOOLS)
    page("tools/index.html","Automotive Tools and Calculators","Eight working automotive calculators and tools with validated inputs and labelled assumptions.",
      f'<section class="page-hero"><div class="wrap"><span class="mono">Tools</span><h1>Automotive Tools</h1><p class="lede">Calculators for loans, depreciation, fuel, EV charging, maintenance, tires, comparisons and running costs.</p></div></section><section class="block"><div class="wrap"><div class="grid">{cards}</div></div></section>{newsletter()}',
      breadcrumbs=[("Tools",None)])
    add_search("Automotive Tools","/tools/","Eight calculators and tools","tool")
    for s,t,d in TOOLS:
        body=f'''<section class="page-hero"><div class="wrap"><span class="mono">Interactive tool</span><h1>{esc(t)}</h1><p class="lede">{esc(d)}</p></div></section>
<section class="block"><div class="wrap tool-grid"><div class="card"><h2>Inputs</h2>{TOOL_FORMS[s]}<p>Validated in your browser. Estimates use only your inputs and stated assumptions.</p></div>
<div class="result" id="toolResult" aria-live="polite"><p>Result</p><strong>Ready</strong><p>Enter values and calculate. No data is sent to a server.</p></div></div>
<div class="wrap">{ad()}<h2>How to use this result</h2><p>Use estimates for planning, then verify with lender, manufacturer, energy provider, insurer or official local sources. Country, tax, model year and trim can change the real figure.</p>
<p><a href="/tools/">All tools</a> | <a href="/glossary/">Glossary</a></p></div></section>{newsletter()}'''
        page(f"tools/{s}/index.html",t,d,body,breadcrumbs=[("Tools","/tools/"),(t,None)])
        add_search(t,f"/tools/{s}/",d,"tool")
# Glossary, explorers, legal, studio
def glossary():
    cards="".join(f'<article class="card"><span class="mono">{esc(g[0])}</span><h3><a href="/glossary/{slug(g[0])}/">{esc(g[1])}</a></h3><p>{esc(g[2])}</p></article>' for g in GLOSSARY)
    page("glossary/index.html","Automotive Glossary A to Z","A to Z automotive glossary with definitions, explanations, applications and related terms.",
      f'<section class="page-hero"><div class="wrap"><span class="mono">Glossary</span><h1>Automotive Glossary</h1><p class="lede">{len(GLOSSARY)} launch terms from ABS to VIN, each with its own page.</p></div></section><section class="block"><div class="wrap"><div class="grid">{cards}</div></div></section>{newsletter()}',breadcrumbs=[("Glossary",None)])
    add_search("Automotive Glossary","/glossary/","A to Z automotive terms","glossary")
    for abbr,term,definition,detail,related_terms in GLOSSARY:
        body=f'''<section class="page-hero"><div class="wrap"><span class="mono">Glossary term</span><h1>{esc(term)}</h1><p class="lede">{esc(definition)}</p></div></section>
<section class="block"><div class="wrap prose"><h2>Detailed explanation</h2><p>{esc(detail)} In automotive writing, {esc(abbr)} should be defined on first use and tied to the exact vehicle system, market and model year where relevant.</p>
<h2>Real world application</h2><p>When you meet {esc(term)} in a listing, review, owner manual or repair estimate, ask which vehicle, trim and market it describes, and whether the figure is manufacturer claimed, independently tested or estimated.</p>
<h2>Related terms</h2><p>{esc(related_terms)}. Browse the full <a href="/glossary/">A to Z glossary</a>.</p>
<h2>Relevant articles</h2>{article_cards(related("technology",3))}</div></section>{newsletter()}'''
        page(f"glossary/{slug(abbr)}/index.html",term,definition,body,breadcrumbs=[("Glossary","/glossary/"),(term,None)],seo_title=f"{term} Definition")
        add_search(term,f"/glossary/{slug(abbr)}/",definition,"glossary")
def explorers():
    brand_opts="".join(f'<option>{esc(b)}</option>' for b in CAT['brands'][3])
    page("vehicle-discovery/index.html","Vehicle Discovery Explorer","Discover vehicles by manufacturer, body style, fuel type, class and drivetrain using verified records only.",
     f'''<section class="page-hero"><div class="wrap"><span class="mono">Explorer</span><h1>Vehicle Discovery Explorer</h1><p class="lede">Filter the research framework by manufacturer, body style, fuel type, vehicle class and drivetrain. Only verified records are listed.</p></div></section>
<section class="block"><div class="wrap"><div class="grid"><div class="card"><label>Manufacturer</label><select id="discBrand"><option>All manufacturers</option>{brand_opts}</select>
<label>Body style</label><select><option>All body styles</option><option>Sedan</option><option>SUV</option><option>Hatchback</option><option>Pickup truck</option><option>Sports car</option></select>
<label>Fuel type</label><select><option>All fuel types</option><option>Petrol</option><option>Diesel</option><option>Hybrid</option><option>Plug-in hybrid</option><option>Electric</option></select>
<label>Drivetrain</label><select><option>All drivetrains</option><option>FWD</option><option>RWD</option><option>AWD</option><option>4WD</option></select>
<p>Prices and specifications are shown only where a verified local source, model year and trim are recorded. No invented inventory is shown.</p></div>
<div class="card"><h2>Model framework examples</h2><ul class="list">{''.join(f'<li><a href="/cars/{b}/{m}/">{esc(n)}</a><span>Framework</span></li>' for b,m,n in MODELS)}</ul></div>
<div class="card"><h2>Brand hubs</h2><p>{' | '.join(f'<a href="/brands/{slug(b)}/">{esc(b)}</a>' for b in CAT['brands'][3])}</p></div></div></div></section>{newsletter()}''',breadcrumbs=[("Vehicle Discovery",None)])
    add_search("Vehicle Discovery Explorer","/vehicle-discovery/","Manufacturer, body style, fuel and drivetrain discovery","tool")
    simple=[
     ("ownership-hub","Car Ownership Hub","Saved guides, maintenance tracker, ownership checklists and care resources in one local hub.",
      '<div class="grid"><article class="card"><h3>Maintenance tracker</h3><p>Local service history and reminders.</p><a href="/tools/car-maintenance-tracker/">Open tracker</a></article><article class="card"><h3>Saved guides</h3><p>Use Save guide on articles. Saved items stay in this browser on this device.</p></article><article class="card"><h3>Ownership checklist</h3><p>Service schedule, tires, fluids, documents, recalls and seasonal checks.</p><a href="/maintenance/">Maintenance hub</a></article></div>'),
     ("learning-center","Automotive Learning Center","Structured beginner paths for engines, vehicle systems, technology and safety fundamentals.",
      '<div class="grid">'+''.join(card(a) for a in by_slug(['essential-car-maintenance-every-owner-should-know','how-do-electric-cars-work','how-advanced-driver-assistance-systems-work','horsepower-vs-torque-explained','how-to-read-a-professional-car-review','understanding-vehicle-aerodynamics']))+'</div>'),
     ("timeline","Automotive Timeline","Major automotive milestones and innovations in an interactive visual timeline.",
      '<div class="timeline"><div><strong>Early automobiles</strong><p>Experimental motor cars and early electric vehicles explored personal mobility.</p></div><div><strong>Mass production</strong><p>Assembly line manufacturing made cars accessible to far more households.</p></div><div><strong>Safety era</strong><p>Seat belts, crash testing, airbags and stability control reshaped design.</p></div><div><strong>Electronic era</strong><p>ECUs, diagnostics, connectivity and driver assistance transformed control systems.</p></div><div><strong>Electric era</strong><p>Battery cost, charging networks and policy accelerated electric mobility.</p></div></div>'),
     ("recall-safety-hub","Recall and Safety Education Hub","How to check recalls through official country and manufacturer services, with VIN guidance.",
      '<div class="callout"><strong>Official lookup first:</strong> Use your country regulator or manufacturer recall service and enter the VIN exactly as shown on the vehicle and documents. Recall status is vehicle specific and date sensitive.</div><div class="grid">'+''.join(card(a) for a in by_slug(['understanding-vehicle-recalls','how-automotive-safety-ratings-work','understanding-common-dashboard-warning-lights']))+'</div><p>United States, United Kingdom, Canada, Australia and European recall systems are separate. Automotive does not mirror live recall data without an official feed.</p>'),
     ("studio","Local Editorial Studio","Local editorial planning studio for Automotive guides.",
      '<div class="card"><h2>Local draft planner</h2><label>Draft title</label><input id="draftTitle" placeholder="Article title"><label>Category</label><select>'+''.join(f'<option>{esc(c[1])}</option>' for c in CATEGORIES)+'</select><label>Notes</label><textarea rows="6"></textarea><p>Draft plans stay in this browser on this device.</p></div>')]
    for slug_,title,desc,inner in simple:
        page(f"{slug_}/index.html",title,desc,f'<section class="page-hero"><div class="wrap"><span class="mono">Automotive platform</span><h1>{esc(title)}</h1><p class="lede">{esc(desc)}</p></div></section><section class="block"><div class="wrap">{inner}</div></section>{newsletter()}',breadcrumbs=[(title,None)])
        add_search(title,f"/{slug_}/",desc,"category")
LEGAL_TEXT={
"about-us":"Automotive is an independent premium publication for car buyers, owners and enthusiasts. It combines magazine editorial, vehicle research, maintenance knowledge, technology explainers, comparisons, tools and a glossary. It does not sell cars, process finance, or claim manufacturer affiliation.",
"contact-us":"For corrections and technical reports, use the GitHub repository issue tracker. Do not send passwords, payment details or identity documents.",
"authors":"Launch content is published by the Automotive Editorial Team. Individual author profiles will be added only with real names, roles and verifiable backgrounds. No fake credentials or expert identities are used.",
"editorial-policy":"Original, useful, evidence based content. Market, model year and trim are labelled. Specifications require verified sources. Reviews distinguish research, first drive, road test and long term ownership. Corrections are welcomed and recorded.",
"review-methodology":"A review must state whether the vehicle was physically tested, which market and trim applied, and whether figures are manufacturer claimed, estimated or independently measured. Ratings are published only with a transparent scoring method. Launch guides are research based unless stated otherwise.",
"fact-checking-policy":"Facts are checked against manufacturer documentation, official regulators, safety bodies and reputable independent sources. Date sensitive claims carry context. Unverified prices, statistics and specifications are omitted rather than invented.",
"corrections-policy":"Errors are corrected promptly with the article update date changed. Material corrections should explain what changed. Readers can report issues through the repository until a public editorial inbox is connected.",
"sources-references":"Primary source types: manufacturer owner manuals and specification sheets for exact market and trim, official recall and regulator services, recognised safety testing bodies, and reputable technical references. Source traceability is required in the vehicle database.",
"privacy-policy":"This site does not run reader accounts or send a newsletter. Browser localStorage may store theme, recent searches, saved guides, maintenance records and newsletter interest on your device. No analytics or advertising identifiers are used.",
"terms":"Content is educational and provided without warranty. Vehicle decisions, repairs and purchases remain your responsibility. Brand names belong to their owners. Do not copy articles wholesale or present estimates as valuations.",
"disclaimer":"Automotive content is general education, not professional mechanical, legal, financial or safety advice for a specific vehicle. Safety critical repairs require qualified professionals and manufacturer procedures. Regulations and prices vary by country and date.",
"cookie-policy":"The static site uses localStorage for preferences and local tools, not advertising cookies. If analytics or AdSense are connected later, this policy and consent controls must be updated before activation.",
"advertise":"Automotive does not currently sell advertising placements, publish a rate card or claim audience statistics. Editorial coverage is independent of any commercial relationship.",
"search":"Search articles, categories, brands, glossary terms and tools with live suggestions, recent searches, popular searches and type filters.",
"404":"The page you requested could not be found. Use search or browse the category hubs."}
def legal():
    for slug_,title in LEGAL:
        if slug_=="search":
            body='''<section class="page-hero"><div class="wrap"><span class="mono">Discovery</span><h1>Search</h1><p class="lede">Live search across articles, categories, brands, glossary and tools.</p></div></section>
<section class="block"><div class="wrap"><label for="pageSearch">Search Automotive</label><input id="pageSearch" placeholder="EV charging, Toyota, horsepower">
<label for="pageType">Filter by type</label><select id="pageType"><option value="all">All types</option><option value="article">Articles</option><option value="category">Categories</option><option value="brand">Brands</option><option value="glossary">Glossary</option><option value="tool">Tools</option></select>
<p><strong>Popular searches:</strong> EV charging, used car inspection, warning lights, Toyota, car loan calculator.</p><div id="pageResults"><p>Start typing to search.</p></div></div></section>'''
            page("search/index.html",title,LEGAL_TEXT[slug_],body,breadcrumbs=[(title,None)],noindex=True); continue
        if slug_=="404":
            body=f'<section class="page-hero"><div class="wrap"><span class="mono">404</span><h1>404 Not Found</h1><p class="lede">{LEGAL_TEXT[slug_]}</p><a class="btn" href="/">Home</a><a class="btn dark" href="/search/">Search</a></div></section>'
            page("404.html",title,LEGAL_TEXT[slug_],body); continue
        body=f'''<section class="page-hero"><div class="wrap"><span class="mono">Automotive</span><h1>{esc(title)}</h1><p class="lede">{esc(LEGAL_TEXT[slug_])}</p></div></section>
<section class="block"><div class="wrap prose"><h2>What this means in practice</h2><p>{esc(LEGAL_TEXT[slug_])}</p>
<h2>Related pages</h2><p><a href="/about-us/">About</a> | <a href="/editorial-policy/">Editorial Policy</a> | <a href="/privacy-policy/">Privacy</a> | <a href="/terms/">Terms</a> | <a href="/disclaimer/">Disclaimer</a></p>
<p>Last updated 26 Dec 2026.</p></div></section>{newsletter()}'''
        page(f"{slug_}/index.html",title,LEGAL_TEXT[slug_],body,breadcrumbs=[(title,None)])
        add_search(title,f"/{slug_}/",LEGAL_TEXT[slug_][:120],"category")
def legacy_thumbnails():
    # Original editorial graphic per legacy article: unique descriptive
    # filename, category colour, article title. Honest illustration, not a
    # photograph; photo replacement stays in the queue (see ledger).
    colours=["#101214","#7a1020","#0f3057","#14532d","#4a2c6d","#7c4a03"]
    for a in ART:
        if not a.get('img','').endswith('.svg'): continue
        colour=colours[sum(ord(c) for c in a['slug'])%len(colours)]
        words=a['title'].split(); lines=[]; line=""
        for w in words:
            if len(line)+len(w)+1>34: lines.append(line); line=w
            else: line=(line+" "+w).strip()
        if line: lines.append(line)
        tspans="".join(f'<tspan x="80" dy="{0 if i==0 else 62}">{esc(l)}</tspan>' for i,l in enumerate(lines[:4]))
        svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="800" viewBox="0 0 1200 800" role="img" aria-label="{esc(a["alt"])}">'
             f'<rect width="1200" height="800" fill="{colour}"/>'
             f'<rect y="640" width="1200" height="160" fill="#000" opacity="0.35"/>'
             f'<path d="M180 620 L300 500 Q330 470 400 465 L760 465 Q840 465 900 520 L1010 620 Z" fill="#fff" opacity="0.92"/>'
             f'<circle cx="360" cy="625" r="52" fill="#101214"/><circle cx="360" cy="625" r="24" fill="#d9dee6"/>'
             f'<circle cx="840" cy="625" r="52" fill="#101214"/><circle cx="840" cy="625" r="24" fill="#d9dee6"/>'
             f'<rect x="80" y="86" width="220" height="10" fill="#D9272E"/>'
             f'<text x="80" y="180" font-family="Arial, Helvetica, sans-serif" font-size="54" font-weight="bold" fill="#ffffff">{tspans}</text>'
             f'<text x="80" y="730" font-family="Arial, Helvetica, sans-serif" font-size="34" fill="#ffffff">Automotive guide | {esc(CAT[a["cat"]][1])}</text></svg>')
        write(a['img'].lstrip('/'),svg)

def assets_and_meta():
    legacy_thumbnails()
    write("favicon.svg",'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="22" fill="#101214"/><path d="M18 66 L38 34 H62 L82 66 H70 L64 54 H36 L30 66 Z" fill="#fff"/><rect x="18" y="72" width="64" height="7" rx="3" fill="#D9272E"/></svg>')
    write("manifest.webmanifest",json.dumps({"name":"Automotive","short_name":"Automotive","start_url":"/","display":"standalone","background_color":"#101214","theme_color":"#D9272E","icons":[{"src":"/favicon.svg","sizes":"any","type":"image/svg+xml"}]}))
    write("robots.txt",f"User-agent: *\nAllow: /\nDisallow: /search/\nSitemap: {SITE}/sitemap.xml\n")
    csp=("default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
         "font-src 'self' https://fonts.gstatic.com; img-src 'self' data: https://images.pexels.com; "
         "connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'self'")
    redirects=[{"source":a["img"],"destination":a["img_src"],"permanent":False} for a in ART if a.get("img_src") and a.get("img","").startswith("/assets/thumbnails/")]
    write("vercel.json",json.dumps({"cleanUrls":True,"trailingSlash":True,"redirects":redirects,"headers":[{"source":"/(.*)","headers":[
      {"key":"Content-Security-Policy","value":csp},
      {"key":"X-Content-Type-Options","value":"nosniff"},{"key":"Referrer-Policy","value":"strict-origin-when-cross-origin"},
      {"key":"X-Frame-Options","value":"SAMEORIGIN"},{"key":"Permissions-Policy","value":"camera=(), microphone=(), geolocation=()"}]}]},indent=2))
    write("assets/search-index.json",json.dumps(SEARCH,indent=1))
    urls=sorted(set(PAGES))
    sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{SITE}{u}</loc><lastmod>{max(a.get('date','2026-12-26') for a in ART)}</lastmod></url>\n" for u in urls if u not in ("/404.html","/search/"))+"</urlset>\n"
    write("sitemap.xml",sm)
    return urls
def main():
    homepage(); category_pages(); articles(); brands(); tools(); glossary(); explorers(); legal()
    urls=assets_and_meta()
    print(json.dumps({"pages":len(urls),"categories":len(CATEGORIES),"subcategories":sum(len(c[3]) for c in CATEGORIES),
      "articles":len(ART),"brands":len(CAT['brands'][3]),"glossary":len(GLOSSARY),"tools":len(TOOLS),"search":len(SEARCH)},indent=2))
if __name__=="__main__": main()
