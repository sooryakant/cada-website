"""Build the multi-page CADA site from the single-page source plus new page content.
Source of the original sections: /home/claude/pdfwork/index.single.html
Output: /home/claude/cada-website/{*.html, css/site.css, js/site.js}"""
import re, os
R='/home/claude/cada-website'
src=open('/home/claude/pdfwork/index.single.html').read()

def between(a,b,inclusive=True):
    i=src.index(a); j=src.index(b,i)+len(b)
    return src[i:j] if inclusive else src[i+len(a):j-len(b)]
def section(id_):
    return re.search(r'<section[^>]*id="%s"[^>]*>.*?</section>'%re.escape(id_),src,re.S).group(0)

# =============================== CSS ===============================
css=between('<style>','</style>',inclusive=False)
css+='''
/* ---------- sub-pages ---------- */
.hero.page{min-height:58vh}
.hero.page .wrap{padding-bottom:80px}
.crumbs{font:500 14px "IBM Plex Sans",sans-serif;color:rgba(255,255,255,.75);margin-bottom:22px}
.crumbs a{color:#fff;text-decoration:underline;text-underline-offset:4px}
.crumbs span{margin:0 8px;opacity:.6}
.hero.page h1{font-size:clamp(38px,5vw,72px)}
.cta{background:var(--sand);padding:80px 0}
.cta .wrap{display:flex;justify-content:space-between;align-items:center;gap:30px;flex-wrap:wrap}
.cta h2{font-size:clamp(26px,2.8vw,38px)}
.cta p{color:var(--grey);margin-top:8px}
.topics.solo{grid-template-columns:repeat(3,1fr);gap:22px}
.topics.solo .topic{grid-template-columns:1fr;align-items:start;padding:34px 30px;min-height:220px;align-content:start}
.topics.solo .topic i{order:-1;margin-bottom:40px}
.alt{background:var(--ivory)}
.sec-head{display:flex;justify-content:space-between;align-items:end;gap:30px;flex-wrap:wrap;margin-bottom:44px}
.sec-head h2{margin-bottom:10px}
.tiles.four{grid-template-columns:repeat(4,1fr)}
.tiles.two{grid-template-columns:repeat(2,1fr)}
@media (max-width:900px){.topics.solo,.tiles.four,.tiles.two{grid-template-columns:1fr}.topics.solo .topic{min-height:0}}

/* ---------- desktop dropdowns ---------- */
.top nav .dd{position:relative;display:flex;align-items:center}
.top nav .dd>button{all:unset;cursor:pointer;display:flex;align-items:center;gap:7px;padding:30px 0 28px;border-bottom:2px solid transparent;font:inherit;color:inherit}
.top nav .dd>button::after{content:"";width:6px;height:6px;border-right:1.6px solid currentColor;border-bottom:1.6px solid currentColor;transform:rotate(45deg) translateY(-2px);transition:transform .2s}
.top nav .dd>button:focus-visible{outline:2px solid var(--blue);outline-offset:4px}
.top nav .dd.cur>button,.top nav .dd:hover>button,.top nav .dd.open>button{color:var(--blue);border-color:var(--blue)}
.top nav .dd.open>button::after{transform:rotate(225deg) translateY(-1px)}
.top nav .panel{position:absolute;top:100%;left:-24px;min-width:280px;background:#fff;border:1px solid var(--line);border-top:2px solid var(--blue);box-shadow:0 18px 40px rgba(14,31,51,.12);padding:10px 0;opacity:0;transform:translateY(6px);pointer-events:none;transition:opacity .2s,transform .2s}
.top nav .dd:hover .panel,.top nav .dd.open .panel,.top nav .dd:focus-within .panel{opacity:1;transform:none;pointer-events:auto}
.top nav .panel a{display:block;padding:11px 24px;border:0;font:500 15px "IBM Plex Sans",sans-serif;color:var(--ink)}
.top nav .panel a small{display:block;font-size:13px;color:var(--grey);margin-top:2px}
.top nav .panel a:hover,.top nav .panel a.cur{background:var(--ivory);color:var(--blue)}

/* ---------- mobile menu groups ---------- */
.mnav details{border-left:4px solid transparent}
.mnav details.cur{border-left-color:var(--blue)}
.mnav summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;padding:18px 24px;font:600 20px Archivo,sans-serif;color:var(--ink)}
.mnav summary::-webkit-details-marker{display:none}
.mnav summary::after{content:"";width:9px;height:9px;border-right:2px solid var(--ink);border-bottom:2px solid var(--ink);transform:rotate(45deg);transition:transform .2s}
.mnav details[open] summary::after{transform:rotate(225deg)}
.mnav details a{display:block;padding:12px 24px 12px 44px;font:500 17px "IBM Plex Sans",sans-serif;color:var(--ink)}
.mnav details a.cur{color:var(--blue)}

/* ---------- home quick tiles ---------- */
.quick{position:relative;z-index:2;margin-top:-64px}
.quick .grid{display:grid;grid-template-columns:repeat(4,1fr);background:#fff;border-radius:4px;box-shadow:0 20px 50px rgba(14,31,51,.14);overflow:hidden}
.quick a{display:flex;gap:16px;align-items:center;padding:28px 26px;border-right:1px solid var(--line);transition:background .25s}
.quick a:last-child{border-right:0}
.quick a:hover{background:var(--ivory)}
.quick svg{width:34px;height:34px;flex:none;stroke:var(--blue);fill:none;stroke-width:1.5;stroke-linejoin:round}
.quick b{display:block;font:600 17px Archivo,sans-serif;color:var(--navy)}
.quick span{display:block;font-size:13.5px;color:var(--grey)}
@media (max-width:900px){.quick{margin-top:-40px}.quick .grid{grid-template-columns:1fr 1fr}.quick a{border-bottom:1px solid var(--line)}.quick a:nth-child(2n){border-right:0}}
@media (max-width:520px){.quick .grid{grid-template-columns:1fr}.quick a{border-right:0}}

/* ---------- about page ---------- */
.vm{display:grid;grid-template-columns:1fr 1fr;gap:22px}
.vm>div{padding:40px 36px;border-radius:4px;min-height:240px}
.vm>div:first-child{background:var(--blue);color:#fff}
.vm>div:last-child{background:#fff;border:1px solid var(--line)}
.vm h3{font-size:15px;font-family:"IBM Plex Sans",sans-serif;font-weight:600;letter-spacing:.1em;text-transform:uppercase;margin-bottom:20px;color:inherit;opacity:.8}
.vm p{font:600 clamp(20px,2vw,27px)/1.35 Archivo,sans-serif}
.vm .soon{color:inherit}
.vm>div:first-child .soon{color:rgba(255,255,255,.75)}
.leaders{display:grid;grid-template-columns:repeat(3,1fr);gap:26px}
.leader .ph{aspect-ratio:4/5;border-radius:4px;background:linear-gradient(160deg,#e9e5dc,#d9d3c7);display:grid;place-items:center;overflow:hidden;position:relative}
.leader .ph svg{width:38%;opacity:.35}
.leader .ph::after{content:"Photo to come";position:absolute;bottom:14px;left:16px;font:600 11.5px "IBM Plex Sans",sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--grey)}
.leader h3{font-size:22px;margin-top:20px}
.leader p{color:var(--grey);font-size:15px;margin-top:4px}
.leader .role{font:600 13px "IBM Plex Sans",sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--blue);margin-top:18px;display:block}
.chips{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.chip{border:1px dashed #c9c2b4;border-radius:4px;padding:28px 24px;min-height:150px;display:flex;flex-direction:column;justify-content:space-between}
.chip h3{font-size:19px}
.chip p{font-size:14.5px;color:var(--grey)}
@media (max-width:900px){.vm,.leaders,.chips{grid-template-columns:1fr}}

/* ---------- placeholder map ---------- */
.mapph{position:relative;aspect-ratio:16/7;border-radius:4px;overflow:hidden;background:#0e1f33;display:grid;place-items:center;color:#fff}
.mapph svg{position:absolute;inset:0;width:100%;height:100%}
.mapph div{position:relative;text-align:center}
.mapph h3{color:#fff;font-size:26px}
.mapph .soon{color:rgba(255,255,255,.7)}
@media (max-width:900px){.mapph{aspect-ratio:4/3}}

/* ---------- news page ---------- */
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:34px}
.tabs button{all:unset;cursor:pointer;padding:10px 18px;border:1px solid var(--line);border-radius:999px;font:600 14.5px Archivo,sans-serif;color:var(--ink)}
.tabs button.on{background:var(--blue);border-color:var(--blue);color:#fff}
.tabs button:focus-visible{outline:2px solid var(--blue);outline-offset:2px}
.ngrid .n.ph{border-style:dashed;background:transparent}
.ngrid [hidden]{display:none!important}
'''

