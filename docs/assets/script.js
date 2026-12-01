(()=>{const d=document,$=(s,c=d)=>c.querySelector(s),$$=(s,c=d)=>[...c.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;d.documentElement.classList.remove('no-js');
const TEL='+19045391244',EMAIL='rgwebd@gmail.com';
/* intro: home only, once per session */
const boot=$('.boot');if(boot){let seen=false;try{seen=sessionStorage.getItem('rgw-boot')}catch(e){}
 if(RM||seen){boot.remove()}else{try{sessionStorage.setItem('rgw-boot','1')}catch(e){}boot.hidden=false;
  const end=()=>{if(!boot.isConnected)return;boot.classList.add('out');setTimeout(()=>boot.remove(),520)};
  setTimeout(end,2100);addEventListener('keydown',end,{once:true});boot.addEventListener('click',end)}}
/* header + progress + mobile bar */
const hdr=$('.hdr'),prog=$('.prog'),mbar=$('.mbar');
const onS=()=>{const y=scrollY,h=d.documentElement.scrollHeight-innerHeight;hdr&&hdr.classList.toggle('scrolled',y>10);prog&&prog.style.setProperty('--sp',h>0?(y/h).toFixed(4):0);mbar&&mbar.classList.toggle('show',y>420)};
addEventListener('scroll',onS,{passive:true});onS();
/* mobile nav */
const mb=$('.mbtn'),mn=$('#mnav');if(mb&&mn){const set=o=>{mb.setAttribute('aria-expanded',o);mn.hidden=!o;d.body.style.overflow=o?'hidden':''};
 mb.addEventListener('click',()=>set(mb.getAttribute('aria-expanded')!=='true'));
 addEventListener('keydown',e=>{if(e.key==='Escape')set(false)});$$('a',mn).forEach(a=>a.addEventListener('click',()=>set(false)))}
/* reveals */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('[data-r]').forEach(el=>RM?el.classList.add('in'):io.observe(el));
/* starfield */
const cv=$('canvas.stars');if(cv){const x=cv.getContext('2d');let W,H,S=[],run=true,raf;const dpr=Math.min(devicePixelRatio||1,2);
 const size=()=>{W=cv.clientWidth;H=cv.clientHeight;cv.width=W*dpr;cv.height=H*dpr;x.setTransform(dpr,0,0,dpr,0,0);const n=Math.min(240,Math.round(W*H/7000));S=Array.from({length:n},()=>({x:Math.random()*W,y:Math.random()*H,r:Math.random()*1.3+.2,a:Math.random(),s:Math.random()*.015+.003,v:Math.random()*.12+.02,c:Math.random()<.15?'255,170,140':Math.random()<.3?'150,230,255':'255,255,255'}))};
 const draw=()=>{x.clearRect(0,0,W,H);for(const s of S){s.a+=s.s;s.y-=s.v;if(s.y<0){s.y=H;s.x=Math.random()*W}const o=.35+.65*Math.abs(Math.sin(s.a));x.fillStyle=`rgba(${s.c},${o})`;x.beginPath();x.arc(s.x,s.y,s.r,0,6.283);x.fill()}};
 const loop=()=>{draw();if(run)raf=requestAnimationFrame(loop)};size();addEventListener('resize',size);
 if(RM){draw()}else{new IntersectionObserver(es=>{run=es[0].isIntersecting;if(run){cancelAnimationFrame(raf);loop()}}).observe(cv)}}
/* deploy log typing */
const term=$('.term pre');if(term){const steps=$$('.steps li');const full=term.innerHTML;const lines=full.split('\n');
 const fin=()=>{term.innerHTML=full+'<span class="cur"></span>';steps.forEach(s=>s.classList.add('on'))};
 if(RM){fin()}else{term.style.minHeight=term.offsetHeight+'px';term.innerHTML='<span class="cur"></span>';let started=false;
  new IntersectionObserver((es,o)=>{if(!es[0].isIntersecting||started)return;started=true;o.disconnect();let i=0;
   const tick=()=>{i++;term.innerHTML=lines.slice(0,i).join('\n')+'<span class="cur"></span>';const t=lines[i-1]||'';
    if(t.includes('data-s="1"'))steps[0]&&steps[0].classList.add('on');if(t.includes('data-s="2"'))steps[1]&&steps[1].classList.add('on');if(t.includes('data-s="3"'))steps[2]&&steps[2].classList.add('on');
    if(i<lines.length)setTimeout(tick,t.trim()===''?120:340);else fin()};tick()},{threshold:.4}).observe(term)}}
/* gallery filters */
const gal=$('#gallery');if(gal){const cards=$$('.card',gal),chips=$$('[data-g]'),q=$('#gq'),sel=$('#gi'),cnt=$('#gcount'),empty=$('#gempty');let g='all';
 const apply=()=>{const t=(q.value||'').trim().toLowerCase(),iv=sel.value;let n=0;cards.forEach(c=>{const ok=(g==='all'||c.dataset.grp===g)&&(!iv||c.dataset.ind===iv)&&(!t||c.dataset.s.includes(t));c.hidden=!ok;if(ok)n++});cnt.textContent=`Showing ${n} of ${cards.length} concept previews`;empty.hidden=n>0};
 chips.forEach(b=>b.addEventListener('click',()=>{g=b.dataset.g;chips.forEach(x=>x.setAttribute('aria-pressed',x===b));sel.value='';apply()}));
 q.addEventListener('input',apply);sel.addEventListener('change',()=>{if(sel.value){g='all';chips.forEach(x=>x.setAttribute('aria-pressed',x.dataset.g==='all'))}apply()});
 const h=location.hash.slice(1);if(h&&sel.querySelector(`option[value="${h}"]`)){sel.value=h}apply()}
/* free preview form: builds a text or email to Reese */
$$('form.pvf').forEach(f=>{const err=$('.err',f);
 const build=()=>{const v=n=>(f.elements[n]&&f.elements[n].value||'').trim();
  if(!v('biz')||!v('link')||!v('name')||!v('phone')){err.textContent='Please fill in all four fields so Reese can build your preview and reach you.';const bad=['biz','link','name','phone'].find(n=>!v(n));f.elements[bad].focus();return null}
  err.textContent='';return `Free website preview request\nBusiness: ${v('biz')}\nGoogle/Facebook link: ${v('link')}\nName: ${v('name')}\nPhone: ${v('phone')}`};
 f._build=build;
 f.addEventListener('submit',e=>{e.preventDefault();const m=build();if(!m)return;const ios=/iPad|iPhone|iPod|Macintosh/.test(navigator.userAgent)&&'ontouchend' in d;location.href=`sms:${TEL}${ios?'&':'?'}body=${encodeURIComponent(m)}`});
 $('[data-mail]',f).addEventListener('click',()=>{const m=build();if(!m)return;location.href=`mailto:${EMAIL}?subject=${encodeURIComponent('Free website preview request')}&body=${encodeURIComponent(m)}`})});
/* easter egg: type "live" */
let buf='';addEventListener('keydown',e=>{if(e.target.closest&&e.target.closest('input,textarea,select'))return;buf=(buf+(e.key||'')).slice(-4).toLowerCase();if(buf==='live'){buf='';
 const t=d.createElement('div');t.className='toast';t.textContent='● You just went live';t.setAttribute('role','status');d.body.appendChild(t);
 if(!RM)for(let i=0;i<26;i++){const s=d.createElement('span');s.className='spark';s.textContent='✦';s.style.left=innerWidth/2+'px';s.style.top='110px';s.style.setProperty('--x',(Math.random()*600-300)+'px');s.style.setProperty('--y',(Math.random()*400+40)+'px');d.body.appendChild(s);setTimeout(()=>s.remove(),1700)}
 setTimeout(()=>t.remove(),2600)}});
/* ===== live interactive windows ===== */
const SCR=d.currentScript&&d.currentScript.src||'';const AB=SCR.replace(/assets\/script\.js.*$/,'')+'assets/work/';
const SBX='allow-scripts allow-same-origin allow-forms allow-popups allow-popups-to-escape-sandbox';
const host=u=>u.replace(/^https?:\/\//,'').replace(/\/$/,'');
function fit(lw){const st=$('.lw-stage',lw);if(!st)return;const ph=lw.dataset.mode==='phone';const inM=!!lw.closest('.lwm-body');
 const w=st.clientWidth,h=inM?st.clientHeight:Infinity;let s;
 if(ph){s=Math.min(1,(w-26)/390,(h-40)/780);if(!inM&&innerWidth<700)s=Math.min(s,innerHeight*.72/780)}else s=Math.min(w/1280,h/800);
 lw.style.setProperty('--s',Math.max(.2,s).toFixed(4))}
function mount(lw){if(lw._f)return;const f=d.createElement('iframe');f.src=lw.dataset.src;f.title='Live demo: '+(lw.dataset.title||host(lw.dataset.src));f.setAttribute('sandbox',SBX);f.setAttribute('referrerpolicy','strict-origin-when-cross-origin');
 f.addEventListener('load',()=>lw.classList.add('loaded'));$('.lw-vp',lw).appendChild(f);lw._f=f;lw.classList.add('mounted');setTimeout(()=>lw.classList.add('loaded'),6000)}
function setSrc(lw,src){lw.dataset.src=src;const u=$('.lw-url',lw);if(u){u.textContent=host(src);u.title=src}const o=$('.lw-open',lw);if(o)o.href=src;
 if(lw._f){lw.classList.remove('loaded');lw._f.src=src;setTimeout(()=>lw.classList.add('loaded'),6000)}else mount(lw)}
function setMode(lw,m){lw.dataset.mode=m;$$('.lw-tog button',lw).forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===m));fit(lw)}
const ro=new ResizeObserver(es=>es.forEach(e=>fit(e.target.closest('.lw'))));
const lio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){mount(e.target);lio.unobserve(e.target)}}),{rootMargin:'200px'});
function initLW(lw,auto=true){fit(lw);ro.observe($('.lw-stage',lw));const t=$('.lw-try',lw);t&&t.addEventListener('click',()=>mount(lw));
 $$('.lw-tog button',lw).forEach(b=>b.addEventListener('click',()=>setMode(lw,b.dataset.m)));if(auto)lio.observe(lw)}
