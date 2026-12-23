/* CADA site script — shared by every page */
(function(){
'use strict';
const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
const WPC=window.CADA_WP||{};const FORM_ENDPOINT=WPC.endpoint||'';function wpu(k,q){const u=WPC[k]||'/';return q?u+(u.indexOf('?')<0?'?':'&')+q:u}
const store={get(k,d){try{const v=localStorage.getItem(k);return v?JSON.parse(v):d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v));return true}catch(e){return false}},del(k){try{localStorage.removeItem(k)}catch(e){}}};
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- reveal on scroll + counters ---------- */
function count(el){
  const end=parseFloat(el.dataset.count),dec=(el.dataset.count.split('.')[1]||'').length,pre=el.dataset.pre||'',suf=el.dataset.suf||'';
  const fmt=v=>pre+v.toLocaleString('en-IN',{minimumFractionDigits:dec,maximumFractionDigits:dec})+suf;
  if(reduce){el.textContent=fmt(end);return}
  const t0=performance.now(),dur=1400;
  (function step(t){const p=Math.min(1,(t-t0)/dur),e=1-Math.pow(1-p,3);el.textContent=fmt(+(end*e).toFixed(dec));if(p<1)requestAnimationFrame(step)})(t0);
}
const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;e.target.classList.add('in');$$('[data-count]',e.target).forEach(c=>{if(!c.dataset.done){c.dataset.done=1;count(c)}});io.unobserve(e.target)}),{threshold:.12});
$$('.reveal').forEach(el=>io.observe(el));

/* ---------- mobile menu ---------- */
const menuBtn=$('.menu-btn'),mnav=$('#mnav');
function setMenu(open){document.body.classList.toggle('menu-open',open);menuBtn.setAttribute('aria-expanded',open);menuBtn.setAttribute('aria-label',open?'Close menu':'Open menu')}
if(menuBtn){menuBtn.addEventListener('click',()=>setMenu(!document.body.classList.contains('menu-open')));
  $$('a',mnav).forEach(a=>a.addEventListener('click',()=>setMenu(false)));
  matchMedia('(min-width:1181px)').addEventListener('change',e=>{if(e.matches)setMenu(false)});}

/* ---------- desktop dropdowns ---------- */
function closeDD(){$$('.top nav .dd.open').forEach(x=>{x.classList.remove('open');$('button',x).setAttribute('aria-expanded','false')})}
$$('.top nav .dd').forEach(dd=>{const b=$('button',dd);b.addEventListener('click',e=>{e.stopPropagation();const o=!dd.classList.contains('open');closeDD();dd.classList.toggle('open',o);b.setAttribute('aria-expanded',o)})});
document.addEventListener('click',closeDD);

/* ---------- ecosystem rotator (home) ---------- */
(function(){
  const list=$('.rows');if(!list)return;
  const rows=$$('.row'),imgs=$$('.frame img'),num=$('#tagnum'),txt=$('#tagtxt');let i=0,timer=null;
  function show(n){i=n;rows.forEach((r,k)=>{r.classList.toggle('on',k===n);if(k===n){const b=$('.bar',r);b.style.animation='none';b.offsetWidth;b.style.animation=''}});imgs.forEach((m,k)=>m.classList.toggle('on',k===n));num.textContent='0'+(n+1);txt.textContent=$('.rt',rows[n]).textContent}
  function start(){if(reduce)return;stop();timer=setInterval(()=>show((i+1)%rows.length),5000)}
  function stop(){clearInterval(timer)}
  rows.forEach((r,k)=>['mouseenter','click','focus'].forEach(ev=>r.addEventListener(ev,()=>{list.classList.add('paused');stop();show(k)})));
  list.addEventListener('mouseleave',()=>{list.classList.remove('paused');start()});
  if(reduce)list.classList.add('paused');
  new IntersectionObserver(es=>es.forEach(e=>e.isIntersecting?start():stop()),{threshold:.3}).observe(list);
})();