# =============================== JS ===============================
js=between('<script>','</script>',inclusive=False)
js=js.replace("""const links=[...document.querySelectorAll('#mainnav a')];
const spy=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)links.forEach(a=>a.classList.toggle('on',a.getAttribute('href')==='#'+e.target.id))}),{rootMargin:'-40% 0px -55% 0px'});
document.querySelectorAll('section[id]').forEach(s=>s.id!=='top'&&spy.observe(s));""","")
js=js.replace("""(function(){
 const rows=[...document.querySelectorAll('.row')]""","""document.querySelector('.rows')&&(function(){
 const rows=[...document.querySelectorAll('.row')]""")
js=js.replace("document.querySelectorAll('.route')","document.querySelectorAll('.route')")
js=js.replace("document.getElementById('f').addEventListener","const form=document.getElementById('f');form&&form.addEventListener")
js=js.replace("matchMedia('(min-width:901px)')","matchMedia('(min-width:1181px)')")
js+='''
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
'''
for needle in [".rows')&&",'form&&form','.top nav .dd']: assert needle in js, needle
os.makedirs(f'{R}/css',exist_ok=True); os.makedirs(f'{R}/js',exist_ok=True)
open(f'{R}/css/site.css','w').write(css.strip()+'\n')
open(f'{R}/js/site.js','w').write(js.strip()+'\n')

