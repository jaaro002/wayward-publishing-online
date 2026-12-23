{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const make=(t,c,x)=>{const n=document.createElement(t);if(c)n.className=c;if(x)n.textContent=x;return n};
const P=window.PREVIEW,desk=$('.desk'),wide=matchMedia('(min-width:900px)');

// WordPress drops empty elements, so the clock may need creating.
let clock=$('.bar time');if(!clock&&$('.bar')){clock=make('time');$('.bar').append(clock)}
if(clock){const f=()=>{const d=new Date();clock.replaceChildren(make('i','',d.toLocaleDateString('en-US',{weekday:'short',month:'short',day:'numeric'})+'\u2002'),d.toLocaleTimeString('en-US',{hour:'numeric',minute:'2-digit'}))};f();setInterval(f,15000)}
const tick=$('.tick');
if(tick){const d=$('div',tick),c=d.cloneNode(true);c.ariaHidden='true';d.after(c);const b=make('button','','Stop');b.type='button';b.onclick=()=>{b.textContent=tick.classList.toggle('stop')?'Run':'Stop'};tick.append(b)}

addEventListener('click',async e=>{const b=e.target.closest('button.copy,.float .copy button');if(!b)return;try{await navigator.clipboard.writeText(b.dataset.copy||b.dataset.blocksEngineCopyText);b.textContent='Copied'}catch{b.textContent='Press and hold the address to copy'}});

if(desk){
  const root=new URL('./',location.href),open=new Map();let z=100,n=0,tabs=$('.dock .tabs');
  if(!tabs){tabs=make('div','tabs');$('.dock nav').before(tabs)}
  // A window's key is its path on the site, or its hash in the single-file preview.
  const key=a=>{
    if(P)return a.hash.length>1&&document.getElementById('t-'+a.hash.slice(1))?a.hash.slice(1):null;
    if(a.origin!==root.origin||!a.pathname.startsWith(root.pathname)||a.hash)return null;
    const k=a.pathname.slice(root.pathname.length).replace(/index\.html$/,'');return/^wp-|\.\w+$/.test(k)?null:k||null};
  const url=k=>P?'#'+(k||'home'):root.pathname+(k||'')+(location.protocol==='file:'?'index.html':'');
  const get=async k=>{
    if(P){const t=document.getElementById('t-'+k);return[t.dataset.t,t.content.cloneNode(true)]}
    const r=await fetch(url(k));if(!r.ok)throw r;
    const d=new DOMParser().parseFromString(await r.text(),'text/html'),b=$('.win .body',d),css=$('#core-block-supports-inline-css',d);
    if(css){const y=make('style','',css.textContent);document.head.append(y)}
    $$('[src],[href]',b).forEach(x=>{for(const q of['src','href'])if(x.hasAttribute(q)&&!/^(#|mailto:)/.test(x.getAttribute(q)))x.setAttribute(q,new URL(x.getAttribute(q),r.url).href)});
    const f=document.createDocumentFragment();f.append(...b.childNodes);return[$('.win>header b',d).textContent.trim(),f]};
  const front=k=>{open.forEach((w,q)=>{w.el.classList.toggle('top',q===k);w.tab.classList.toggle('on',q===k)});const w=open.get(k);if(w){w.el.style.zIndex=++z;w.tab.scrollIntoView({block:'nearest',inline:'nearest'})}};
  const topKey=()=>[...open].sort((a,b)=>b[1].el.style.zIndex-a[1].el.style.zIndex)[0]?.[0];
  const shut=(k,hist=true)=>{const w=open.get(k);if(!w)return;w.el.remove();w.tab.remove();open.delete(k);const t=topKey();if(t)front(t);if(hist)history.replaceState(null,'',url(t&&!t.startsWith('play:')?t:''));(t?$('.body',open.get(t).el):w.from?.isConnected&&w.from)?.focus?.({preventScroll:true})};
  const frame=(k,title,body,from)=>{
    const el=make('section','win float'),h=make('header'),x=make('button','','×'),m=make('button','max','⤢'),b=make('div','body'),tab=make('button','',title);
    el.setAttribute('role','dialog');el.ariaLabel=title;x.type=m.type=tab.type='button';x.ariaLabel='Close '+title;m.ariaLabel='Fill the screen';b.tabIndex=-1;
    h.append(x,make('b','',title),m);b.append(body);el.append(h,b);document.body.append(el);tabs.append(tab);
    if(!open.size)n=0;const o=n++%6,room=innerHeight-60-el.offsetHeight;el.style.left=Math.max(20,Math.min(innerWidth-800,innerWidth*.3)+o*34)+'px';el.style.top=Math.max(80,Math.min(96+o*26,room))+'px';
    x.onclick=()=>shut(k);m.onclick=()=>el.classList.toggle('full');tab.onclick=()=>{front(k);b.focus({preventScroll:true})};
    el.addEventListener('pointerdown',()=>front(k),true);
    h.addEventListener('pointerdown',e=>{if(e.target.closest('button')||!wide.matches||el.classList.contains('full'))return;h.setPointerCapture(e.pointerId);const r=el.getBoundingClientRect(),dx=e.clientX-r.left,dy=e.clientY-r.top;
      const mv=q=>{el.style.left=Math.max(120-r.width,Math.min(innerWidth-120,q.clientX-dx))+'px';el.style.top=Math.max(76,Math.min(innerHeight-100,q.clientY-dy))+'px'};
      h.addEventListener('pointermove',mv);h.addEventListener('lostpointercapture',()=>h.removeEventListener('pointermove',mv),{once:true})});
    open.set(k,{el,tab,from});front(k);b.focus({preventScroll:true});return el};
  const show=async(k,from,push=true)=>{
    if(open.has(k)){front(k);$('.body',open.get(k).el).focus({preventScroll:true})}
    else{let r;try{r=await get(k)}catch{location.href=url(k);return}if(!open.has(k))frame(k,r[0],r[1],from)}
    if(push&&location.href!==new URL(url(k),location.href).href)history.pushState(null,'',url(k))};

  document.addEventListener('click',e=>{
    const a=e.target.closest('a');if(!a||e.defaultPrevented||e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
    const album=a.dataset.album||a.href.match(/open\.spotify\.com\/album\/(\w+)/)?.[1];
    if(album&&!P){e.preventDefault();const f=make('iframe');f.src='https://open.spotify.com/embed/album/'+album;f.title='Spotify player';f.allow='autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture';const k='play:'+album;if(open.has(k))front(k);else{const w=frame(k,a.dataset.title||a.textContent.trim(),f,a);$('.body',w).classList.add('player');w.style.height='432px'}return}
    if(a.matches('.logo')){e.preventDefault();[...open.keys()].forEach(k=>shut(k,false));history.pushState(null,'',url(''));return}
    const k=key(a);if(k){e.preventDefault();show(k,a)}});
  addEventListener('keydown',e=>{if(e.key==='Escape'){const k=topKey();if(k)shut(k)}});
  const sync=()=>{const k=P?location.hash.slice(1).replace(/^home$/,''):location.pathname.slice(root.pathname.length).replace(/index\.html$/,'');
    if(k&&(!P||document.getElementById('t-'+k)))show(k,null,false);else[...open.keys()].forEach(q=>shut(q,false))};
  addEventListener('popstate',sync);if(P)sync();

  // Drag icons around. A short press still opens them.
  $$('.ic').forEach(i=>{const a=$('a',i);let moved=false,tx=0,ty=0;a.draggable=false;
    a.addEventListener('pointerdown',e=>{if(e.button||!wide.matches)return;moved=false;const sx=e.clientX-tx,sy=e.clientY-ty,ox=e.clientX,oy=e.clientY,b=i.getBoundingClientRect(),bx=b.left-tx,by=b.top-ty;
      const mv=q=>{if(!moved&&Math.hypot(q.clientX-ox,q.clientY-oy)<5)return;moved=true;i.classList.add('drag');
        tx=Math.max(-bx,Math.min(innerWidth-b.width-bx,q.clientX-sx));ty=Math.max(76-by,Math.min(innerHeight-60-b.height-by,q.clientY-sy));i.style.transform=`translate(${tx}px,${ty}px)`};
      const up=()=>{removeEventListener('pointermove',mv);i.classList.remove('drag')};addEventListener('pointermove',mv);addEventListener('pointerup',up,{once:true});addEventListener('pointercancel',up,{once:true})});
    a.addEventListener('click',e=>{if(moved){e.preventDefault();e.stopPropagation();moved=false}});
    i.reset=()=>{tx=ty=0;i.style.transform=''}});
  $('.tidy').onclick=()=>$$('.ic').forEach(i=>i.reset());
}
}