$$('.lw').forEach(lw=>{if(innerWidth<700&&lw.classList.contains('lw-ind'))setMode(lw,'phone');initLW(lw)});
function lwHTML(o,mode){const k=o.k;return `<div class="lw" data-src="${o.src}" data-title="${o.title}" data-mode="${mode}"><div class="lw-bar"><span class="lw-dots" aria-hidden="true"></span><span class="lw-url" title="${o.src}">${host(o.src)}</span><div class="lw-tog" role="group" aria-label="Preview size"><button type="button" data-m="desktop" aria-pressed="${mode==='desktop'}">Desktop</button><button type="button" data-m="phone" aria-pressed="${mode==='phone'}">Phone</button></div><a class="lw-open" href="${o.src}" target="_blank" rel="noopener">Open full site ↗</a></div><div class="lw-stage"><div class="lw-box"><div class="lw-vp"><img class="lw-pd" src="${AB}${k}-d.webp" alt=""><img class="lw-pm" src="${AB}${k}-m.webp" alt=""><span class="lw-load" aria-hidden="true">Loading live site…</span></div></div></div></div>`}
/* modal */
const M=$('#lwm');let lastF=null;
function closeM(){if(!M||M.hidden)return;M.hidden=true;$('.lwm-body',M).innerHTML='';d.body.classList.remove('lwm-open');lastF&&lastF.focus&&lastF.focus()}
function openM(o){if(!M)return;lastF=d.activeElement;$('#lwm-t',M).textContent=o.title;const tg=$('.lwm-tag',M);tg.className='lwm-tag tag '+(o.tag==='live'?'live':'cp');tg.textContent=o.tag==='live'?'Live client site':'Concept preview';
 const pg=$('.lwm-page',M);if(o.page){pg.hidden=false;pg.href=o.page;pg.textContent='Websites for '+(o.aud||'').toLowerCase()+' →'}else pg.hidden=true;
 $('.lwm-body',M).innerHTML=lwHTML(o,innerWidth<700?'phone':'desktop');M.hidden=false;d.body.classList.add('lwm-open');const lw=$('.lw',M);initLW(lw,false);mount(lw);requestAnimationFrame(()=>fit(lw));$('.lwm-x',M).focus()}
