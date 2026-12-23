#!/usr/bin/env python3
"""Build the Wayward Publishing jukebox site.

  python3 build.py            -> dist/          (multi-page site, upload to WordPress or any host)
  python3 build.py --preview  -> also preview.html (one self-contained file, for review only)
"""
import base64, html, json, re, shutil, sys
from datetime import date
from pathlib import Path
R=Path(__file__).parent; D=R/'dist'; e=html.escape
SECS=[('A1','records','Records','the releases','press play'),('A2','artists','Artists','meet dylAn','and Green Twins'),
('B1','results','Results','what the campaigns','actually did'),('B2','services','Services','publishing, ads','and strategy'),
('C1','journal','Journal','notes from','the campaigns'),('C2','about','About','the story','since 2017')]
MAIL='Waywardpublishing@gmail.com'
SOC=[('Instagram','https://www.instagram.com/waywardpublishing/'),('TikTok','https://www.tiktok.com/@waywardpublishing.online'),('X','https://x.com/waywardps'),('LinkedIn','https://www.linkedin.com/company/wayward-publishing')]
POSTS=json.loads((R/'content/posts.json').read_text())
RECS=json.loads((R/'content/records.json').read_text())
ARM='''<svg class="arm" viewBox="0 0 200 300" aria-hidden="true"><defs><linearGradient id="m"><stop stop-color="#fff"/><stop offset=".5" stop-color="#9aa7b1"/><stop offset="1" stop-color="#e8edf0"/></linearGradient></defs><circle cx="156" cy="42" r="34" fill="#4c5761"/><circle cx="156" cy="42" r="26" fill="url(#m)"/><path d="M156 42 150 150Q146 200 92 238" fill="none" stroke="#59656f" stroke-width="13" stroke-linecap="round"/><path d="M156 42 150 150Q146 200 92 238" fill="none" stroke="#e8edf0" stroke-width="7" stroke-linecap="round"/><path d="m100 220 14 20-38 30-16-22z" fill="#23131f"/><circle cx="156" cy="42" r="9" fill="#23131f"/></svg>'''
def lab(n,c): return f'<div class="lab"><span>{n}</span><small>{c}</small></div>'
def rec(n,c,cls=''): return f'<div class="rec {cls}" aria-hidden="true">{lab(n,c)}</div>'
def nice(d): x=date.fromisoformat(d); return f'{x:%B} {x.day}, {x.year}'

def head(sec,h,p):
    code,_,name=next(s[:3] for s in SECS+[('C3','contact','Contact')] if s[1]==sec)
    return f'<header class="head {sec}"><div class="in"><h1>{h}</h1><p>{p}</p><div class="deck">{rec(name,code,"spin")}{ARM}</div></div></header>'
def plist(ps,tag='h3'):
    return '<ul class="list">'+''.join(f'<li><a href="{{{{journal/{p["slug"]}}}}}"><{tag} style="font-family:Shrikhand,serif">{e(p["title"])}</{tag}><time datetime="{p["date"]}">{nice(p["date"])}</time><p>{e(p["excerpt"])}</p></a></li>' for p in ps).replace(' style="font-family:Shrikhand,serif"','')+'</ul>'

# ---------- pages
strips=''.join(f'<li class="{s}"><a href="{{{{{s}}}}}" data-code="{c}" data-name="{n}" data-sec="{s}"><b>{c}</b><span><i>{a}</i><strong>{n}</strong><i>{b}</i></span></a></li>' for c,s,n,a,b in SECS)
HOME=f'''<section class="stage"><div class="juke"><div class="tube"><div>
<div class="sign"><h1>Wayward Publishing</h1><p>Doing business with the chronically online and musically inclined.</p></div>
<div class="works"><div class="glass"><div class="rack"></div><div class="plat"><div class="rec contact spin" aria-hidden="true"><div class="lab"><span><img src="@/w-mark.png" alt="" width="300" height="300"></span><small></small></div></div>{ARM}</div></div>
<ul class="strips">{strips}</ul></div>
<div class="sill"><p class="read" role="status">Pick a record to open a section</p><a class="btn" href="{{{{contact}}}}">Start a campaign</a></div>
</div></div></div></section>
<section class="band white"><div class="in two"><div><h2>A publishing and marketing company for independent artists</h2><p>Our mission is to help artists amplify their voices and succeed in today's competitive landscape, with fast and effective distribution, targeted marketing strategies and royalty management. Over 40 published songs so far, and millions of streams.</p><p><a href="{{{{services}}}}">See what we do</a></p></div>
<img class="pic" src="@/outstruct-fest.jpg" alt="Two performers sharing the stage at Outstruct Fest, a DJ behind them" width="1100" height="1100" style="aspect-ratio:5/4"></div></section>
<section class="band results" style="background:var(--c);color:var(--on)"><div class="in"><h2>One month of the EP beat six months of the single</h2><p>We ran the release of dylAn's <em>Florida Daydream, Euphoric Horizon: Side A</em> in summer 2024. Against his previous single, <em>don't ya know</em>:</p>
<ul class="figs"><li><b>+45%</b>saves</li><li><b>+43%</b>streams per listener</li><li><b>+37%</b>streams</li><li><b>+32%</b>playlist adds</li></ul><p style="margin:28px 0 0"><a href="{{{{results}}}}">Read the full campaign, including what fell short</a></p></div></section>
<section class="band lem"><div class="in"><h2>From the journal</h2>{plist(POSTS[:4])}<p style="margin:0"><a href="{{{{journal}}}}">All {len(POSTS)} posts</a></p></div></section>'''