/* ---------- filter chips (spaces, members, news) ---------- */
$$('[data-filter-group]').forEach(group=>{
  const target=$(group.dataset.filterGroup),items=$$('[data-cat]',target),countEl=$('[data-filter-count]',group.parentNode);
  function apply(k){let n=0;items.forEach(it=>{const show=k==='all'||it.dataset.cat.split(' ').includes(k);it.hidden=!show;if(show)n++});if(countEl)countEl.textContent=n+(n===1?' space':' spaces')}
  $$('button',group).forEach(b=>b.addEventListener('click',()=>{$$('button',group).forEach(x=>{x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b)});apply(b.dataset.f)}));
  apply('all');
});

/* ---------- search ---------- */
const SEARCH=window.CADA_SEARCH||[];
const so=$('#search');
function openSearch(){if(!so)return;so.hidden=false;document.body.classList.add('search-open');setTimeout(()=>$('input',so).focus(),30);renderSearch('')}
function closeSearch(){if(!so)return;so.hidden=true;document.body.classList.remove('search-open')}
function renderSearch(q){
  const out=$('#search-results');q=q.trim().toLowerCase();
  const hits=q?SEARCH.filter(s=>(s.t+' '+s.d+' '+(s.k||'')).toLowerCase().includes(q)):SEARCH.filter(s=>s.top);
  out.innerHTML=hits.length?hits.slice(0,8).map(s=>`<a href="${s.u}"><b>${s.t}</b><span>${s.d}</span></a>`).join(''):`<p class="none">No results for “${q.replace(/[<>&"]/g,'')}”. Try “space”, “hangar” or “incentives”.</p>`;
}
$$('[data-open-search]').forEach(b=>b.addEventListener('click',openSearch));
if(so){$('input',so).addEventListener('input',e=>renderSearch(e.target.value));$$('[data-close-search]',so).forEach(b=>b.addEventListener('click',closeSearch))}

/* ---------- enquiry drawer + forms ---------- */
const drawer=$('#drawer');
let lastFocus=null;
function openDrawer(opts={}){
  if(!drawer)return;lastFocus=document.activeElement;
  const f=$('form',drawer);
  f._shownAt=Date.now();
  if(opts.type)setType(f,opts.type);
  const chip=$('.space-chip',drawer);
  if(opts.space){chip.hidden=false;$('span',chip).textContent=opts.space;f.elements.space.value=opts.space}
  drawer.hidden=false;requestAnimationFrame(()=>drawer.classList.add('open'));document.body.classList.add('drawer-open');
  setTimeout(()=>{const first=f.querySelector('input:not([type=hidden])');first&&first.focus()},250);
}
function closeDrawer(){if(!drawer)return;drawer.classList.remove('open');document.body.classList.remove('drawer-open');setTimeout(()=>{drawer.hidden=true},300);lastFocus&&lastFocus.focus&&lastFocus.focus()}
$$('[data-enquire]').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();openDrawer({type:b.dataset.type,space:b.dataset.space})}));
if(drawer){$$('[data-close-drawer]',drawer).forEach(b=>b.addEventListener('click',closeDrawer));
  $('.space-chip button',drawer).addEventListener('click',()=>{const c=$('.space-chip',drawer);c.hidden=true;$('form',drawer).elements.space.value=''});
  drawer.addEventListener('keydown',e=>{if(e.key!=='Tab')return;const f=$$('a,button,input,select,textarea',drawer).filter(x=>!x.disabled&&x.offsetParent!==null);if(!f.length)return;const a=f[0],z=f[f.length-1];if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}});}
document.addEventListener('keydown',e=>{if(e.key!=='Escape')return;closeDD();setMenu&&menuBtn&&setMenu(false);closeSearch();if(drawer&&!drawer.hidden)closeDrawer()});

