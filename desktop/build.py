#!/usr/bin/env python3
"""Build the Wayward Publishing desktop site.

  python3 build.py            -> dist/          (multi-page site for WordPress or any host)
  python3 build.py --preview  -> also preview.html (one self-contained file, for review only)

Every icon is a plain link to a real page. src/app.js opens those pages as windows on the desktop.
"""
import base64, html, json, re, shutil, sys
from datetime import date
from pathlib import Path
R=Path(__file__).parent; D=R/'dist'; e=html.escape
load=lambda n:json.loads((R/'content'/n).read_text())
POSTS,RECS,ARTS=load('posts.json'),load('records.json'),load('artists.json')
MAIL='Waywardpublishing@gmail.com'
SOC=[('Instagram','https://www.instagram.com/waywardpublishing/'),('TikTok','https://www.tiktok.com/@waywardpublishing.online'),('X','https://x.com/waywardps'),('LinkedIn','https://www.linkedin.com/company/wayward-publishing')]
NAV=[('records','Records'),('artists','Artists'),('results','Results'),('services','Services'),('journal','Journal'),('about','About'),('contact','Contact')]
def nice(d): x=date.fromisoformat(d); return f'{x:%B} {x.day}, {x.year}'
def sec(x,c=''): return f'<section class="sec {c}">{x}</section>'
def plist(ps): return '<ul class="list">'+''.join(f'<li><a href="{{{{journal/{p["slug"]}}}}}"><h3>{e(p["title"])}</h3><time datetime="{p["date"]}">{nice(p["date"])}</time><p>{e(p["excerpt"])}</p></a></li>' for p in ps)+'</ul>'

# ---------- desktop
SVG=lambda x:f'<svg class="doc-i" viewBox="0 0 62 76" aria-hidden="true"><path d="M1.5 1.5h42l17 17v56h-59z" fill="#fff" stroke="#111" stroke-width="3"/><path d="M43.500 1.500v17h17z" fill="#bbb" stroke="#111" stroke-width="3" stroke-linejoin="round"/>{x}</svg>'
CHART=SVG('<path d="M12 62V44h9v18zM26 62V33h9v29zM40 62V24h9v38z" fill="#111"/>')
TEXT=SVG('<path d="M11 18h22M11 29h38M11 39h38M11 49h38M11 59h24" stroke="#111" stroke-width="4"/>')
BOOK='<svg class="doc-i" viewBox="0 0 62 76" aria-hidden="true"><path d="M8 2h48a4 4 0 0 1 4 4v64a4 4 0 0 1-4 4H8z" fill="#111"/><path d="M16 2v72" stroke="#777" stroke-width="2"/><path d="M24 15h28v18H24z" fill="#fff"/><path d="M29 21h18M29 27h11" stroke="#111" stroke-width="3"/><path d="M2 13h11M2 26h11M2 39h11M2 52h11M2 64h11" stroke="#fff" stroke-width="6" stroke-linecap="round"/><path d="M2 13h11M2 26h11M2 39h11M2 52h11M2 64h11" stroke="#111" stroke-width="3" stroke-linecap="round"/></svg>'
MAILI='<svg class="doc-i" style="width:84px;height:60px" viewBox="0 0 84 60" aria-hidden="true"><path d="M1.500 1.500h81v57h-81z" fill="#fff" stroke="#111" stroke-width="3"/><path d="M2 58 32 28M82 58 52 28" stroke="#111" stroke-width="3"/><path d="M2 2l40 34L82 2z" fill="#d0d0d0" stroke="#111" stroke-width="3" stroke-linejoin="round"/></svg>'
def ic(k,name,pic,x,y,c=''): return f'<li class="ic {c}" style="--x:{x}%;--y:{y}%"><a href="{{{{{k}}}}}">{pic}<b>{e(name)}</b></a></li>'
def fold(s): return f'<span class="fold"><img src="@/t-{s}.jpg" alt="" width="220" height="220"></span>'
def pr(f,c,w,h): return f'<span class="pr {c}"><img src="@/t-{f}.jpg" alt="" width="{w}" height="{h}"></span>'
POS={'dylan':(33,17),'green-twins':(50.5,11),'canete':(43,30),'gion-carlo':(60,29),'okayche':(68,13),'welsh':(26,36),'liloceanwave':(53,45)}
A={a['slug']:a for a in ARTS}
ICONS=(ic('records','Records','<span class="cd"><img src="@/t-cd.jpg" alt="" width="720" height="720"></span>',3,12,'big')
+''.join(ic('artists/'+s,A[s]['name'],fold(s),*POS[s]) for s in POS)
+ic('about','About Jackson',pr('jackson','a',260,320),87,13)
+ic('results','Results',CHART,77.5,28)+ic('services','Services',TEXT,70.5,47)+ic('journal','Journal',BOOK,36,43)
+ic('journal/indie-meets-icon-dylan-seashells-now-featuring-jaden-smith','Seashells ft. Jaden',pr('jaden','b',240,340),84,43)
+ic('contact','Contact',MAILI,61.5,54)+ic('artists','All artists','<span class="fold"></span>',78,11))
TICK=['Drag anything around','Click a folder to meet an artist','Lemons: over a million Spotify plays','Fly, with Quatho and Jaden Smith: over 343,000','Alfreds Disguise: over 455,000','Side A beat six months of the last single in one','Got a release coming? Write to us']
HOME=f'''<main id="main" class="desk"><h1 class="word"><small>Doing business with the chronically online and musically inclined.</small>Wayward<span class="vh"> Publishing</span></h1><ul class="icons">{ICONS}</ul></main>'''