def sleeve(r):
    c=r.get('color','records')
    art=f'<span class="slv {c}">{rec("","")}'+(f'<img src="@/{r["img"]}" alt="Cover of {e(r["title"])}" loading="lazy" width="700" height="700">' if r.get('img') else f'<span class="co"><em>Wayward</em></span><span class="hole">{lab(r["year"],"45 rpm")}</span>')+'</span>'
    return f'<li><a href="https://open.spotify.com/album/{r["album"]}" data-album="{r["album"]}" data-title="{e(r["title"])}, {e(r["artist"])}">{art}<h3>{e(r["title"])}</h3><p>{e(r["artist"])}, {r["year"]}. {e(r["note"])}</p></a></li>'
RECORDS=head('records','Records','Pull a sleeve to put it on the deck. Everything here came out with Wayward behind it.')+f'''<section class="band white"><div class="in"><ul class="crate">{"".join(map(sleeve,RECS))}</ul></div></section>
<aside class="now" aria-label="Now playing" hidden><div class="rec spin records" aria-hidden="true"><div class="lab"></div></div><div class="t"><b></b><a href="https://open.spotify.com/">Open in Spotify</a></div><div class="slot" style="flex:3;display:flex"></div><button type="button" aria-label="Close player">&times;</button></aside>'''

ARTISTS=head('artists','Artists','The people whose records are in the machine.')+f'''<section class="band white"><div class="in two"><div><h2>dylAn</h2><p>An Afro-Latino artist from Woodland Hills, California, whose journey from skateparks to recording studios is as captivating as his music. Blending sun-soaked indie pop with alternative hip-hop, dylAn crafts a sound that's uniquely his own, a style described as &ldquo;Mr. Rogers' Neighborhood directed by Wes Anderson.&rdquo;</p><p>He is a member of Jaden Smith's MSFTSrep collective, and has been releasing with Wayward since <em>Alfreds Disguise</em> in 2018.</p><p class="row" style="margin-top:24px"><a class="btn" href="https://open.spotify.com/artist/4TanQH1sxNEKzBvv9ZkSmn">Listen on Spotify</a><a href="{{{{records}}}}">See his records</a></p></div><img class="pic" src="@/dylan-portrait.jpg" alt="dylAn sitting outdoors at dusk in a blue and pink tie-dye shirt" width="1000" height="1500" style="aspect-ratio:1"></div></section>
<section class="band dark"><div class="in two"><img class="pic" src="@/dylan-mic.jpg" alt="dylAn holding a microphone in front of a small crowd" width="589" height="885" style="aspect-ratio:1;object-position:50% 45%"><div><p class="quote">&ldquo;A lot of times, working on music isn't necessarily working on music.&rdquo;</p><p>dylAn, on Instagram Live after the release of Side A. He also talked about the knee injury that ended skateboarding, the poem that started everything, and advice from Jaden Smith.</p><p><a href="{{{{journal/dylan-goes-live-q-a-session-on-florida-daydream-euphoric-horizon-side-a}}}}">Read the Q&amp;A</a></p></div></div></section>
<section class="band artists" style="background:var(--c)"><div class="in two"><div><h2>Seashells, with Jaden Smith</h2><p>Jaden has featured on two dylAn records with Wayward: <em>Fly</em> in 2019 and <em>Seashells</em> in 2024.</p><p><a href="{{{{journal/indie-meets-icon-dylan-seashells-now-featuring-jaden-smith}}}}">The story of Seashells</a></p></div><img src="@/dylan-jaden.jpg" alt="Polaroid of dylAn and Jaden Smith sitting on a curb with their skateboards" width="700" height="990" style="max-width:300px;justify-self:center;transform:rotate(3deg);box-shadow:0 14px 30px #0005" ></div></section>
<section class="band white"><div class="in two"><img class="pic" src="@/fall-night-01.jpg" alt="Cover of Fall Night 01 by Green Twins" width="700" height="700" style="max-width:420px"><div><h2>Green Twins</h2><p>An indie group whose debut single, <em>Fall Night 01</em>, came out with Wayward in June 2018.</p><p><a href="https://open.spotify.com/album/4tHxAT3bU4GXNTibgT0aqI">Listen on Spotify</a></p></div></div></section>'''

