const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');
 const b=e.target.querySelector('b[data-n]');if(b&&!b.dataset.done){b.dataset.done=1;const n=+b.dataset.n;let i=0;b.textContent=0;const t=setInterval(()=>{b.textContent=++i;if(i>=n)clearInterval(t)},160)}
 io.unobserve(e.target)}}),{threshold:.15});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));

document.querySelector('.rows')&&(function(){
 const rows=[...document.querySelectorAll('.row')],imgs=[...document.querySelectorAll('.frame img')],list=document.querySelector('.rows');
 const num=document.getElementById('tagnum'),txt=document.getElementById('tagtxt');
 let i=0,timer=null;
 function show(n){i=n;rows.forEach((r,k)=>{r.classList.toggle('on',k===n);if(k===n){const b=r.querySelector('.bar');b.style.animation='none';b.offsetWidth;b.style.animation=''}});
  imgs.forEach((m,k)=>m.classList.toggle('on',k===n));num.textContent='0'+(n+1);txt.textContent=rows[n].querySelector('.rt').textContent}
 const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
 function start(){if(reduce)return;stop();timer=setInterval(()=>show((i+1)%rows.length),5000)}
 function stop(){clearInterval(timer)}
 rows.forEach((r,k)=>{r.addEventListener('mouseenter',()=>{list.classList.add('paused');stop();show(k)});r.addEventListener('click',()=>{list.classList.add('paused');stop();show(k)});r.addEventListener('focus',()=>{list.classList.add('paused');stop();show(k)})});
 list.addEventListener('mouseleave',()=>{list.classList.remove('paused');start()});
 if(reduce)list.classList.add('paused');
 new IntersectionObserver(es=>es.forEach(e=>e.isIntersecting?start():stop()),{threshold:.3}).observe(list);
})();
(function(){
 const btn=document.querySelector('.menu-btn'),panel=document.getElementById('mnav');
 function set(open){document.body.classList.toggle('menu-open',open);btn.setAttribute('aria-expanded',open);btn.setAttribute('aria-label',open?'Close menu':'Open menu')}
 btn.addEventListener('click',()=>set(!document.body.classList.contains('menu-open')));
 panel.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>set(false)));
 document.addEventListener('keydown',e=>{if(e.key==='Escape')set(false)});
 matchMedia('(min-width:1181px)').addEventListener('change',e=>{if(e.matches)set(false)});
})();
document.querySelectorAll('.route').forEach(b=>b.addEventListener('click',()=>{
 document.querySelectorAll('.route').forEach(x=>x.classList.toggle('on',x===b));
 const sel=document.querySelector('#f select[name=topic]');sel.value=b.dataset.topic;
 const n=document.querySelector('#f input[name=name]');n.focus({preventScroll:true});
 if(matchMedia('(max-width:900px)').matches)document.getElementById('f').scrollIntoView({behavior:'smooth',block:'center'});
}));
const form=document.getElementById('f');form&&form.addEventListener('submit',e=>{e.preventDefault();document.getElementById('msg').textContent='Thank you. This is a demo form, so nothing has been sent yet.'});

// desktop dropdowns: click / keyboard support (hover handled in CSS)
document.querySelectorAll('.top nav .dd').forEach(dd=>{
 const b=dd.querySelector('button');
 b.addEventListener('click',e=>{e.stopPropagation();const o=!dd.classList.contains('open');document.querySelectorAll('.top nav .dd.open').forEach(x=>{x.classList.remove('open');x.querySelector('button').setAttribute('aria-expanded','false')});dd.classList.toggle('open',o);b.setAttribute('aria-expanded',o)});
});
document.addEventListener('click',()=>document.querySelectorAll('.top nav .dd.open').forEach(x=>{x.classList.remove('open');x.querySelector('button').setAttribute('aria-expanded','false')}));
document.addEventListener('keydown',e=>{if(e.key==='Escape')document.querySelectorAll('.top nav .dd.open').forEach(x=>{x.classList.remove('open');x.querySelector('button').setAttribute('aria-expanded','false')})});
// news filters
document.querySelectorAll('.tabs').forEach(t=>{
 const items=[...document.querySelectorAll('[data-kind]')];
 t.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{
  t.querySelectorAll('button').forEach(x=>{x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b)});
  const k=b.dataset.filter;items.forEach(i=>i.hidden=!(k==='all'||i.dataset.kind===k));
 }));
});