# =============================== chrome ===============================
def head(title,desc):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css">
</head>'''

ABOUT=[('about.html','About CADA','Who we are and what we do'),('about.html#vision','Vision and mission',''),('about.html#leadership','Leadership',''),('about.html#partners','Partners','')]
DISTRICT=[('business.html','Business','Why build in the district'),('connectivity.html','Connectivity','Road, rail, air and digital links'),('sustainability.html','Sustainability','A greener district'),('talent.html','Talent and community','Skills, careers and people')]
SINGLE=[('find-space.html','Find space'),('test-certify.html','Test &amp; certify'),('invest.html','Invest'),('news.html','News')]

def header(page):
    home=page=='index.html'
    h=lambda anchor: ('#' if home else 'index.html#')+anchor
    def panel(items):
        return '\n'.join(f'     <a href="{u}"{" class=\"cur\"" if u==page else ""}>{t}{f"<small>{s}</small>" if s else ""}</a>' for u,t,s in items)
    about_cur=' cur' if page=='about.html' else ''
    dist_cur=' cur' if page in [u for u,_,_ in DISTRICT] else ''
    singles='\n'.join(f'   <a href="{u}"{" class=\"cur\"" if u==page else ""}>{t}</a>' for u,t in SINGLE)
    m_about='\n'.join(f'  <a href="{u}"{" class=\"cur\"" if u==page else ""}>{t}</a>' for u,t,_ in ABOUT)
    m_dist='\n'.join(f'  <a href="{u}"{" class=\"cur\"" if u==page else ""}>{t}</a>' for u,t,_ in DISTRICT)
    m_singles='\n'.join(f' <a class="item{" on" if u==page else ""}" href="{u}">{t}</a>' for u,t in SINGLE)
    return f'''<header class="top">
 <div class="wrap">
  <a class="brand" href="{'#top' if home else 'index.html'}">
   <img src="assets/cada-logo.svg" alt="CADA home">
  </a>
  <nav id="mainnav" aria-label="Main">
   <div class="dd{about_cur}"><button type="button" aria-expanded="false" aria-haspopup="true">About</button>
    <div class="panel">
{panel(ABOUT)}
    </div>
   </div>
   <div class="dd{dist_cur}"><button type="button" aria-expanded="false" aria-haspopup="true">The district</button>
    <div class="panel">
{panel(DISTRICT)}
    </div>
   </div>
{singles}
   <a href="{h('help')}">Get help</a>
  </nav>
  <a class="btn" href="{h('help')}">Enquire</a>
  <button class="menu-btn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span></button>
 </div>
</header>
<nav class="mnav" id="mnav" aria-label="Menu">
 <a class="item{' on' if home else ''}" href="{'#top' if home else 'index.html'}">Home</a>
 <details class="{about_cur.strip()}"{' open' if about_cur else ''}><summary>About</summary>
{m_about}
 </details>
 <details class="{dist_cur.strip()}"{' open' if dist_cur else ''}><summary>The district</summary>
{m_dist}
 </details>
{m_singles}
 <a class="item" href="{h('help')}">Get help</a>
 <a class="btn" href="{h('help')}">Enquire</a>