# ---------- windows
def rel(r):
    art=f'<img src="@/{r["img"]}" alt="Cover of {e(r["title"])}" loading="lazy" width="700" height="700">' if r.get('img') else f'<span class="slv" aria-hidden="true"><span>{e(r["title"].replace("Florida Daydream, Euphoric Horizon: ",""))}</span></span>'
    line=', '.join(x for x in (r['artist'],r['year']) if x)+'.'+(' '+r['note'] if r['note'] else '')
    at=f'href="{{{{{r["page"]}}}}}"' if r.get('page') else f'href="{r["url"]}"'+(f' data-album="{r["album"]}" data-title="{e(r["title"])}"' if r.get('album') else '')
    return f'<li><a {at}>{art}<h2>{e(r["title"])}</h2><p>{e(line)}</p></a></li>'
def crate(rs): return '<ul class="grid">'+''.join(map(rel,rs))+'</ul>'
RECORDS=sec('<h1>Records</h1><p class="lead">Releases from the Wayward catalog. Pick a sleeve to listen.</p>')+sec(crate(RECS),'g')
ARTISTS=sec('<h1>Artists</h1><p class="lead">The people whose music has come through Wayward since 2017.</p>')+sec('<ul class="grid">'+''.join(f'<li><a href="{{{{artists/{a["slug"]}}}}}"><img src="@/{a["img"]}" alt="{e(a["alt"])}" loading="lazy" width="700" height="700"><h2>{e(a["name"])}</h2><p>{e(a["kind"])}</p></a></li>' for a in ARTS)+'</ul>','g')
def artist(a):
    b=''.join(f'<a class="btn" href="{u}">{n}</a>' for n,u in a['links'])
    return sec(f'<div class="two"><img class="pic" src="@/{a["img"]}" alt="{e(a["alt"])}" width="700" height="700"><div><h1>{e(a["name"])}</h1><div class="lead">{a["body"]}</div>{f"<p class=btns>{b}</p>" if b else ""}</div></div>')+sec('<h2>More artists</h2>'+'<ul class="list">'+''.join(f'<li><a href="{{{{artists/{x["slug"]}}}}}"><h3>{e(x["name"])}</h3></a></li>' for x in ARTS if x is not a)+'</ul>','g')