def cmp(n,a,b):
    A,B=(float(x.replace(',','')) for x in (a,b)); m=max(A,B)
    return f'<div class="cmp"><h3>{n}</h3><div class="bar a"><i style="width:{A/m*100:.0f}%">EP, 1 month</i>{a}</div><div class="bar"><i style="width:{B/m*100:.0f}%">Single, 6 months</i>{b}</div></div>'
RESULTS=head('results','Results','Two campaigns from summer 2024, with the numbers that worked and the ones that did not.')+f'''<section class="band white"><div class="in"><h2>Releasing an EP instead of another single</h2><p>For <em>Florida Daydream, Euphoric Horizon: Side A</em> we put an EP ahead of a single, and backed it with a pre-save campaign, email to past listeners and social promotion. After one month it had passed six months of <em>don't ya know</em> on everything except total listeners.</p>
<div class="two" style="align-items:start;margin-top:34px"><div>{cmp("Streams","21,204","15,434")}{cmp("Saves","1,857","1,279")}{cmp("Playlist adds","1,706","1,291")}</div><div>{cmp("Streams per listener","4.4","3.1")}{cmp("Listeners","4,808","5,022")}</div></div></div></section>
<section class="band results" style="background:var(--c);color:var(--on)"><div class="in"><h2>Before release day</h2><ul class="figs"><li><b>55.5%</b>email open rate, from 209 past pre-savers</li><li><b>1,089</b>views of the pre-save page</li><li><b>39</b>confirmed pre-saves</li><li><b>3.4%</b>email click-through rate</li></ul></div></section>
<section class="band white"><div class="in two" style="align-items:start"><div><h2>Turning Discovery Mode on for the back catalog</h2><p>In July 2024 we flagged six older dylAn songs in Spotify's Discovery Mode, while social media carried the new EP. Spotify takes a 30% commission on royalties from those plays, with nothing up front.</p><p><a href="{{{{journal/dylan-s-spotify-discovery-mode-campaign-checking-july-s-results}}}}">Read the full breakdown</a></p></div><ul class="figs" style="grid-template-columns:repeat(2,minmax(0,1fr))"><li><b>+372%</b>listeners, to 3,126</li><li><b>+333%</b>streams, to 3,970</li><li><b>2,719</b>new listeners</li><li><b>1.6%</b>of them saved a song or added it to a playlist</li></ul></div></section>
<section class="band lem"><div class="in"><h2>What we took from it</h2><p>EPs earned deeper listening than singles. Discovery Mode found new people quickly, but few of them stayed, so reach has to be paired with a reason to come back: email, social and a story worth following.</p><a class="btn w" href="{{{{contact}}}}">Plan a release with us</a></div></section>'''

SERVICES=head('services','Services','From getting a song onto the platforms to getting people to stay.')+'''<section class="band white"><div class="in">
<div class="svc"><h2>Advertising campaigns</h2><div><p>We run campaigns on TikTok, Instagram and Spotify that help artists connect with their audience and expand their reach. Whether you're promoting a new release or building long-term engagement, each campaign is tailored to your goals.</p><p>That includes Spotify's Showcase and Discovery Mode, which put your music in front of the right listeners.</p></div></div>
<div class="svc"><h2>Music publishing</h2><div><p>Whether you want guidance on choosing a distribution platform or a fully managed release, we've got you covered. We work closely with you to make sure your music reaches the right audience, or manage the entire process on your behalf, royalties included.</p></div></div>
<div class="svc"><h2>Marketing strategy</h2><div><p>Strategy sessions that turn career goals into a plan: identify your target audience, build a unique brand identity, and develop a marketing strategy that grows your fanbase across TikTok, Instagram and Spotify.</p></div></div>
</div></section><section class="band services" style="background:var(--c);color:var(--on)"><div class="in"><h2>Sound like something you're interested in?</h2><p>Tell us about the release and when you want it out.</p><a class="btn" href="{{contact}}">Get in touch</a></div></section>'''