if(M){$('.lwm-x',M).addEventListener('click',closeM);M.addEventListener('click',e=>{if(e.target===M)closeM()});
 addEventListener('keydown',e=>{if(M.hidden)return;if(e.key==='Escape'){e.preventDefault();closeM()}else if(e.key==='Tab'){const f=$$('a[href]:not([hidden]),button:not([hidden]),iframe',M).filter(x=>x.offsetParent!==null);if(!f.length)return;const a=f[0],z=f[f.length-1];if(e.shiftKey&&d.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&d.activeElement===z){e.preventDefault();a.focus()}}});
 d.addEventListener('click',e=>{const b=e.target.closest('[data-modal]');if(!b)return;e.preventDefault();openM({src:b.dataset.modal,k:b.dataset.k,title:b.dataset.title,tag:b.dataset.tag,page:b.getAttribute('data-page'),aud:b.dataset.aud})})}
/* home finder: live demo swaps on selection */
const fs=$('#finder');if(fs){const D=JSON.parse($('#inddata').textContent),lw=$('.lw-fin'),chips=$$('[data-pick]');let cur=fs.value;
 const pick=k=>{const r=D[k];if(!r)return;cur=k;fs.value=k;chips.forEach(c=>c.setAttribute('aria-pressed',c.dataset.pick===k));
  $('#fres-h').textContent='Websites for '+r.aud;$('#fres-p').textContent=r.pitch;$('#fres-b').innerHTML='Demo: <b></b>, '+r.city;$('#fres-b b').textContent=r.biz;
  const pg=$('#fres-page');pg.href=r.page;pg.textContent='See the '+r.ind.toLowerCase()+' page';
  $('.lw-pd',lw).src=r.d;$('.lw-pm',lw).src=r.m;lw.dataset.title=r.biz;setSrc(lw,r.demo)};
 fs.addEventListener('change',()=>pick(fs.value));chips.forEach(c=>c.addEventListener('click',()=>pick(c.dataset.pick)));
 const eager=()=>setTimeout(()=>mount(lw),800);d.readyState==='complete'?eager():addEventListener('load',eager);
 $('#fres-expand').addEventListener('click',()=>{const r=D[cur];openM({src:r.demo,k:cur,title:r.biz,tag:'cp',page:r.page,aud:r.aud})})}
})();