DYLAN=sec('''<div class="two"><div><h1>dylAn</h1><p>An Afro-Latino artist from Woodland Hills, California, whose journey from skateparks to recording studios is as captivating as his music. Blending sun-soaked indie pop with alternative hip-hop, dylAn crafts a sound that's uniquely his own, a style described as &ldquo;Mr. Rogers' Neighborhood directed by Wes Anderson.&rdquo;</p><p>He is a member of Jaden Smith's MSFTSrep collective, and has been releasing with Wayward since <em>Alfreds Disguise</em> in 2018.</p><p class="btns"><a class="btn" href="https://open.spotify.com/artist/4TanQH1sxNEKzBvv9ZkSmn">Listen on Spotify</a></p></div><img class="pic" src="@/dylan-portrait.jpg" alt="dylAn sitting outdoors at dusk, dreadlocks across the face" width="1000" height="1500" style="aspect-ratio:4/5"></div>''')+sec('''<div class="two"><img class="pic" src="@/dylan-mic.jpg" alt="dylAn holding a microphone in front of a small crowd" width="589" height="885" style="aspect-ratio:1;object-position:50% 45%"><div><h2>&ldquo;A lot of times, working on music isn't necessarily working on music.&rdquo;</h2><p>From an Instagram Live after Side A came out, which also covered the knee injury that ended skateboarding, and the poem that started everything.</p><p><a href="{{journal/dylan-goes-live-q-a-session-on-florida-daydream-euphoric-horizon-side-a}}">Read the Q&amp;A</a></p></div></div>''','k')+sec('''<div class="two"><div><h2>With Jaden Smith</h2><p>Jaden features on <em>Fly</em> in 2019, alongside Quatho, and on <em>Seashells</em> in 2024.</p><p><a href="{{journal/indie-meets-icon-dylan-seashells-now-featuring-jaden-smith}}">The story of Seashells</a></p></div><img src="@/dylan-jaden.jpg" alt="Polaroid of dylAn and Jaden Smith sitting on a curb with their skateboards" width="700" height="990" style="width:250px;justify-self:center;transform:rotate(3deg)"></div>''','g')+sec('<h2>Releases</h2>'+crate([r for r in RECS if r['artist']=='dylAn']))
def cmp(n,a,b):
    x,y=(float(v.replace(',','')) for v in (a,b)); m=max(x,y)
    return f'<div class="cmp"><h3>{n}</h3>'+''.join(f'<div><span><i style="width:{v/m*100:.0f}%">{l}</i></span>{t}</div>' for v,l,t in((x,'EP, 1 month',a),(y,'Single, 6 months',b)))+'</div>'
RESULTS=sec('<h1>Results</h1><p class="lead">Three songs have passed 1.8 million Spotify plays between them, as of December 2026. Here is how two campaigns from summer 2024 went, including what fell short.</p><ul class="figs"><li><b>1M+</b>Lemons</li><li><b>455K+</b>Alfreds Disguise</li><li><b>343K+</b>Fly</li></ul>','k')+sec(f'''<h2>One month of the EP beat six months of the single</h2><p>For <em>Florida Daydream, Euphoric Horizon: Side A</em> we put an EP ahead of a single, backed by a pre-save campaign, email to past listeners and social promotion. It passed <em>don't ya know</em> on everything except total listeners.</p><div class="two" style="align-items:start;margin-top:26px"><div>{cmp("Streams","21,204","15,434")}{cmp("Saves","1,857","1,279")}{cmp("Playlist adds","1,706","1,291")}</div><div>{cmp("Streams per listener","4.4","3.1")}{cmp("Listeners","4,808","5,022")}</div></div><p><a href="{{{{journal/florida-daydream-euphoric-horizon-side-a-by-dylan-looking-at-our-results-after-1-month}}}}">Read the campaign notes</a></p>''')+sec('<h2>Before release day</h2><ul class="figs"><li><b>55.5%</b>email open rate, from 209 past pre-savers</li><li><b>1,089</b>views of the pre-save page</li><li><b>39</b>confirmed pre-saves</li><li><b>3.4%</b>email click-through rate</li></ul>','g')+sec('''<h2>Turning Discovery Mode on for the back catalog</h2><p>In July 2024 we flagged six older dylAn songs in Spotify's Discovery Mode while social media carried the new EP. Spotify takes a 30% commission on royalties from those plays, with nothing up front.</p><ul class="figs"><li><b>+372%</b>listeners, to 3,126</li><li><b>+333%</b>streams, to 3,970</li><li><b>2,719</b>new listeners</li><li><b>1.6%</b>of them saved a song or added it to a playlist</li></ul><p style="margin-top:24px"><a href="{{journal/dylan-s-spotify-discovery-mode-campaign-checking-july-s-results}}">Read the full breakdown</a></p>''')
SERVICES=sec('<h1>Services</h1><p class="lead">From getting a song onto the platforms to getting people to stay.</p>')+sec("<h2>Advertising campaigns</h2><p>We run campaigns on TikTok, Instagram and Spotify that help artists connect with their audience and expand their reach. Whether you're promoting a new release or building long-term engagement, each campaign is tailored to your goals.</p><p>That includes Spotify's Showcase and Discovery Mode, which put your music in front of the right listeners.</p>",'g')+sec("<h2>Music publishing</h2><p>Whether you want guidance on choosing a distribution platform or a fully managed release, we've got you covered. We work closely with you to make sure your music reaches the right audience, or manage the entire process on your behalf, royalties included.</p>")+sec('<h2>Marketing strategy</h2><p>Strategy sessions that turn career goals into a plan: identify your target audience, build a unique brand identity, and develop a marketing strategy that grows your fanbase across TikTok, Instagram and Spotify.</p>','g')+sec("<h2>Sound like something you're interested in?</h2><p>Tell us about the release and when you want it out.</p><p class=btns><a class=\"btn\" href=\"{{contact}}\">Get in touch</a></p>",'k')
JOURNAL=sec('<h1>Journal</h1><p class="lead">Release experiments, platform guides and dylAn news, first published in 2024.</p>')+sec(''.join(f'<h2>{c}</h2>{plist([p for p in POSTS if p["cat"]==c])}' for c in ['Campaign notes','dylAn','Guides']))
ABOUT=sec('''<div class="two"><div><h1>About</h1><p>Jackson Aaron started Wayward Publishing in 2017, as a student, to help independent artists distribute their music on platforms like Spotify and Apple Music. The first release with dylAn, <em>Alfreds Disguise</em>, followed in May 2018.</p><p>Since then it has grown to over 40 published songs, along with the campaigns, pre-saves and experiments that come with them. We write up what we learn, good and bad, in <a href="{{journal}}">the journal</a>.</p></div><img class="pic" src="@/jackson.jpg" alt="Jackson Aaron in a leather jacket and beanie in front of the Hofburg in Vienna" width="900" height="1200" style="aspect-ratio:4/5;object-position:50% 60%"></div>''')+sec('''<div class="two"><img class="pic" src="@/jackson-lisbon.jpg" alt="Jackson Aaron sitting on a stone wall above the rooftops of Lisbon" width="900" height="1200" style="aspect-ratio:1;object-position:50% 38%"><div><h2>Hear it from Jackson</h2><p>On the CEO Wisdom Podcast with Charles Cormier, Jackson talks about building a roster, balancing a startup with a full-time job, and how to tell whether an artist's campaign is working.</p><p class="btns"><a class="btn" href="https://m.youtube.com/watch?v=ALFX6d8dQHE">Watch on YouTube</a></p><p><a href="{{journal/wayward-publishing-founder-on-ceo-wisdom-podcast}}">See the timestamps</a></p></div></div>''','k')
CONTACT=sec(f'<h1>Contact</h1><p class="lead">Looking to promote your music, find a new audience, or establish your brand? Drop us a line.</p><p class="mail"><a href="mailto:{MAIL}">{MAIL}</a></p><p>Send a link to the music, the release date you have in mind, and what you want the release to do.</p><button class="btn copy" data-copy="{MAIL}" type="button">Copy address</button>')+sec('<h2>Or find us here</h2><ul class="list">'+''.join(f'<li><a href="{u}"><h3>{n}</h3></a></li>' for n,u in SOC)+'</ul>','g')
def post(p):
    more=[q for q in POSTS if q['cat']==p['cat'] and q is not p][:3]
    return sec(f'<article class="post"><h1>{e(p["title"])}</h1><p class="by">By Jackson Aaron, <time datetime="{p["date"]}">{nice(p["date"])}</time>. {p["minutes"]} minute read. <a href="{{{{journal}}}}">All posts</a></p>{p["body"]}</article>')+sec(f'<div class="post"><h2 style="margin-top:0">Keep reading</h2>{plist(more)}</div>','g')