JOURNAL=head('journal','Journal','Release experiments, platform guides and dylAn news, first published in 2024.')+'<section class="band white"><div class="in">'+''.join(f'<h2>{c}</h2>{plist([p for p in POSTS if p["cat"]==c])}' for c in ['Campaign notes','dylAn','Guides'])+'</div></section>'
ABOUT=head('about','About','A dynamic music publishing and marketing company, dedicated to empowering independent artists.')+f'''<section class="band white"><div class="in two"><div><h2>Our story</h2><p>Wayward Publishing does business with the chronically online and musically inclined.</p><p>Jackson Aaron started the company in 2017 to help independent artists distribute their music on platforms like Spotify and Apple Music. The first release with dylAn, <em>Alfreds Disguise</em>, followed in May 2018.</p><p>Since then it has grown to over 40 published songs, along with the campaigns, pre-saves and experiments that come with them. We write up what we learn, good and bad, in <a href="{{{{journal}}}}">the journal</a>.</p></div><img class="pic" src="@/jackson.jpg" alt="Jackson Aaron in a leather jacket and yellow beanie in front of the Hofburg in Vienna" width="900" height="1200" style="aspect-ratio:1;object-position:50% 55%"></div></section>
<section class="band about" style="background:var(--c)"><div class="in two"><img class="pic" src="@/jackson-lisbon.jpg" alt="Jackson Aaron sitting on a stone wall above the rooftops of Lisbon" width="900" height="1200" style="aspect-ratio:5/4;object-position:50% 38%"><div><h2>Hear it from Jackson</h2><p>On the CEO Wisdom Podcast with Charles Cormier, Jackson talks about building a roster, balancing a startup with a full-time job, and how to tell whether an artist's campaign is working.</p><p class="row"><a class="btn w" href="https://m.youtube.com/watch?v=ALFX6d8dQHE">Watch on YouTube</a><a href="{{{{journal/wayward-publishing-founder-on-ceo-wisdom-podcast}}}}">See the timestamps</a></p></div></div></section>'''
CONTACT=head('contact','Contact',"Looking to promote your music, find a new audience, or establish your brand? Drop us a line.")+f'''<section class="band lem"><div class="in"><h2>Write to us</h2><p class="mail" style="max-width:none"><a href="mailto:{MAIL}">{MAIL}</a></p><p>Send a link to the music, the release date you have in mind, and what you want the release to do.</p><button class="btn w" id="copy-mail" type="button">Copy address</button></div></section>
<section class="band white"><div class="in"><h2>Or find us here</h2><ul class="list" style="margin:0">'''+''.join(f'<li><a href="{u}"><h3>{n}</h3></a></li>' for n,u in SOC)+'</ul></div></section>'

def post(p):
    i=POSTS.index(p); more=[q for q in POSTS if q['cat']==p['cat'] and q is not p][:3]
    return f'<section class="band white"><article class="post"><p><a href="{{{{journal}}}}">Journal</a>, {p["cat"]}</p><h1>{e(p["title"])}</h1><p>By Jackson Aaron, <time datetime="{p["date"]}">{nice(p["date"])}</time>. {p["minutes"]} minute read.</p>{p["body"]}</article></section><section class="band journal" style="background:var(--lemon)"><div class="in"><h2>Keep reading</h2>{plist(more)}</div></section>'

PAGES={'':('Wayward Publishing','Music publishing and marketing for independent artists. Pick a record on the jukebox to explore releases, campaign results, services and the journal.','home',HOME),
'records':('Records','Releases published by Wayward Publishing, from Alfreds Disguise to Florida Daydream, Euphoric Horizon.','records',RECORDS),
'artists':('Artists','Meet dylAn, the genre-bending artist from Woodland Hills, California, and Green Twins.','artists',ARTISTS),
'results':('Results','Real campaign numbers from dylAn releases: EP versus single, pre-saves, email and Spotify Discovery Mode.','results',RESULTS),
'services':('Services','Advertising campaigns, music publishing and marketing strategy for independent musicians.','services',SERVICES),
'journal':('Journal','Campaign notes, platform guides and artist news from Wayward Publishing.','journal',JOURNAL),
'about':('About','The story of Wayward Publishing, founded by Jackson Aaron in 2017.','about',ABOUT),
'contact':('Contact','Looking to promote your music, find a new audience, or establish your brand? Drop Wayward Publishing a line.','contact',CONTACT)}
for p in POSTS: PAGES['journal/'+p['slug']]=(p['title'],p['excerpt'],'journal',post(p))