const TYPES={invest:'Investment / leasing',alliance:'Alliance / partnership',general:'General enquiry'};
function setType(f,t){if(!TYPES[t])return;f.elements.type.value=t;$$('.etype button',f).forEach(b=>{const on=b.dataset.t===t;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)});$$('[data-for]',f).forEach(el=>el.hidden=!el.dataset.for.split(' ').includes(t))}
const PHONE={'+91':/^[6-9]\d{9}$/,'+971':/^5\d{8}$/,'+65':/^[89]\d{7}$/,'+44':/^7\d{9}$/,'+1':/^\d{10}$/,'+968':/^[79]\d{7}$/};
const RULES={
  first:v=>v.trim()?'':'Enter your first name.',
  last:v=>v.trim()?'':'Enter your last name.',
  email:v=>/^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(v.trim())?'':'Enter a valid email address, like name@company.com.',
  mobile:(v,f)=>{const d=v.replace(/[\s-]/g,'');if(!d)return 'Enter a mobile number.';const re=PHONE[f.elements.cc.value];return re&&!re.test(d)?'Enter a valid mobile number for the selected country.':''},
  company:v=>v.trim()?'':'Enter your organisation’s name.',
  consent:(v,f)=>f.elements.consent.checked?'':'Please agree so we can contact you about this enquiry.',
  human:(v,f)=>f.elements.human&&f.elements.human.checked?'':'Please confirm you are a human so we can accept your enquiry.'
};
function fieldErr(f,name,msg){
  const el=f.elements[name];if(!el)return;const wrap=el.closest('.fld');const box=wrap&&$('.err',wrap);
  el.setAttribute('aria-invalid',!!msg);if(box){box.textContent=msg;box.hidden=!msg}
  if(wrap)wrap.classList.toggle('bad',!!msg);
}
function validate(f,name){const v=f.elements[name].value||'';const m=RULES[name](v,f);fieldErr(f,name,m);return m}
function initForm(f){
  f._shownAt=Date.now();
  setType(f,f.elements.type.value||'invest');
  $$('.etype button',f).forEach(b=>b.addEventListener('click',()=>setType(f,b.dataset.t)));
  Object.keys(RULES).forEach(n=>{const el=f.elements[n];if(!el)return;
    el.addEventListener('blur',()=>{if(el.value||el.type==='checkbox')validate(f,n)});
    el.addEventListener('input',()=>{if(el.getAttribute('aria-invalid')==='true')validate(f,n)});
    el.addEventListener('change',()=>{if(el.type==='checkbox'||el.getAttribute('aria-invalid')==='true')validate(f,n)})});
  f.elements.cc.addEventListener('change',()=>{if(f.elements.mobile.value)validate(f,'mobile')});
  const msg=f.elements.message,cnt=$('.count',f);if(msg&&cnt)msg.addEventListener('input',()=>cnt.textContent=msg.value.length+' / 1000');
  // restore draft
  const draftKey='cada_draft_'+(f.id||'form');const draft=store.get(draftKey,null);
  const note=$('.draft-note',f);
  if(draft){Object.entries(draft.v||{}).forEach(([k,v])=>{const el=f.elements[k];if(!el||k==='space'||el.type==='file')return;if(el.type==='checkbox')el.checked=!!v;else el.value=v});if(draft.v&&draft.v.type)setType(f,draft.v.type);if(note){note.hidden=false;note.querySelector('span').textContent='Draft restored from '+new Date(draft.at).toLocaleString('en-IN',{dateStyle:'medium',timeStyle:'short'})+'.'}}
  const saveBtn=$('[data-save-draft]',f);
  if(saveBtn)saveBtn.addEventListener('click',()=>{const v={};$$('input,select,textarea',f).forEach(el=>{if(!el.name||el.type==='file'||el.type==='hidden'&&el.name!=='type')return;v[el.name]=el.type==='checkbox'?el.checked:el.value});store.set(draftKey,{at:Date.now(),v});if(note){note.hidden=false;note.querySelector('span').textContent='Draft saved on this device. You can close this and continue later.'}});
  // ---- attachment ----
  const fin=f.elements.file, drop=$('.drop',f), chip=$('.file-chip',f), ferr=$('#'+(f.id||'form')+'-file-e',f);
  const OKX=/\.(pdf|docx?|pptx?|xlsx?|png|jpe?g)$/i, MAX=10*1024*1024;
  function human(b){return b<1048576?(b/1024).toFixed(0)+' KB':(b/1048576).toFixed(1)+' MB'}
  function setFileErr(m){if(ferr){ferr.textContent=m;ferr.hidden=!m}}
  function showFile(file){
    if(!OKX.test(file.name)){setFileErr('That file type is not accepted. Use PDF, Word, PowerPoint, Excel or an image.');fin.value='';return}
    if(file.size>MAX){setFileErr('That file is larger than 10 MB. Please attach a smaller file.');fin.value='';return}
    setFileErr('');f._file={name:file.name,size:human(file.size)};
    if(chip){$('.fc-n',chip).textContent=file.name;$('.fc-s',chip).textContent=human(file.size);chip.hidden=false}
    if(drop)drop.hidden=true;
  }
  function clearFile(){f._file=null;if(fin)fin.value='';if(chip)chip.hidden=true;if(drop)drop.hidden=false;setFileErr('')}
  if(fin){
    fin.addEventListener('change',()=>{if(fin.files&&fin.files[0])showFile(fin.files[0])});
    const cx=$('.fc-x',chip);if(cx)cx.addEventListener('click',clearFile);
    if(drop){['dragenter','dragover'].forEach(ev=>drop.addEventListener(ev,e=>{e.preventDefault();drop.classList.add('over')}));
      ['dragleave','drop'].forEach(ev=>drop.addEventListener(ev,e=>{e.preventDefault();drop.classList.remove('over')}));
      drop.addEventListener('drop',e=>{const dt=e.dataTransfer;if(dt&&dt.files&&dt.files[0]){try{fin.files=dt.files}catch(_){}showFile(dt.files[0])}});}
  }
  f.addEventListener('submit',e=>{
    e.preventDefault();
    /* Bot gate (no backend): honeypot + time-trap + human checkbox. Enquiries POST to a Google Apps Script that logs them to the CADA Enquiries sheet; swap in Cloudflare Turnstile/reCAPTCHA when a backend verifies tokens. */
    const hp=f.elements.company_website;
    if(hp&&hp.value.trim())return; // honeypot filled => bot; reject silently, no store, no success
    if(f._shownAt&&Date.now()-f._shownAt<2500){const s0=$('.err-sum',f);if(s0){s0.hidden=false;$('h3',s0).textContent='Please take a couple of seconds and try again';$('ul',s0).innerHTML='<li>For security we block instant submissions. Wait a moment, then send.</li>';s0.scrollIntoView({behavior:reduce?'auto':'smooth',block:'nearest'});s0.focus();}return;}
    const errs=Object.keys(RULES).filter(n=>f.elements[n]).map(n=>[n,validate(f,n)]).filter(x=>x[1]);
    const sum=$('.err-sum',f);
    if(errs.length){sum.hidden=false;$('h3',sum).textContent=errs.length===1?'There is 1 error in your submission':'There are '+errs.length+' errors in your submission';
      $('ul',sum).innerHTML=errs.map(([n,m])=>`<li><a href="#" data-goto="${n}">${m}</a></li>`).join('');
      $$('[data-goto]',sum).forEach(a=>a.addEventListener('click',ev=>{ev.preventDefault();f.elements[a.dataset.goto].focus()}));
      sum.scrollIntoView({behavior:reduce?'auto':'smooth',block:'nearest'});sum.focus();return}
    sum.hidden=true;
    const now=new Date(),list=store.get('cada_enquiries',[]);
    const ymd=now.toISOString().slice(2,10).replace(/-/g,'');
    const seq=String((list.filter(x=>x.ref.includes(ymd)).length+1)).padStart(4,'0');
    const ref=`CADA-${ymd}-${seq}`;
    const rec={ref,at:now.getTime(),type:f.elements.type.value,typeLabel:TYPES[f.elements.type.value],first:f.elements.first.value.trim(),last:f.elements.last.value.trim(),email:f.elements.email.value.trim(),mobile:f.elements.cc.value+' '+f.elements.mobile.value.trim(),company:f.elements.company.value.trim(),sector:f.elements.sector?f.elements.sector.value:'',facility:f.elements.facility?f.elements.facility.value:'',size:f.elements.size?f.elements.size.value:'',timeline:f.elements.timeline?f.elements.timeline.value:'',space:f.elements.space.value,message:f.elements.message.value.trim(),orgtype:f.elements.orgtype?f.elements.orgtype.value:'',file:(f._file&&f._file.name)||'',fileSize:(f._file&&f._file.size)||''};
    list.unshift(rec);store.set('cada_enquiries',list);store.del(draftKey);try{if(FORM_ENDPOINT)fetch(FORM_ENDPOINT,{method:'POST',mode:'no-cors',body:new URLSearchParams({ref:rec.ref,type:rec.type,typeLabel:rec.typeLabel||'',firstName:rec.first,lastName:rec.last,email:rec.email,countryCode:f.elements.cc.value,mobile:f.elements.mobile.value.trim(),organisation:rec.company,orgtype:rec.orgtype||'',role:(f.elements.role?f.elements.role.value:''),sector:rec.sector||'',facility:rec.facility||'',size:rec.size||'',timeline:rec.timeline||'',ptype:(f.elements.ptype?f.elements.ptype.value:''),space:rec.space||'',message:rec.message,fileName:rec.file||''})});}catch(err){}
    try{sessionStorage.setItem('cada_last',ref)}catch(e){}
    const btn=$('button[type=submit]',f);btn.disabled=true;btn.classList.add('busy');$('span',btn).textContent='Sending…';
    setTimeout(()=>{location.href=wpu('thanks','ref='+encodeURIComponent(ref))},reduce?0:900);
  });
}
$$('form.enq').forEach(initForm);