</nav>'''

def footer(home):
    h=lambda a: ('#' if home else 'index.html#')+a
    return f'''<footer>
 <div class="wrap">
  <div class="fgrid">
   <div>
    <img src="assets/cada-logo.svg" alt="CADA logo">
    <p style="font:600 19px/1.3 Archivo,sans-serif">Crafted in Chettinad.<br>Engineered for the future.</p>
   </div>
   <div>
    <h4>About</h4>
    <a href="about.html">About CADA</a><a href="about.html#leadership">Leadership</a><a href="about.html#partners">Partners</a><a href="news.html">News and stories</a>
   </div>
   <div>
    <h4>Work with us</h4>
    <a href="business.html">Business</a><a href="find-space.html">Find space</a><a href="test-certify.html">Test &amp; certify</a><a href="invest.html">Invest</a><a href="{h('help')}">Get help</a>
   </div>
  </div>
  <div class="fine">
   <span>© 2026 Chettinad Aerospace Development Alliance. Demo site, draft for review.</span>
   <span>Descriptions of future activity are ambitions, not statements of certified or operational capability.</span>
  </div>
 </div>
</footer>
<script src="js/site.js"></script>
</body>
</html>
'''

def page_hero(title,lead,img,alt,crumb=None):
    return f'''<section class="hero page" id="top">
 <img class="bg" src="assets/{img}" alt="{alt}">
 <div class="wrap">
  <div class="crumbs"><a href="index.html">Home</a><span>/</span>{crumb or title}</div>
  <h1>{title}</h1>
  <p>{lead}</p>
 </div>
</section>'''

def cta(q):
    return f'''<section class="cta">
 <div class="wrap">
  <div><h2>{q}</h2><p>Tell us what you need and we'll point you to the right person.</p></div>
  <a class="btn" href="index.html#help">Get help</a>
 </div>
</section>'''

SOON='<div class="soon">Details coming soon</div>'
def tiles(items,cls='tiles',soon=SOON):
    out=[]
    for icon,t,d in items:
        out.append(f'''   <div class="tile reveal">
    <svg viewBox="0 0 52 52" aria-hidden="true">{icon}</svg>
    <h3>{t}</h3><p>{d}</p>{soon}
   </div>''')
    return f'  <div class="{cls}">\n'+'\n'.join(out)+'\n  </div>'

def sec(id_,title,lead,body,alt=False,link=None):
    head_=f'<div class="sec-head"><div><h2 class="reveal">{title}</h2><p class="lead reveal">{lead}</p></div>{link or ""}</div>' if title else ''
    return f'''<section class="sec{' alt' if alt else ''}"{f' id="{id_}"' if id_ else ''}>
 <div class="wrap">
  {head_}
{body}
 </div>