PAGES={'':('Wayward Publishing','Music publishing and marketing for independent artists since 2017. Open a folder to meet the artists, hear the records and read campaign results.',HOME),
'records':('Records','Releases from the Wayward Publishing catalog: dylAn, Green Twins, Okayché, Welsh, Gion Carlo, Canete and liloceanwave.',RECORDS),
'artists':('Artists','The artists whose music has come through Wayward Publishing since 2017.',ARTISTS),
'results':('Results','Real campaign numbers: EP versus single, pre-saves, email and Spotify Discovery Mode.',RESULTS),
'services':('Services','Advertising campaigns, music publishing and marketing strategy for independent musicians.',SERVICES),
'journal':('Journal','Campaign notes, platform guides and artist news from Wayward Publishing.',JOURNAL),
'about':('About','The story of Wayward Publishing, founded by Jackson Aaron in 2017.',ABOUT),
'contact':('Contact','Looking to promote your music, find a new audience, or establish your brand? Drop Wayward Publishing a line.',CONTACT)}
for a in ARTS: PAGES['artists/'+a['slug']]=(a['name'],f'{a["name"]} on Wayward Publishing.',DYLAN if a['slug']=='dylan' else artist(a))
for p in POSTS: PAGES['journal/'+p['slug']]=(p['title'],p['excerpt'],post(p))