/* home routes open the drawer with a type */
$$('.route[data-type]').forEach(b=>b.addEventListener('click',()=>openDrawer({type:b.dataset.type})));

/* ---------- enquiry status (thank-you + track) ---------- */
const STEPS=[['Received','Logged in CADA’s enquiry register.'],['Under review','Checked by the facilitation desk.'],['Response sent','A desk officer replies by email or phone.'],['Site visit','Optional visit to the hub.']];
function stage(rec){const mins=(Date.now()-rec.at)/60000;return mins<2?0:mins<60*24*2?1:2}
function fmtDate(t){return new Date(t).toLocaleString('en-IN',{dateStyle:'medium',timeStyle:'short'})}
function due(t){const d=new Date(t);let n=0;while(n<2){d.setDate(d.getDate()+1);if(d.getDay()%6)n++}return d.toLocaleDateString('en-IN',{weekday:'long',day:'numeric',month:'long'})}
function esc(s){return String(s||'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
function timeline(rec){const s=stage(rec);return `<ol class="status">${STEPS.map((x,i)=>`<li class="${i<s?'done':i===s?'now':''}"><b>${x[0]}</b><span>${i===0?fmtDate(rec.at):x[1]}</span></li>`).join('')}</ol>`}
(function thanks(){
  const box=$('#thanks');if(!box)return;
  const ref=new URLSearchParams(location.search).get('ref')||(()=>{try{return sessionStorage.getItem('cada_last')}catch(e){return null}})();
  const rec=store.get('cada_enquiries',[]).find(x=>x.ref===ref);
  if(!rec){box.innerHTML=`<div class="wrap narrow"><h1>We couldn’t find that enquiry.</h1><p class="lead">It may have been sent from another browser or device. You can <a href="${wpu('track')}">look it up</a> or <a href="${wpu('contact')}">send a new one</a>.</p></div>`;box.hidden=false;return}
  $$('[data-fill]',box).forEach(el=>{const k=el.dataset.fill;el.textContent=k==='at'?fmtDate(rec.at):k==='due'?due(rec.at):(rec[k]||'—')});
  $('#thanks-status').innerHTML=timeline(rec);
  $$('[data-if]',box).forEach(el=>{if(!rec[el.dataset.if])el.remove()});
  box.hidden=false;
})();
(function track(){
  const root=$('#track');if(!root)return;
  const listEl=$('#track-list'),form=$('#track-form'),out=$('#track-result');
  function card(r){return `<article class="trk"><div class="th"><div><small>${esc(r.typeLabel)}</small><h3>${esc(r.ref)}</h3></div><span class="pill p${stage(r)}">${STEPS[stage(r)][0]}</span></div><dl><div><dt>Submitted</dt><dd>${fmtDate(r.at)}</dd></div><div><dt>Organisation</dt><dd>${esc(r.company)}</dd></div>${r.space?`<div><dt>Space</dt><dd>${esc(r.space)}</dd></div>`:''}${r.file?`<div><dt>Attached</dt><dd>${esc(r.file)}</dd></div>`:''}<div><dt>Contact</dt><dd>${esc(r.first)} ${esc(r.last)}</dd></div></dl>${timeline(r)}<div class="tf"><a href="${wpu('thanks','ref='+encodeURIComponent(r.ref))}">View confirmation</a><button type="button" data-del="${esc(r.ref)}">Remove from this device</button></div></article>`}
  function render(){const list=store.get('cada_enquiries',[]);listEl.innerHTML=list.length?list.map(card).join(''):'<p class="empty">No enquiries saved on this device yet. <a href="#" data-enquire-js>Send one</a> and it will appear here.</p>';
    $$('[data-del]',listEl).forEach(b=>b.addEventListener('click',()=>{store.set('cada_enquiries',store.get('cada_enquiries',[]).filter(x=>x.ref!==b.dataset.del));render()}));
    const ej=$('[data-enquire-js]',listEl);ej&&ej.addEventListener('click',e=>{e.preventDefault();openDrawer({})})}
  form.addEventListener('submit',e=>{e.preventDefault();const q=form.elements.ref.value.trim().toUpperCase();const r=store.get('cada_enquiries',[]).find(x=>x.ref===q);out.innerHTML=r?card(r):`<p class="empty">No enquiry with reference <b>${esc(q)}</b> on this device. Enquiries made on another device won’t show here.</p>`;$$('[data-del]',out).forEach(b=>b.addEventListener('click',()=>{store.set('cada_enquiries',store.get('cada_enquiries',[]).filter(x=>x.ref!==b.dataset.del));out.innerHTML='';render()}))});
  render();
})();
/* master plan: zone highlight */
(function(){const map=$('#planmap');if(!map)return;const lis=$$('.zones li');
  function hl(z){map.classList.toggle('dim',!!z);$$('g.z',map).forEach(g=>g.classList.toggle('hl',g.dataset.z===z));lis.forEach(l=>l.classList.toggle('hl',l.dataset.z===z))}
  lis.forEach(l=>{['mouseenter','focus'].forEach(ev=>l.addEventListener(ev,()=>hl(l.dataset.z)));['mouseleave','blur'].forEach(ev=>l.addEventListener(ev,()=>hl(null)))});
  $$('g.z',map).forEach(g=>{g.addEventListener('mouseenter',()=>hl(g.dataset.z));g.addEventListener('mouseleave',()=>hl(null))});
})();
/* header badge: number of saved enquiries */
(function(){const n=store.get('cada_enquiries',[]).length;$$('.trk-count').forEach(el=>{el.textContent=n;el.hidden=!n})})();
})();