</section>'''

def write(name,html): open(f'{R}/{name}','w').write(html)

# icons (thin line)
I={
 'design':'<path d="M8 44 30 22l6 6L14 50H8z" transform="translate(0 -4)"/><path d="M34 14l6 6M30 18l6 6"/><path d="M6 8h22M6 14h14"/>',
 'build':'<path d="M5 46V24l12 7v-7l12 7v-7l12 7V10h6v36Z"/><path d="M5 46h42"/>',
 'test':'<path d="M4 34h44M10 34l6-10h20l6 10"/><circle cx="26" cy="16" r="5"/><path d="M26 21v3"/>',
 'research':'<path d="M20 6h12M23 6v14L10 42a3 3 0 0 0 3 4h26a3 3 0 0 0 3-4L29 20V6"/><path d="M15 34h22"/>',
 'infra':'<rect x="6" y="10" width="40" height="30" rx="2"/><path d="M6 18h40M14 26h8M14 32h14"/>',
 'people':'<circle cx="18" cy="16" r="6"/><circle cx="36" cy="18" r="5"/><path d="M6 44c0-8 5-13 12-13s12 5 12 13M30 44c0-6 3-10 7-10s9 4 9 10"/>',
 'support':'<path d="M26 46s-16-9-16-22a9 9 0 0 1 16-5 9 9 0 0 1 16 5c0 13-16 22-16 22z"/>',
 'road':'<path d="M16 46 22 6M36 46 30 6"/><path d="M26 10v6M26 22v6M26 34v6"/>',
 'rail':'<rect x="12" y="6" width="28" height="30" rx="6"/><path d="M12 24h28M18 30h2M32 30h2M16 46l6-10M36 46l-6-10"/>',
 'air':'<path d="M4 30l44-14-10 14 10 14z" transform="translate(0 -4)"/><path d="M14 26h20"/>',
 'port':'<path d="M6 34h40l-6 10H12z"/><path d="M14 34V22h14v12M28 26h10v8M20 22V14"/>',
 'digital':'<path d="M8 22a26 26 0 0 1 36 0M14 28a17 17 0 0 1 24 0M20 34a8 8 0 0 1 12 0"/><circle cx="26" cy="40" r="2"/>',
 'leaf':'<path d="M10 42C10 20 24 8 44 8c0 22-12 34-30 34"/><path d="M10 42 30 22"/>',
 'sun':'<circle cx="26" cy="26" r="9"/><path d="M26 4v6M26 42v6M4 26h6M42 26h6M10 10l4 4M38 38l4 4M10 42l4-4M38 14l4-4"/>',
 'water':'<path d="M26 6s14 16 14 26a14 14 0 0 1-28 0C12 22 26 6 26 6z"/>',
 'tree':'<path d="M26 46V30M26 30l-8-6M26 34l8-6"/><circle cx="26" cy="18" r="12"/>',
 'cap':'<path d="M4 20 26 10l22 10-22 10z"/><path d="M14 25v10c6 5 18 5 24 0V25M44 21v12"/>',
 'tools':'<path d="M30 8a9 9 0 0 0-10 12L8 32l6 6 12-12a9 9 0 0 0 12-10l-6 6-6-6z"/>',
 'case':'<rect x="6" y="16" width="40" height="28" rx="2"/><path d="M18 16v-6h16v6M6 28h40"/>',
 'calendar':'<rect x="6" y="10" width="40" height="34" rx="2"/><path d="M6 20h40M16 6v8M36 6v8"/>',
 'square':'<rect x="8" y="8" width="36" height="36"/><circle cx="26" cy="26" r="6"/>',
}

# =============================== HOME ===============================
hero=section('top'); about=section('about'); domains=section('domains'); eco=section('ecosystem'); news=section('news'); help_=section('help')
domains=domains.replace('One alliance. Four domains of autonomy.','Four domains of autonomy.')
domains=domains.replace('src="assets/space.jpg" alt="Earth seen from space"','src="assets/space.jpg" alt="Space telescope in orbit above Earth" style="object-position:center 12%"')
assert 'Four domains of autonomy.' in domains and 'center 12%' in domains
about=about.replace('<div class="soon">Leadership and partners coming soon</div>','<a class="more" href="about.html">More about CADA</a>')
assert 'about.html' in about
news=news.replace('  </div>\n </div>\n</section>','  </div>\n  <a class="more" href="news.html">All news and stories</a>\n </div>\n</section>')
assert 'news.html' in news
quick='''<section class="quick" aria-label="Quick links">
 <div class="wrap">
  <div class="grid">
   <a href="find-space.html"><svg viewBox="0 0 52 52" aria-hidden="true">'''+I['build']+'''</svg><div><b>Find space</b><span>Land, factories and hangars</span></div></a>
   <a href="test-certify.html"><svg viewBox="0 0 52 52" aria-hidden="true">'''+I['test']+'''</svg><div><b>Test &amp; certify</b><span>From prototype to approval</span></div></a>
   <a href="invest.html"><svg viewBox="0 0 52 52" aria-hidden="true">'''+I['case']+'''</svg><div><b>Invest</b><span>Incentives and setting up</span></div></a>
   <a href="#help"><svg viewBox="0 0 52 52" aria-hidden="true">'''+I['support']+'''</svg><div><b>Get help</b><span>Talk to the right person</span></div></a>
  </div>
 </div>