def chrome(key,sec,body):
    nav=''.join(f'<a class="{s}" href="{{{{{s}}}}}"'+(' aria-current="page"' if s==sec else '')+f'>{n}</a>' for s,n in [(s[1],s[2]) for s in SECS]+[('contact','Contact')])
    top='' if key=='' else f'<div class="top"><a href="{{{{}}}}">Wayward Publishing</a><nav aria-label="Main">{nav}</nav></div>'
    foot=f'<footer class="foot"><div class="in"><p><span style="font:400 24px Shrikhand,serif;color:var(--lemon)">Wayward Publishing</span><br>{MAIL}</p><nav aria-label="Footer">'+''.join(f'<a href="{{{{{s[1]}}}}}">{s[2]}</a>' for s in SECS)+'<a href="{{contact}}">Contact</a></nav></div></footer>'
    return top+f'<main id="main">{body}</main>'+foot
css=(R/'src/style.css').read_text(); js=(R/'src/app.js').read_text()

def build():
    shutil.rmtree(D,ignore_errors=True); shutil.copytree(R/'assets',D/'assets')
    (D/'assets/style.css').write_text(css.replace('@/','')); (D/'assets/app.js').write_text(js)
    for key,(t,d,sec,b) in PAGES.items():
        up='../'*(key.count('/')+1 if key else 0)
        x=chrome(key,sec,b).replace('@/',up+'assets/')
        def link(m):
            k=m[1]; assert k in PAGES,k
            return (up+(k+'/' if k else ''))or './'
        x=re.sub(r'\{\{([^}]*)\}\}(?=")',link,x)
        title=t if key=='' else f'{t} | Wayward Publishing'
        out=f'<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>{e(title)}</title>\n<meta name="description" content="{e(d)}">\n<meta property="og:title" content="{e(title)}">\n<meta property="og:description" content="{e(d)}">\n<link rel="icon" href="{up}assets/icon.svg">\n<link rel="stylesheet" href="{up}assets/style.css">\n</head>\n<body>\n<a class="skip" href="#main">Skip to content</a>\n{x}\n<script src="{up}assets/app.js" defer></script>\n</body>\n</html>\n'
        f=D/key/'index.html'; f.parent.mkdir(parents=True,exist_ok=True); f.write_text(out)
    print('dist:',len(PAGES),'pages')

def preview():
    """Everything in one file: pages become views switched by the URL hash."""
    ids={k:(('p-'+k.split('/')[1])[:60].rstrip('-') if '/' in k else k or 'home') for k in PAGES}
    assert len(set(ids.values()))==len(ids)
    uri=lambda n:f'data:{"font/woff2" if n.endswith("woff2") else "image/png" if n.endswith("png") else "image/jpeg"};base64,'+base64.b64encode((R/'assets'/n).read_bytes()).decode()
    out=''
    for k,(t,d,sec,b) in PAGES.items():
        x=re.sub(r'\{\{([^}]*)\}\}(?=")',lambda m:'#'+ids[m[1]],chrome(k,sec,b)).replace('id="main"','')
        out+=f'<div class="view" id="v-{ids[k]}" data-t="{e(t)}"{"" if k=="" else " hidden"}>{x}</div>\n'
    imgs={}
    def im(m): imgs[m[1]]=1; return f'data-src="{m[1]}" src="data:image/gif;base64,R0lGODlhAQABAAAAACwAAAAAAQABAAA="'
    out=re.sub(r'src="@/([^"]+)"',im,out)
    st=re.sub(r'@/(fonts/[^)]+)',lambda m:uri(m[1]),css).replace('@view-transition{navigation:auto}','')
    # Only the visible view keeps its transition name.
    st+='\n.view[hidden]{display:none}.rec{view-transition-name:none!important}'
    router='''window.PREVIEW=1;{const I=%s;const show=()=>{const h=location.hash.slice(1)||'home',v=document.getElementById('v-'+h)||document.getElementById('v-home');document.querySelectorAll('.view').forEach(x=>x.hidden=x!==v);v.querySelectorAll('img[data-src]').forEach(i=>{i.src=I[i.dataset.src];i.removeAttribute('data-src')});scrollTo(0,0)};addEventListener('hashchange',show);show()}'''%json.dumps({k:uri(k) for k in imgs})
    s='Preview of the Wayward Publishing website, a music publisher for independent artists. The home page is an illustrated jukebox: choose a typed title strip and a record drops onto the turntable to open that section. Bright sky blue, cherry red and lemon yellow. Also known as a vinyl record shop site or interactive record player.'
    (R/'preview.html').write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Wayward Publishing jukebox</title><meta name="claude:search" content="{s}"><style>{st}</style></head><body>{out}<script>{router}</script><script>{js}</script></body></html>')
    print('preview:',(R/'preview.html').stat().st_size//1024,'KB')
build()
if '--preview' in sys.argv: preview()
