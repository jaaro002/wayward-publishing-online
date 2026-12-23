{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const still=matchMedia('(prefers-reduced-motion:reduce)').matches;
const wait=ms=>new Promise(r=>setTimeout(r,ms));
const plat=$('.glass .plat');let busy=false;

// Pick a title strip: arm lifts, records swap, needle drops, section opens.
async function pick(a){
  if(busy)return;busy=true;
  const arm=$('.glass .arm'),old=$('.rec',plat),read=$('.read');
  $$('.strips a').forEach(x=>x.classList.toggle('on',x===a));
  read.textContent=`${a.dataset.code}: now playing ${a.dataset.name}`;
  if(!still){
    arm.classList.add('up');await wait(260);
    await old.animate([{transform:'none'},{transform:'translateY(170%)'}],{duration:330,easing:'ease-in',fill:'forwards'}).finished;
    const n=old.cloneNode(true);n.className=`rec ${a.dataset.sec}`;
    $('.lab span',n).textContent=a.dataset.name;$('.lab small',n).textContent=a.dataset.code;
    old.replaceWith(n);
    await n.animate([{transform:'translateY(170%)'},{transform:'translateY(-4%)',offset:.8},{transform:'none'}],{duration:480,easing:'ease-out'}).finished;
    n.classList.add('spin');arm.classList.remove('up');await wait(620);
  }
  busy=false;location.href=a.href;
}
if(plat){
  document.addEventListener('click',e=>{
    const a=e.target.closest('.strips a');
    if(!a||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||e.button)return;
    e.preventDefault();pick(a);
  });
  let last='';
  document.addEventListener('keydown',e=>{
    if(e.metaKey||e.ctrlKey||e.altKey||/^(input|textarea|select)$/i.test(e.target.tagName)||!plat.offsetParent)return;
    const k=e.key.toUpperCase();
    if(/^[ABC]$/.test(k)){last=k;$('.read').textContent=`${k}_`;return}
    if(last&&/^[12]$/.test(k)){const a=$(`.strips a[data-code="${last}${k}"]`);if(a)pick(a)}
    last='';
  });
  addEventListener('pageshow',()=>{busy=false});
}

// Records page: play a sleeve on the deck at the bottom of the screen.
const now=$('.now');
if(now){
  const close=()=>{now.hidden=true;$('.slot',now).replaceChildren();$$('.crate a.on').forEach(x=>x.classList.remove('on'));document.body.style.paddingBottom=''};
  document.addEventListener('click',e=>{
    const a=e.target.closest('.crate a[data-album]');
    if(!a||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
    e.preventDefault();close();a.classList.add('on');now.hidden=false;
    $('b',now).textContent=a.dataset.title;$('.t a',now).href=a.href;
    if(!window.PREVIEW){
      const f=document.createElement('iframe');
      f.src='https://open.spotify.com/embed/album/'+a.dataset.album;f.title='Spotify player: '+a.dataset.title;
      f.allow='autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture';$('.slot',now).append(f);
    }
    document.body.style.paddingBottom=now.offsetHeight+'px';$('button',now).focus({preventScroll:true});
  });
  $('button',now).addEventListener('click',()=>{const a=$('.crate a.on');close();a&&a.focus({preventScroll:true})});
}

const tab=$('.top nav [aria-current]');if(tab)tab.parentElement.scrollLeft=tab.offsetLeft-60;

const cp=$('#copy-mail');
if(cp)cp.addEventListener('click',async()=>{try{await navigator.clipboard.writeText('Waywardpublishing@gmail.com');cp.textContent='Copied'}catch{cp.textContent='Press and hold the address to copy'}});
}