</section>'''
home=head("CADA | Tamil Nadu's Advanced Manufacturing Ecosystem","CADA is building a district for drones and autonomous systems across air, land, sea and space, at the Chettinad airstrip in Tamil Nadu.")
home+='\n<body data-page="home">\n\n'+header('index.html')+'\n\n'+'\n\n'.join([hero,quick,about,domains,eco,news,help_])+'\n\n'+footer(True)
write('index.html',home)

# =============================== ABOUT ===============================
lead_ph='<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="22" r="12" fill="#8b857a"/><path d="M8 62c0-14 11-24 24-24s24 10 24 24" fill="#8b857a"/></svg>'
def leader(role):
    return f'''   <div class="leader reveal">
    <div class="ph">{lead_ph}</div>
    <span class="role">{role}</span>
    <h3>Name to be announced</h3>
    <p>Profile coming soon</p>
   </div>'''
about_body='\n\n'.join([
 sec('who','Who we are','',f'''  <div class="about-grid" style="display:grid;grid-template-columns:1.1fr 1fr;gap:80px;align-items:start">
   <p class="big reveal" style="font:600 clamp(22px,2.2vw,30px)/1.35 Archivo,sans-serif;color:var(--navy)">CADA brings companies, researchers and government together to build a district where drones and autonomous systems are designed, tested and made, around the Chettinad airstrip in Tamil Nadu.</p>
   <ol class="pillars reveal">
    <li><b>01</b><div><span>Plan the district</span><small>A master plan for land, facilities and shared services.</small></div></li>
    <li><b>02</b><div><span>Build shared infrastructure</span><small>Space to build, test and certify, in one place.</small></div></li>
    <li><b>03</b><div><span>Bring partners together</span><small>Industry, research and government, side by side.</small></div></li>
    <li><b>04</b><div><span>Support companies</span><small>From setting up to scaling production.</small></div></li>
   </ol>
  </div>'''.replace('<div class="sec-head"><div><h2 class="reveal">Who we are</h2><p class="lead reveal"></p></div></div>','')),
 sec('vision','Vision and mission','What CADA is working towards.','''  <div class="vm">
   <div class="reveal"><h3>Vision</h3><p>Tamil Nadu as a home for advanced drones and autonomous systems, across air, land, sea and space.</p><div class="soon">Draft wording</div></div>
   <div class="reveal"><h3>Mission</h3><p>The steps CADA will take to get there.</p><div class="soon">Coming soon</div></div>
  </div>''',alt=True),
 sec('leadership','Leadership','The people leading the alliance.','  <div class="leaders">\n'+'\n'.join(leader(r) for r in ['Chairman of the Board','Executive Director','Managing Partner'])+'\n  </div>'),
 sec('partners','Partners','The organisations building the district with CADA.','''  <div class="chips">
   <div class="chip reveal"><h3>Talent and training</h3><p>Partners to be announced</p></div>
   <div class="chip reveal"><h3>Research and development</h3><p>Partners to be announced</p></div>
   <div class="chip reveal"><h3>Technology providers</h3><p>Partners to be announced</p></div>
   <div class="chip reveal"><h3>Manufacturers</h3><p>Partners to be announced</p></div>
  </div>''',alt=True),
])
about_body=about_body.replace('<div class="sec-head"><div><h2 class="reveal">Who we are</h2><p class="lead reveal"></p></div></div>','<h2 class="reveal" style="margin-bottom:34px">Who we are</h2>')
pg=head('About CADA | Chettinad Aerospace Development Alliance','Who CADA is, its vision, leadership and partners.')
pg+='\n<body data-page="about">\n\n'+header('about.html')+'\n\n'+page_hero('About CADA',"The alliance building Tamil Nadu's district for drones and autonomous systems.",'hero-about.jpg','Industrial district among trees, seen from above')+'\n\n'+about_body+'\n\n'+cta('Want to work with CADA?')+'\n\n'+footer(False)
pg=pg.replace('@media','@media')
write('about.html',pg)

# =============================== BUSINESS ===============================
mapsvg='''<svg viewBox="0 0 1600 700" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><g fill="none" stroke="#2D517F" stroke-width="1">'''+''.join(f'<path d="M0 {y}H1600"/>' for y in range(0,700,50))+''.join(f'<path d="M{x} 0V700"/>' for x in range(0,1600,50))+'''</g><g transform="rotate(-24 800 350)"><rect x="520" y="336" width="560" height="28" fill="#2D517F" opacity=".7"/></g></svg>'''
biz='\n\n'.join([
 sec(None,'One district, from design to production','Everything a company needs to take a system from idea to market, in one place.',tiles([(I['design'],'Design','Engineering and prototyping space.'),(I['build'],'Build','Factories for assembly and production.'),(I['test'],'Test','An airstrip at the heart of the district.')],soon='')),
 sec(None,'Why build here','What companies will find in the district.','''  <div class="topics solo" style="grid-template-columns:repeat(2,1fr)">
   <div class="topic reveal"><div><h3>Research partners nearby</h3><p>Universities and labs to work with.</p></div><i>Coming soon</i></div>
   <div class="topic reveal"><div><h3>Shared infrastructure</h3><p>Facilities companies can use without building their own.</p></div><i>Coming soon</i></div>
   <div class="topic reveal"><div><h3>Manufacturers to grow alongside</h3><p>Suppliers and integrators in the same district.</p></div><i>Coming soon</i></div>
   <div class="topic reveal"><div><h3>Support for companies</h3><p>Help with setting up, hiring and networking.</p></div><i>Coming soon</i></div>
  </div>''',alt=True),
 sec(None,'District master plan','How the district will be laid out.',f'''  <div class="mapph reveal">{mapsvg}<div><h3>Master plan</h3><div class="soon">Coming soon</div></div></div>''',link='<a class="more" href="find-space.html">See available space</a>'),
])
pg=head('Business | CADA','Why companies build in the CADA district.')
pg+='\n<body data-page="business">\n\n'+header('business.html')+'\n\n'+page_hero('Business','One hub for designing, building and testing autonomous systems.','hero-business.jpg','Dense industrial park with hills behind')+'\n\n'+biz+'\n\n'+cta('Thinking of building in the district?')+'\n\n'+footer(False)
write('business.html',pg)

# =============================== CONNECTIVITY ===============================
con=sec(None,'Getting here and staying connected','How the district links to the rest of Tamil Nadu and beyond.',tiles([(I['road'],'By road','Highway and road links.'),(I['rail'],'By rail','The nearest rail connections.'),(I['air'],'By air','Airports and the airstrip.'),(I['port'],'To the ports','Routes to the nearest seaports.'),(I['digital'],'Digital','Fibre and mobile networks.'),(I['calendar'],'Planned upgrades','Connectivity projects in the pipeline.')]))
pg=head('Connectivity | CADA','Road, rail, air, port and digital links to the CADA district.')
pg+='\n<body data-page="connectivity">\n\n'+header('connectivity.html')+'\n\n'+page_hero('Connectivity','How the district connects to Tamil Nadu and beyond.','hero-connectivity.jpg','Logistics park beside a highway')+'\n\n'+con+'\n\n'+cta('Questions about getting here?')+'\n\n'+footer(False)
write('connectivity.html',pg)

# =============================== SUSTAINABILITY ===============================
sus=sec(None,'Built to be green','How the district plans to reduce its footprint.',tiles([(I['build'],'Green buildings','Efficient, low-impact buildings.'),(I['sun'],'Clean energy','Renewable power for the district.'),(I['water'],'Water','Saving and reusing water.'),(I['tree'],'Green spaces','Parks and planting across the district.')],cls='tiles two'))
pg=head('Sustainability | CADA','How the CADA district plans to be green.')
pg+='\n<body data-page="sustainability">\n\n'+header('sustainability.html')+'\n\n'+page_hero('Sustainability','A district planned to be green from the start.','hero-sustainability.jpg','Industrial buildings with solar panels on the roofs')+'\n\n'+sus+'\n\n'+cta('Have a sustainability solution?')+'\n\n'+footer(False)
write('sustainability.html',pg)

# =============================== TALENT ===============================
tal='\n\n'.join([
 sec('talent-sec','Talent','Skilled people for an advanced manufacturing district.',tiles([(I['cap'],'University partnerships','Working with universities and colleges.'),(I['tools'],'Skills and training','Courses for engineers and technicians.'),(I['case'],'Careers','Jobs in the district.')])),
 sec('community','Community','A district that works for the people around it.',tiles([(I['calendar'],'Events and networking','Meet-ups, workshops and industry days.'),(I['people'],'For residents','Working with local communities.'),(I['tree'],'Spaces for people','Places to meet, eat and unwind.')]),alt=True),
])
pg=head('Talent and community | CADA','Skills, careers and community in the CADA district.')
pg+='\n<body data-page="talent">\n\n'+header('talent.html')+'\n\n'+page_hero('Talent and community','Skilled people, and a community to grow with.','hero-talent.jpg','Engineer working at a test bench in a lab')+'\n\n'+tal+'\n\n'+cta('Want to partner on skills or careers?')+'\n\n'+footer(False)
write('talent.html',pg)

# =============================== NEWS ===============================
cards=re.findall(r'<a class="n reveal".*?</a>',section('news'),re.S)
cards=[c.replace('<a class="n reveal"','<a class="n reveal" data-kind="news"') for c in cards]
ph=lambda kind,label,title: f'''   <div class="n ph reveal" data-kind="{kind}">
    <small>{label}</small>
    <h3>{title}</h3>
    <span style="color:var(--grey);text-decoration:none">Coming soon</span>
   </div>'''
cards+= [ph('stories','Story','Stories from companies in the district.'),ph('resources','Resource','Brochure and fact sheet.'),ph('resources','Resource','Reports and publications.')]
newsbody=f'''<section class="sec">
 <div class="wrap">
  <div class="tabs" role="group" aria-label="Filter">
   <button type="button" class="on" data-filter="all" aria-pressed="true">All</button>
   <button type="button" data-filter="news" aria-pressed="false">News</button>
   <button type="button" data-filter="stories" aria-pressed="false">Stories</button>
   <button type="button" data-filter="resources" aria-pressed="false">Resources</button>
  </div>
  <div class="ngrid">
{chr(10).join(cards)}
  </div>
 </div>
