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
/* industry finder (home) */
const fs=$('#finder');if(fs){const out=$('#fres');const tpl=JSON.parse($('#inddata').textContent);
 const show=k=>{const r=tpl[k];if(!r)return;out.innerHTML=`<a class="ph" href="${r.page}" aria-label="${r.ind} page"><div class="fr"><img src="${r.m}" alt="Phone view of the ${r.ind.toLowerCase()} concept preview" width="390" height="844"></div></a><div><span class="tag cp">Concept preview</span><h3>Websites for ${r.aud}</h3><p>${r.pitch}</p><div class="ctas"><a class="btn pr sm" href="${r.page}">See the ${r.ind.toLowerCase()} page</a><a class="btn gh sm" href="${r.demo}" target="_blank" rel="noopener">Open live demo ↗</a></div></div>`};
 fs.addEventListener('change',()=>show(fs.value));show(fs.value)}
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
})();