def bars(key):
    s=key.split('/')[0]
    nav=''.join(f'<a href="{{{{{k}}}}}"'+(' aria-current="page"' if k==key else '')+f'>{n}</a>' for k,n in NAV)
    top=f'<header class="bar"><a class="logo" href="{{{{}}}}"><i aria-hidden="true">W</i>Wayward Publishing</a><nav aria-label="Main">{nav}</nav><time></time></header>'
    soc=''.join(f'<a href="{u}">{n}</a>' for n,u in SOC)
    dock=f'<footer class="dock"><a class="go" href="{{{{contact}}}}">Start a campaign</a>'+('<button class="tidy" type="button">Tidy up</button><div class="tabs" role="group" aria-label="Open windows"></div>' if key=='' else '<a href="{{}}">Back to desktop</a>')+f'<nav aria-label="Social">{soc}</nav></footer>'
    return top+(f'<div class="tick"><div>{"".join(f"<span{c}>{e(t)}</span>" for t,c in zip(TICK,[" class=dr"]+[""]*9))}</div></div>' if key=='' else ''),dock
def page(key):
    t,_,b=PAGES[key]; top,dock=bars(key)
    if key: b=f'<main id="main" class="page"><div class="win top"><header><a href="{{{{}}}}" aria-label="Close and go to the desktop">&times;</a><b>{e(t)}</b></header><div class="body">{b}</div></div></main>'
    return top+b+dock
css,js=(R/'src/style.css').read_text(),(R/'src/app.js').read_text()

def build():
    shutil.rmtree(D,ignore_errors=True); shutil.copytree(R/'assets',D/'assets')
    (D/'assets/style.css').write_text(css.replace('@/','')); (D/'assets/app.js').write_text(js)
    for key,(t,d,_) in PAGES.items():
        up='../'*(key.count('/')+1 if key else 0)
        def link(m): assert m[1] in PAGES,m[1]; return (up+(m[1]+'/' if m[1] else '')) or './'
        x=re.sub(r'\{\{([^}]*)\}\}(?=")',link,page(key).replace('@/',up+'assets/'))
        title=t if key=='' else f'{t} | Wayward Publishing'
        f=D/key/'index.html'; f.parent.mkdir(parents=True,exist_ok=True)
        f.write_text(f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>{e(title)}</title>\n<meta name="description" content="{e(d)}">\n<meta property="og:title" content="{e(title)}">\n<meta property="og:description" content="{e(d)}">\n<link rel="icon" href="{up}assets/w-mark.png">\n<link rel="stylesheet" href="{up}assets/style.css">\n</head>\n<body>\n<a class="skip" href="#main">Skip to content</a>\n{x}\n<script src="{up}assets/app.js" defer></script>\n</body>\n</html>\n')
    print('dist:',len(PAGES),'pages')

def preview():
    """One file: the desktop, plus every page in a <template> that opens as a window."""
    ids={k:k.split('/')[-1][:60].rstrip('-') or 'home' for k in PAGES}; assert len(set(ids.values()))==len(ids)
    def uri(n): return f'data:{"font/woff2" if n.endswith("woff2") else "image/png" if n.endswith("png") else "image/jpeg"};base64,'+base64.b64encode((R/'assets'/n).read_bytes()).decode()
    fix=lambda s:re.sub(r'\{\{([^}]*)\}\}(?=")',lambda m:'#'+ids[m[1]],s)
    imgs={}
    def im(m): imgs[m[1]]=1; return f'data-src="{m[1]}"'
    tp=''.join(f'<template id="t-{ids[k]}" data-t="{e(t)}">'+re.sub(r'src="@/([^"]+)"',im,fix(b))+'</template>\n' for k,(t,_,b) in PAGES.items() if k)
    home=re.sub(r'@/([^"]+)',lambda m:uri(m[1]),fix(page('')))
    st=re.sub(r'@/([^)]+)',lambda m:uri(m[1]),css)
    s='Preview of the Wayward Publishing website, a music publisher for independent artists. The home page is a black and white computer desktop: folders for each artist, a spinning CD of records, and files for results, services, journal, about and contact. Icons can be dragged and open as windows. Also known as a desktop-style portfolio or retro OS website.'
    (R/'preview.html').write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Wayward Publishing desktop</title><meta name="claude:search" content="{s}"><style>{st}</style></head><body>{home}{tp}<script>window.PREVIEW=1;{{const I={json.dumps({k:uri(k) for k in imgs})};for(const t of document.querySelectorAll("template"))t.content.querySelectorAll("img[data-src]").forEach(i=>{{i.src=I[i.dataset.src];i.loading="lazy"}})}}</script><script>{js}</script></body></html>')
    print('preview:',(R/'preview.html').stat().st_size//1024,'KB')
build()
if '--preview' in sys.argv: preview()