</section>'''
pg=head('News and stories | CADA','News, stories and resources about the CADA district.')
pg+='\n<body data-page="news">\n\n'+header('news.html')+'\n\n'+page_hero('News and stories','The latest on the district, and the companies building it.','hero-news.jpg','Team meeting in a modern office')+'\n\n'+newsbody+'\n\n'+cta('Media enquiry?')+'\n\n'+footer(False)
write('news.html',pg)

# =============================== FIND SPACE / TEST / INVEST ===============================
def strip_head(s,h2):
    s=re.sub(r'\s*<h2 class="reveal">%s</h2>'%re.escape(h2),'',s,count=1)
    return re.sub(r'\s*<p class="lead reveal">.*?</p>','',s,count=1)
orig_tiles=re.search(r'<div class="tiles">.*?</div>\s*</div>\s*</div>\s*</div>',section('space'),re.S).group(0)
assert orig_tiles.count('class="tile reveal"')==3
space=f"""<section class="sec">
 <div class="wrap">
  <div class="sec-head"><div><h2 class="reveal">Types of space</h2><p class="lead reveal">From open land to move-in units beside the airstrip.</p></div></div>
  {orig_tiles}
 </div>
</section>

<section class="sec alt">
 <div class="wrap">
  <div class="sec-head"><div><h2 class="reveal">Developments</h2><p class="lead reveal">Phases of the district as they open.</p></div></div>
  <div class="topics solo">
   <div class="topic reveal"><div><h3>Phase 1</h3><p>The first plots and buildings.</p></div><i>Coming soon</i></div>
   <div class="topic reveal"><div><h3>Phase 2</h3><p>Expansion of the district.</p></div><i>Coming soon</i></div>
   <div class="topic reveal"><div><h3>Land rates</h3><p>Lease and allotment terms.</p></div><i>Coming soon</i></div>
  </div>
 </div>
</section>"""
pg=head('Find space | CADA','Land, ready-built factories, hangars and labs in the CADA district.')
pg+='\n<body data-page="find-space">\n\n'+header('find-space.html')+'\n\n'+page_hero('Find space','Room to design, build and fly, from a first workshop to full-scale production.','hero-find-space.jpg','Modern industrial building complex from above')+'\n\n'+space+'\n\n'+cta('Looking for space in the district?')+'\n\n'+footer(False)
write('find-space.html',pg)

test=strip_head(section('testing'),'Test &amp; certify')
loc=section('location').replace('href="#news"','href="news.html"')
pg=head('Test & certify | CADA','Flight testing, certification support and validation at the Chettinad airstrip.')
pg+='\n<body data-page="test">\n\n'+header('test-certify.html')+'\n\n'+page_hero('Test &amp; certify','A path from prototype to approval, without leaving the district.','hero-test.jpg','Aircraft engine in a maintenance hangar')+'\n\n'+test+'\n\n'+loc+'\n\n'+cta('Planning a test campaign?')+'\n\n'+footer(False)
write('test-certify.html',pg)

inv=strip_head(section('invest'),'Invest').replace('href="#help"','href="index.html#help"')
inv=re.sub(r'<div class="wrap grid">\s*<div>.*?</div>\s*<div class="topics">','<div class="wrap">\n  <div class="topics solo">',inv,count=1,flags=re.S)
assert 'topics solo' in inv
pg=head('Invest | CADA','Incentives, policies and the steps to set up in the CADA district.')
pg+='\n<body data-page="invest">\n\n'+header('invest.html')+'\n\n'+page_hero('Invest','Everything a company needs to decide on setting up in the district.','hero-invest.jpg','Rows of industrial buildings under a misty sky')+'\n\n'+inv+'\n\n'+cta('Considering an investment?')+'\n\n'+footer(False)
write('invest.html',pg)
print('built')
