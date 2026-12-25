"""CADA website v3 builder. Run from anywhere; writes into the repo."""
import re, os, json, html
R='/home/claude/cada-website'
SITE='https://www.cada-india.com'
V='/home/claude/pdfwork/v3'
SRC=open('/home/claude/pdfwork/index.single.html').read()
def section(id_): return re.search(r'<section[^>]*id="%s"[^>]*>.*?</section>'%re.escape(id_),SRC,re.S).group(0)
def between(a,b):
    i=SRC.index(a)+len(a); return SRC[i:SRC.index(b,i)]

# ------------------------------------------------------------------ CSS / JS
base_css=between('<style>','</style>')
prev_add=open('/home/claude/pdfwork/build_site.py').read()
prev_add=prev_add[prev_add.index("css+='''")+8:prev_add.index("'''",prev_add.index("css+='''")+8)]
os.makedirs(f'{R}/css',exist_ok=True); os.makedirs(f'{R}/js',exist_ok=True)
open(f'{R}/css/site.css','w').write(base_css.strip()+'\n'+prev_add+open(f'{V}/add.css').read())
open(f'{R}/js/site.js','w').write(open(f'{V}/site.js').read())
import hashlib
BUILD=hashlib.md5(open(f'{R}/css/site.css','rb').read()+open(f'{R}/js/site.js','rb').read()).hexdigest()[:8]

# ------------------------------------------------------------------ icons
def svg(p,cls=''): return f'<svg viewBox="0 0 24 24" class="{cls}" aria-hidden="true">{p}</svg>'
IC={
 'search':'<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
 'list':'<path d="M8 6h13M8 12h13M8 18h13"/><circle cx="3.5" cy="6" r="1"/><circle cx="3.5" cy="12" r="1"/><circle cx="3.5" cy="18" r="1"/>',
 'arrow':'<path d="M5 12h14M13 6l6 6-6 6"/>',
 'x':'<path d="M6 6l12 12M18 6 6 18"/>',
 'dl':'<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
 'build':'<path d="M3 21V10l6 3.5V10l6 3.5V10l6 3.5V21z"/><path d="M3 21h18"/>',
 'wing':'<path d="M2 14 22 8l-5 6 5 6-20-6z"/>',
 'engine':'<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="2.5"/><path d="M12 4v5.5M12 14.5V20M4 12h5.5M14.5 12H20"/>',
 'chip':'<rect x="6" y="6" width="12" height="12" rx="1.5"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
 'wrench':'<path d="M15 4a5 5 0 0 0-6 6L3 16l3 3 6-6a5 5 0 0 0 6-6l-3 3-3-3z"/>',
 'drone':'<circle cx="5" cy="5" r="2.5"/><circle cx="19" cy="5" r="2.5"/><circle cx="5" cy="19" r="2.5"/><circle cx="19" cy="19" r="2.5"/><path d="M7 7l3 3M17 7l-3 3M7 17l3-3M17 17l-3-3"/><rect x="9.5" y="9.5" width="5" height="5" rx="1"/>',
 'sat':'<path d="M4 10l6-6 4 4-6 6z"/><path d="M14 14l6-6M10 18l-2 2M16 16a4 4 0 0 0 0-6"/><path d="M13 21a8 8 0 0 0 8-8"/>',
 'shield':'<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/>',
 'check':'<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
 'bolt':'<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 'clock':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'share':'<circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="18" cy="18" r="2.5"/><path d="M8.2 11 15.8 7M8.2 13l7.6 4"/>',
 'pin':'<path d="M12 21s7-6.5 7-12a7 7 0 0 0-14 0c0 5.5 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/>',
 'coin':'<circle cx="12" cy="12" r="9"/><path d="M9 8h6M9 11h6M11 8c3 0 3 6 0 6H9l5 4"/>',
 'flask':'<path d="M9 3h6M10 3v6L4 19a1.5 1.5 0 0 0 1.3 2h13.4A1.5 1.5 0 0 0 20 19L14 9V3"/><path d="M7 15h10"/>',
 'ruler':'<path d="M3 17 17 3l4 4L7 21z"/><path d="M7 13l2 2M10 10l2 2M13 7l2 2"/>',
 'box':'<path d="M3 7 12 3l9 4v10l-9 4-9-4z"/><path d="M3 7l9 4 9-4M12 11v10"/>',
 'tools':'<path d="M14 7l3-3 3 3-3 3M4 20l9-9M7 4a3 3 0 0 0 4 4l9 9-2 2-9-9a3 3 0 0 0-4-4z"/>',
 'flame':'<path d="M12 21c-4 0-7-3-7-7 0-4 4-6 4-11 3 2 5 5 5 8 1-1 2-2 2-4 2 2 3 4 3 7 0 4-3 7-7 7z"/>',
 'lock':'<rect x="5" y="11" width="14" height="10" rx="1.5"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 'handshake':'<path d="M2 12l4-4 4 2 4-2 4 2 4 4-6 6-2-2-2 2-2-2-2 2z"/>',
 'doc':'<path d="M6 2h9l4 4v16H6z"/><path d="M14 2v5h5M9 12h7M9 16h7"/>',
 'road':'<path d="M8 21 11 3M16 21 13 3"/><path d="M12 7v2M12 12v2M12 17v2"/>',
 'rail':'<rect x="6" y="3" width="12" height="13" rx="3"/><path d="M6 10h12M9 13h.01M15 13h.01M8 21l2-5M16 21l-2-5"/>',
 'plane':'<path d="M2 13l20-6-5 6 5 6z"/><path d="M7 12h8"/>',
 'ship':'<path d="M3 16h18l-3 5H6z"/><path d="M6 16V9h7v7M13 11h5v5M9 9V5"/>',
 'wifi':'<path d="M3 9a13 13 0 0 1 18 0M6 13a8 8 0 0 1 12 0M9 16.5a3.5 3.5 0 0 1 6 0"/><circle cx="12" cy="20" r="1"/>',
 'sun':'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5 19 19M5 19l1.5-1.5M17.5 6.5 19 5"/>',
 'drop':'<path d="M12 3s6 7 6 11a6 6 0 0 1-12 0c0-4 6-11 6-11z"/>',
 'leaf':'<path d="M4 20C4 10 10 4 20 4c0 10-6 16-14 16"/><path d="M4 20 13 11"/>',
 'tree':'<circle cx="12" cy="9" r="6"/><path d="M12 15v6M9 21h6"/>',
 'recycle':'<path d="M7 19H4l3-5M17 19h3l-3-5M12 4l-2 3h4zM9 8 6 13M15 8l3 5M8 19h8"/>',
 'cap':'<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5M21 9v6"/>',
 'brief':'<rect x="3" y="7" width="18" height="13" rx="1.5"/><path d="M8 7V4h8v3M3 13h18"/>',
 'people':'<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c0-4 3-6 6-6s6 2 6 6M14 20c0-3 1.5-5 3.5-5S21 17 21 20"/>',
 'cal':'<rect x="3" y="5" width="18" height="16" rx="1.5"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 'mail':'<rect x="3" y="5" width="18" height="14" rx="1.5"/><path d="m3 7 9 6 9-6"/>',
 'phone':'<path d="M5 3h4l2 5-3 2a12 12 0 0 0 6 6l2-3 5 2v4a2 2 0 0 1-2 2A18 18 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
 'news':'<rect x="3" y="4" width="18" height="16" rx="1.5"/><path d="M7 8h10M7 12h10M7 16h6"/>',
 'eye':'<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
}
def ci(name): return f'<span class="ci">{svg(IC[name])}</span>'
ARROW=svg(IC['arrow'],'ico')

# ------------------------------------------------------------------ data (sample figures, used consistently)
STATS=[('200','','','acres','Planned around the Karaikudi airstrip'),
       ('40000','','','jobs','Direct and indirect jobs targeted at full build-out'),
       ('100','','+','companies','Manufacturers, suppliers and research partners targeted'),
       ('2000','₹',' cr','investment','Public and private investment targeted'),
       ('18','',' months','to Phase 1','From land handover to first tenants')]
def stats5(dark=False):
    out=''.join(f'<div class="stat5"><b data-count="{n}" data-pre="{pre}" data-suf="{suf}">{pre}{int(n):,}{suf}</b><i>{lab}</i><span>{d}</span></div>' for n,pre,suf,lab,d in STATS)
    return f'<div class="stats5 reveal">{out}</div>'

SECTORS=[('wing','Aerostructures and components','Fuselage sections, wing parts and precision machined components.','Ready-built units'),
 ('engine','Propulsion and engine parts','Engine components, castings, forgings and special processes.','Ready-built units, land'),
 ('chip','Avionics and electronics','Flight systems, sensors, harnesses and electronic assemblies.','Clean-room bays'),
 ('wrench','MRO and overhaul','Maintenance, repair and overhaul for aircraft and drones.','Hangars'),
 ('drone','Drones and unmanned systems','Design, assembly and flight testing of unmanned aircraft.','Hangars, airstrip access'),
 ('sat','Space tech and payloads','Satellite subsystems, payloads and ground equipment.','Clean-room bays'),
 ('check','Testing and certification','Test, inspection and certification support for every sector.','Shared facilities')]

SPACES=[
 # cat, type label, name, zone, img, size, price, status(tag cls,label)
 ('ready','Ready-built precision unit','Precision Block A, Unit 1','Zone A · Aerostructures','sp-precision-a1.jpg','12,500 sq ft','₹42 / sq ft / month',('green','Available')),
 ('ready','Ready-built precision unit','Precision Block A, Unit 4','Zone A · Aerostructures','sp-precision-a4.jpg','18,000 sq ft','₹40 / sq ft / month',('green','Available')),
 ('clean','Clean-room bay (ISO 7)','Clean Bay C-2','Zone B · Propulsion and systems','sp-clean-c2.jpg','6,000 sq ft','₹65 / sq ft / month',('amber','Phase 1')),
 ('hangar','MRO hangar','Hangar H-1, MRO Bay','Zone C · MRO and testing','sp-hangar-h1.jpg','45,000 sq ft','₹38 / sq ft / month',('green','Available')),
 ('land','Industrial land parcel','Plot L-07','Zone A · Aerostructures','sp-plot-l07.jpg','5 acres','₹85 lakh / acre, 30-year lease',('green','Available')),
 ('land','Anchor land parcel','Plot L-15','Zone C · Beside the airstrip','sp-plot-l15.jpg','25 acres','On request',('amber','Phase 1')),
 ('office','Office and R&D','Innovation Centre, Level 2','Zone D · Innovation and skills','sp-innovation.jpg','2,000 to 8,000 sq ft','₹55 / sq ft / month',('green','Available')),
 ('warehouse','Bonded warehouse','Logistics Warehouse W-1','Zone E · Common facilities','sp-warehouse-w1.jpg','30,000 sq ft','₹28 / sq ft / month',('red','Phase 2')),
]
CATS=[('all','All spaces'),('ready','Ready-built'),('clean','Clean room'),('hangar','Hangars'),('land','Land'),('office','Office and R&D'),('warehouse','Warehouses')]

ZONES=[('A','#2D517F','Aerostructures and components','Precision units and land for structures and machining.'),
       ('B','#AA382E','Propulsion and systems','Clean-room bays for engines, avionics and space hardware.'),
       ('C','#147A72','MRO and testing','Hangars and test areas around the airstrip.'),
       ('D','#b97c14','Innovation and skills campus','Offices, R&D labs and the skills centre.'),
       ('E','#6b7680','Common facilities and logistics','Utilities, bonded warehousing and services.')]

def plan_svg():
    # schematic corridor plan: two crossed runways in zone C, zones around
    return '''<svg viewBox="0 0 640 440" role="img" aria-label="Corridor master plan with five zones around the airstrip">
 <rect width="640" height="440" fill="#f8f6f1"/>
 <path d="M20 400 C140 380 260 420 380 395 S560 380 620 400" fill="none" stroke="#c9c2b4" stroke-width="10"/>
 <path d="M20 400 C140 380 260 420 380 395 S560 380 620 400" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="10 10"/>
 <g class="z" data-z="A"><rect x="30" y="30" width="190" height="160" rx="6" fill="#2D517F" fill-opacity=".16" stroke="#2D517F" stroke-width="2"/>
  <g fill="#2D517F" fill-opacity=".55"><rect x="48" y="50" width="62" height="34"/><rect x="122" y="50" width="80" height="34"/><rect x="48" y="96" width="62" height="34"/><rect x="122" y="96" width="80" height="34"/><rect x="48" y="142" width="154" height="30"/></g>
  <text x="38" y="24" font-family="Archivo,sans-serif" font-weight="700" font-size="13" fill="#2D517F">ZONE A</text></g>
 <g class="z" data-z="B"><rect x="30" y="215" width="190" height="150" rx="6" fill="#AA382E" fill-opacity=".14" stroke="#AA382E" stroke-width="2"/>
  <g fill="#AA382E" fill-opacity=".5"><rect x="48" y="235" width="70" height="50"/><rect x="130" y="235" width="72" height="50"/><rect x="48" y="297" width="154" height="50"/></g>
  <text x="38" y="380" font-family="Archivo,sans-serif" font-weight="700" font-size="13" fill="#AA382E">ZONE B</text></g>
 <g class="z" data-z="C"><rect x="245" y="30" width="220" height="335" rx="6" fill="#147A72" fill-opacity=".12" stroke="#147A72" stroke-width="2"/>
  <rect x="345" y="45" width="22" height="300" fill="#3d4650"/><path d="M356 55v280" stroke="#fff" stroke-width="2" stroke-dasharray="12 10"/>
  <rect x="262" y="170" width="186" height="20" fill="#3d4650"/><path d="M270 180h170" stroke="#fff" stroke-width="2" stroke-dasharray="12 10"/>
  <g fill="#147A72" fill-opacity=".55"><path d="M262 60h66v40c0-14-14-24-33-24s-33 10-33 24z" transform="translate(0 6)"/><rect x="262" y="250" width="66" height="44"/><rect x="384" y="250" width="66" height="44"/></g>
  <text x="253" y="24" font-family="Archivo,sans-serif" font-weight="700" font-size="13" fill="#147A72">ZONE C · AIRSTRIP</text></g>
 <g class="z" data-z="D"><rect x="490" y="30" width="125" height="160" rx="6" fill="#b97c14" fill-opacity=".14" stroke="#b97c14" stroke-width="2"/>
  <g fill="#b97c14" fill-opacity=".55"><circle cx="552" cy="80" r="26"/><rect x="508" y="124" width="90" height="46"/></g>
  <text x="498" y="24" font-family="Archivo,sans-serif" font-weight="700" font-size="13" fill="#8a5a06">ZONE D</text></g>
 <g class="z" data-z="E"><rect x="490" y="215" width="125" height="150" rx="6" fill="#6b7680" fill-opacity=".14" stroke="#6b7680" stroke-width="2"/>
  <g fill="#6b7680" fill-opacity=".55"><rect x="508" y="235" width="90" height="44"/><rect x="508" y="291" width="40" height="54"/><rect x="558" y="291" width="40" height="54"/></g>
  <text x="498" y="380" font-family="Archivo,sans-serif" font-weight="700" font-size="13" fill="#4e5862">ZONE E</text></g>
 <g font-family="IBM Plex Sans,sans-serif" font-size="11" fill="#646a70"><path d="M590 405 l8 -14 l8 14 z" fill="#646a70"/><text x="594" y="422" text-anchor="middle">N</text></g>
</svg>'''

def gmap_embed():
    return ('<iframe class="gmap" title="Google Maps: CADA site, Kanadukathan" '
            'src="https://www.google.com/maps?q=10.1600,78.7870&z=15&t=h&output=embed" '
            'loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>')

def region_svg():
    # schematic: Tamil Nadu nodes (positions approximate, not to scale)
    return '''<svg viewBox="0 0 560 420" role="img" aria-label="Schematic map of the corridor's links to airports, rail and port">
 <rect width="560" height="420" fill="#f8f6f1"/>
 <path d="M130 30 C210 20 300 40 360 70 C400 95 430 150 470 210 C440 260 420 320 380 380 C330 395 270 400 220 390 C170 350 140 300 120 240 C100 170 100 100 130 30z" fill="#eae5db" stroke="#d6cfc1"/>
 <g stroke="#2D517F" stroke-width="2" stroke-dasharray="5 6" fill="none"><path d="M330 205 L285 120"/><path d="M330 205 L230 245"/><path d="M330 205 L262 360"/><path d="M330 205 L336 236"/></g>
 <g font-family="IBM Plex Sans,sans-serif" font-size="13" fill="#2b3036">
  <circle cx="285" cy="120" r="6" fill="#2D517F"/><text x="274" y="104" text-anchor="end">Tiruchirappalli Airport</text><text x="274" y="120" text-anchor="end" fill="#646a70" font-size="12">about 100 km by road</text>
  <circle cx="230" cy="245" r="6" fill="#2D517F"/><text x="140" y="268">Madurai Airport</text><text x="140" y="284" fill="#646a70" font-size="12">about 85 km</text>
  <circle cx="262" cy="360" r="6" fill="#2D517F"/><text x="276" y="364">V.O. Chidambaranar Port, Thoothukudi</text><text x="276" y="380" fill="#646a70" font-size="12">about 200 km</text>
  <circle cx="336" cy="236" r="5" fill="#646a70"/><text x="348" y="248" font-size="12">Karaikudi Jn</text>
 </g>
 <circle cx="330" cy="205" r="16" fill="#AA382E" fill-opacity=".18"/><circle cx="330" cy="205" r="8" fill="#AA382E"/>
 <text x="350" y="200" font-family="Archivo,sans-serif" font-weight="700" font-size="15" fill="#1c3657">CADA</text>
 <text x="350" y="217" font-family="IBM Plex Sans,sans-serif" font-size="12" fill="#646a70">Karaikudi airstrip, Kanadukathan</text>
 <text x="20" y="405" font-family="IBM Plex Sans,sans-serif" font-size="11" fill="#8a8f94">Schematic. Distances approximate.</text>
</svg>'''

# ------------------------------------------------------------------ site chrome
PAGES=[('about.html','About'),('business.html','Business'),('find-space.html','Spaces and land'),('connectivity.html','Connectivity'),
       ('sustainability.html','Sustainability'),('talent.html','Talent'),('community.html','Community'),('news.html','News and stories'),('contact.html','Contact')]
NEXT={p:PAGES[(i+1)%len(PAGES)] for i,(p,_) in enumerate(PAGES)}
NEXT_DESC={'about.html':'Who CADA is, the alliance and its leadership.','business.html':'Why CADA, sectors, shared facilities and testing.','find-space.html':'Units, hangars, land and the master plan.',
 'connectivity.html':'Airports, rail, port and digital links.','sustainability.html':'How the corridor is planned to be green.','talent.html':'Skills, training and careers.',
 'community.html':'Events and the people around the corridor.','news.html':'The latest from CADA.','contact.html':'Every way to reach the alliance.'}

NAV=[('About',[('about.html','About CADA','Who we are and what we do'),('about.html#members','Our partners','Government, industry and institutions'),('about.html#roadmap','Roadmap','Milestones to full build-out'),('about.html#leadership','Leadership','Ampa Palaniappan, Maj Gen M. Indrabalan, Krishna Kumar')]),
     ('Business',[('business.html','Why CADA','What the corridor offers companies'),('business.html#sectors','Sectors we serve',''),('business.html#facilities','Shared facilities',''),('business.html#testing','Test and certify',''),('business.html#incentives','Support and incentives','')]),
     ('find-space.html','Spaces and land'),
     ('The corridor',[('connectivity.html','Connectivity','Airports, rail, port, digital'),('sustainability.html','Sustainability','A greener corridor'),('talent.html','Talent','Skills and careers'),('community.html','Community','Events and people')]),
     ('news.html','News'),('contact.html','Contact')]

def header(page):
    out=[];mob=[]
    for item in NAV:
        if isinstance(item[1],list):
            label,items=item
            cur=any(u.split('#')[0]==page and '#' not in u for u,_,_ in items) or any(u.split('#')[0]==page for u,_,_ in items)
            links='\n'.join(f'     <a href="{u}"{" class=\"cur\"" if u==page else ""}>{t}{f"<small>{s}</small>" if s else ""}</a>' for u,t,s in items)
            out.append(f'''   <div class="dd{' cur' if cur else ''}"><button type="button" aria-expanded="false" aria-haspopup="true">{label}</button>
    <div class="panel">
{links}
    </div>
   </div>''')
            ml='\n'.join(f'  <a href="{u}"{" class=\"cur\"" if u==page else ""}>{t}</a>' for u,t,_ in items)
            mob.append(f' <details class="{"cur" if cur else ""}"{" open" if cur else ""}><summary>{label}</summary>\n{ml}\n </details>')
        else:
            u,t=item
            out.append(f'   <a href="{u}"{" class=\"cur\"" if u==page else ""}>{t}</a>')
            mob.append(f' <a class="item{" on" if u==page else ""}" href="{u}">{t}</a>')
    home=page=='index.html'
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="announce"><div class="wrap"><p>CADA and TIDCO have signed an MoU to develop the Karaikudi airstrip. <a href="news.html">Read more →</a></p></div></div>
<header class="top">
 <div class="wrap">
  <a class="brand" href="{'#top' if home else 'index.html'}"><img src="assets/cada-logo.svg" alt="CADA home"></a>
  <nav id="mainnav" aria-label="Main">
{chr(10).join(out)}
  </nav>
  <div class="tools">
   <button class="tool" type="button" data-open-search aria-label="Search the site">{svg(IC['search'])}</button>
   <a class="btn" href="contact.html" data-enquire>Enquire now</a>
   <button class="menu-btn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span></button>
  </div>
 </div>
</header>
<nav class="mnav" id="mnav" aria-label="Menu">
 <a class="item{' on' if home else ''}" href="index.html">Home</a>
{chr(10).join(mob)}
 <a class="btn" href="contact.html" data-enquire>Enquire now</a>
</nav>'''

def field(name,label,typ='text',req=True,half=False,ph='',auto='',hint='',options=None,extra=''):
    lab=f'<label for="{{fid}}-{name}">{label}{" <span class=\"req\">*</span>" if req else ""}</label>'
    if options is not None:
        opts=''.join(f'<option value="{v}">{t}</option>' for v,t in options)
        ctl=f'<select id="{{fid}}-{name}" name="{name}"{" required" if req else ""} aria-describedby="{{fid}}-{name}-e">{opts}</select>'
    elif typ=='textarea':
        ctl=f'<textarea id="{{fid}}-{name}" name="{name}" rows="4" maxlength="1000" placeholder="{ph}" aria-describedby="{{fid}}-{name}-e"></textarea><div class="count">0 / 1000</div>'
    else:
        ctl=f'<input id="{{fid}}-{name}" name="{name}" type="{typ}" placeholder="{ph}"{f" autocomplete=\"{auto}\"" if auto else ""} aria-describedby="{{fid}}-{name}-e"{extra}>'
    h=f'<div class="hint">{hint}</div>' if hint else ''
    return f'<div class="fld">{lab}{ctl}{h}<div class="err" id="{{fid}}-{name}-e" hidden></div></div>'

def enq_form(fid):
    f=f'''<form class="enq" id="{fid}" novalidate>
 <input type="hidden" name="type" value="invest"><input type="hidden" name="space" value="">
 <div class="hp" aria-hidden="true"><label>Company website (leave blank)<input type="text" name="company_website" tabindex="-1" autocomplete="off"></label></div>
 <div class="etype" role="group" aria-label="Type of enquiry"><button type="button" data-t="invest" aria-pressed="true">Investment / leasing</button><button type="button" data-t="alliance" aria-pressed="false">Alliance / partnership</button><button type="button" data-t="general" aria-pressed="false">General</button></div>
 <div class="space-chip" hidden>{svg(IC['build'],'ico')}<span></span><button type="button" aria-label="Remove space">{svg(IC['x'],'ico')}</button></div>
 <div class="draft-note" hidden><span></span></div>
 <div class="err-sum" tabindex="-1" role="alert" hidden><h3></h3><ul></ul></div>
 <fieldset class="fs"><legend>1. About you</legend>
  <div class="row2">{field('first','First name',auto='given-name')}{field('last','Last name',auto='family-name')}</div>
  {field('email','Work email','email',auto='email',hint='An official company or organisation address is preferred.')}
  <div class="fld"><label for="{{fid}}-mobile">Mobile number <span class="req">*</span></label><div class="row-cc"><select name="cc" aria-label="Country code"><option value="+91">India (+91)</option><option value="+971">UAE (+971)</option><option value="+968">Oman (+968)</option><option value="+65">Singapore (+65)</option><option value="+44">UK (+44)</option><option value="+1">USA (+1)</option></select><input id="{{fid}}-mobile" name="mobile" type="tel" inputmode="tel" autocomplete="tel-national" placeholder="98400 12345" aria-describedby="{{fid}}-mobile-e"></div><div class="err" id="{{fid}}-mobile-e" hidden></div></div>
 </fieldset>
 <fieldset class="fs"><legend>2. Your organisation</legend>
  {field('company','Organisation',auto='organization')}
  <div class="row2">{field('orgtype','Type of organisation',req=False,options=[('','Select'),('Government or public body','Government or public body'),('Company','Company'),('Startup or MSME','Startup or MSME'),('Research or academic','Research or academic'),('Industry body or association','Industry body or association'),('Investor','Investor'),('Other','Other')])}{field('role','Designation',req=False,auto='organization-title')}</div>
  {field('sector','Sector or area of work',req=False,options=[('','Select a sector')]+[(s[1],s[1]) for s in SECTORS]+[('Other','Other')])}
 </fieldset>
 <fieldset class="fs"><legend>3. Your requirement</legend>
  <p class="fs-note">Any organisation can get in touch. Tell us what you need, attach your details, or both.</p>
  <div class="row2" data-for="invest">{field('facility','Facility type',req=False,options=[('','Select'),('Ready-built unit','Ready-built unit'),('Clean-room bay','Clean-room bay'),('Hangar','Hangar'),('Land parcel','Land parcel'),('Office and R&D','Office and R&D'),('Warehouse','Warehouse')])}{field('size','Space needed',req=False,ph='e.g. 10,000 sq ft or 5 acres')}</div>
  <div data-for="invest">{field('timeline','When do you need it?',req=False,options=[('','Select'),('Within 6 months','Within 6 months'),('6 to 12 months','6 to 12 months'),('12 to 24 months','12 to 24 months'),('Exploring','Just exploring')])}</div>
  <div data-for="alliance">{field('ptype','Type of partnership',req=False,options=[('','Select'),('Alliance member','Become an alliance member'),('Technology partner','Technology partner'),('Research partner','Research or academic partner'),('Training partner','Training partner'),('Government','Government or public body')])}</div>
  {field('message','Tell us about your requirement','textarea',req=False,ph='Products, processes, capabilities, timelines, anything that helps us respond well. Optional if you attach a document below.')}
  <div class="fld"><label for="{{fid}}-file">Attach your information</label><div class="hint">Company profile, capability statement, brochure or requirement. PDF, Word, PowerPoint, Excel or image, up to 10 MB.</div>
   <label class="drop" for="{{fid}}-file"><input id="{{fid}}-file" name="file" type="file" accept=".pdf,.doc,.docx,.ppt,.pptx,.xls,.xlsx,.png,.jpg,.jpeg" aria-describedby="{{fid}}-file-e">{svg(IC['dl'],'dzi')}<span class="dz-t">Drag a file here or <b>browse</b></span></label>
   <div class="file-chip" hidden><span class="fc-i">{svg(IC['doc'],'ico')}</span><span class="fc-n"></span><span class="fc-s"></span><button type="button" class="fc-x" aria-label="Remove file">{svg(IC['x'],'ico')}</button></div>
   <div class="err" id="{{fid}}-file-e" hidden></div></div>
  <label class="chk"><input type="checkbox" name="consent" aria-describedby="{{fid}}-consent-e"><span>I agree that CADA may contact me about this enquiry, in line with the <a href="privacy.html" target="_blank" rel="noopener">privacy policy</a>. <span class="req">*</span></span></label><div class="err" id="{{fid}}-consent-e" hidden></div>
  <label class="chk"><input type="checkbox" name="human" aria-describedby="{{fid}}-human-e"><span>I confirm I’m a human, not an automated system. <span class="req">*</span></span></label><div class="err" id="{{fid}}-human-e" hidden></div>
 </fieldset>
 <div class="factions"><button class="btn" type="submit"><span>Send enquiry</span>{ARROW}</button><button class="linkbtn" type="button" data-save-draft>Save draft and continue later</button></div>
 <p class="fineprint">Your enquiry is sent to CADA and our team will get back to you within 2 business days. An attached file is recorded by name only for now.</p>
</form>'''
    return f.replace('{fid}',fid)

DRAWER=f'''<div class="drawer" id="drawer" hidden role="dialog" aria-modal="true" aria-labelledby="drawer-title">
 <div class="scrim" data-close-drawer></div>
 <div class="sheet">
  <div class="dh"><div class="eyebrow">Leasing and alliance enquiries</div><h2 id="drawer-title">Get in touch</h2><p>Government body, company, institution or investor: tell us what you need or attach your details. Our team replies within 2 business days.</p>
   <button class="x" type="button" data-close-drawer aria-label="Close">{svg(IC['x'])}</button></div>
  <div class="db">
{enq_form('drawer-form')}
  </div>
 </div>
</div>'''

SEARCH_IDX=[
 {'t':'Spaces and land','d':'Ready-built units, clean rooms, hangars and land parcels','u':'find-space.html','k':'space unit factory hangar land plot lease rent','top':1},
 {'t':'Master plan and zones','d':'Five zones around the airstrip','u':'find-space.html#plan','k':'zone map layout campus'},
 {'t':'Specifications by space type','d':'Clear heights, floor loading, power','u':'find-space.html#specs','k':'specs height loading power crane'},
 {'t':'How to secure space','d':'Five steps from enquiry to move-in','u':'find-space.html#process','k':'process steps lease apply'},
 {'t':'Why CADA','d':'What the corridor offers companies','u':'business.html','k':'business invest benefits','top':1},
 {'t':'Sectors we serve','d':'Aerostructures, propulsion, avionics, MRO, drones, space','u':'business.html#sectors','k':'sector drone space mro avionics'},
 {'t':'Shared facilities','d':'NDT lab, metrology, tool room, bonded warehouse','u':'business.html#facilities','k':'facility lab testing ndt'},
 {'t':'Test and certify','d':'Flight testing and certification support at the airstrip','u':'business.html#testing','k':'test certify flight bvlos drone','top':1},
 {'t':'Support and incentives','d':'Facilitation, policy support and early-tenant benefits','u':'business.html#incentives','k':'incentive subsidy policy invest'},
 {'t':'About CADA','d':'Who we are, purpose and the four pillars','u':'about.html','k':'about vision mission','top':1},
 {'t':'Leadership','d':'Ampa Palaniappan, Maj Gen M. Indrabalan, Krishna Kumar','u':'about.html#leadership','k':'leadership board chairman director partner palaniappan indrabalan krishna kumar'},
 {'t':'Our partners','d':'VDUT-AI, Alpha Investment Capital, Government of Tamil Nadu, TIDCO, Guidance Tamil Nadu','u':'about.html#members','k':'members partners alliance tidco guidance government tamil nadu vdut alpha'},
 {'t':'Roadmap','d':'Milestones to full build-out','u':'about.html#roadmap','k':'timeline phase roadmap'},
 {'t':'Connectivity','d':'Airports, rail, port and digital links','u':'connectivity.html','k':'airport madurai trichy rail port road distance'},
 {'t':'Sustainability','d':'Renewable power, water and green cover','u':'sustainability.html','k':'green solar water'},
 {'t':'Talent','d':'Skills, training and careers','u':'talent.html','k':'jobs careers skills training university'},
 {'t':'Community','d':'Events and the people around the corridor','u':'community.html','k':'events community'},
 {'t':'News and stories','d':'The latest from CADA','u':'news.html','k':'news media press'},
 {'t':'Contact','d':'Email, address and enquiry form','u':'contact.html','k':'contact email address visit','top':1},
 {'t':'Download brochure','d':'CADA overview (PDF)','u':'assets/cada-brochure.pdf','k':'brochure pdf download'},
]
SEARCH=f'''<div class="search" id="search" hidden role="dialog" aria-modal="true" aria-label="Search">
 <div class="sbox"><div class="sin">{svg(IC['search'])}<input type="search" placeholder="Search spaces, sectors, contacts…" aria-label="Search"><button class="sclose" type="button" data-close-search>Esc</button></div><div id="search-results"></div></div>
 <div style="position:fixed;inset:0;z-index:-1" data-close-search></div>
</div>
<script>window.CADA_SEARCH={json.dumps(SEARCH_IDX)};</script>'''

def footer(page):
    nx=NEXT.get(page)
    nextband=f'''<section class="nextp"><div class="wrap"><a href="{nx[0]}"><div><small>Next</small><b>{nx[1]}</b><span>{NEXT_DESC[nx[0]]}</span></div><span class="arr">{svg(IC['arrow'])}</span></a></div></section>''' if nx else ''
    return f'''{nextband}
<footer>
 <div class="wrap">
  <div class="fgrid">
   <div>
    <img src="assets/cada-logo.svg" alt="CADA logo">
    <p style="font:600 19px/1.3 Archivo,sans-serif">Chettinad Aerospace<br>Development Alliance</p>
    <p class="fdesc">An integrated aerospace and drone corridor and industry alliance at the Karaikudi airstrip, Tamil Nadu.</p>
    <div class="bars4"><i style="background:#2D517F"></i><i style="background:#AA382E"></i><i style="background:#DEA239"></i><i style="background:#147A72"></i></div>
   </div>
   <div><h4>Explore</h4><a href="about.html">About</a><a href="business.html">Business</a><a href="find-space.html">Spaces and land</a><a href="connectivity.html">Connectivity</a><a href="sustainability.html">Sustainability</a></div>
   <div><h4>More</h4><a href="talent.html">Talent</a><a href="community.html">Community</a><a href="news.html">News and stories</a><a href="contact.html">Contact</a><a href="privacy.html">Privacy policy</a></div>
   <div class="fcontact"><h4>Get in touch</h4><p><a href="mailto:info@cada-india.com">info@cada-india.com</a></p><p>Kanadukathan, Sivaganga district, Tamil Nadu</p>
    <a class="btn light" href="assets/cada-brochure.pdf" download>{svg(IC['dl'],'ico')} Download brochure</a></div>
  </div>
  <div class="fine">
   <span>© 2026 Chettinad Aerospace Development Alliance.</span>
   <span><a href="privacy.html">Privacy policy</a></span>
  </div>
 </div>
</footer>
{DRAWER}
{SEARCH}
<script src="js/site.js?v={BUILD}"></script>
</body>
</html>
'''

def head(title,desc,fname='index.html'):
    url=SITE+'/'+('' if fname=='index.html' else fname)
    img=SITE+'/assets/og-share.jpg'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="CADA">
<meta property="og:title" content="{html.escape(title,quote=True)}">
<meta property="og:description" content="{html.escape(desc,quote=True)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title,quote=True)}">
<meta name="twitter:description" content="{html.escape(desc,quote=True)}">
<meta name="twitter:image" content="{img}">
<meta name="theme-color" content="#1c3657">
<link rel="icon" href="assets/cada-logo.svg" type="image/svg+xml">
<link rel="icon" href="assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="assets/favicon-16.png" sizes="16x16" type="image/png">
<link rel="shortcut icon" href="assets/favicon.ico">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css?v={BUILD}">
</head>'''

def page(fname,title,desc,body,dark_hero=True):
    html_=head(title,desc,fname)+f'\n<body data-page="{fname}">\n'+header(fname)+'\n<main id="main">\n'+body+'\n</main>\n'+footer(fname)
    html_=re.sub(r'<img (?![^>]*\balt=)', '<img alt="" ', html_)
    open(f'{R}/{fname}','w').write(html_)

def hero(title,lead,img,alt,crumb,btns=''):
    return f'''<section class="hero page" id="top">
 <img class="bg" src="assets/{img}" alt="{alt}">
 <div class="wrap">
  <div class="crumbs"><a href="index.html">Home</a><span>/</span>{crumb}</div>
  <h1>{title}</h1>
  <p>{lead}</p>{f'<div class="btns">{btns}</div>' if btns else ''}
 </div>
</section>'''

def sec(body,id_=None,cls='',eyebrow='',title='',lead='',link=''):
    hd=''
    if title:
        hd=f'<div class="sec-head"><div>{f"<div class=\"eyebrow reveal\">{eyebrow}</div>" if eyebrow else ""}<h2 class="reveal">{title}</h2>{f"<p class=\"lead reveal\">{lead}</p>" if lead else ""}</div>{link}</div>'
    return f'<section class="sec {cls}"{f" id=\"{id_}\"" if id_ else ""}>\n <div class="wrap">\n  {hd}\n{body}\n </div>\n</section>'

def cards(items,cols='',hov=True):
    out=[]
    for it in items:
        icon,t,d=it[:3]; extra=it[3] if len(it)>3 else ''; href=it[4] if len(it)>4 else ''; cls=it[5] if len(it)>5 else ''
        tag='a' if href else 'div'
        out.append(f'<{tag} class="card reveal {cls}{" hov" if hov and not href else ""}"{f" href=\"{href}\"" if href else ""}>{ci(icon)}<h3>{t}</h3><p>{d}</p>{extra}</{tag}>')
    return f'<div class="cards {cols}">'+''.join(out)+'</div>'

def cta2(title,sub,label='Enquire now',typ='',href='',secondary=True):
    dt=f' data-type="{typ}"' if typ else ''
    btn=f'<a class="btn light" href="{href}">{label}</a>' if href else f'<a class="btn light" href="contact.html" data-enquire{dt}>{label}</a>'
    return f'''<section class="cta2"><div class="wrap"><h2 class="reveal">{title}</h2><p class="reveal">{sub}</p><div class="btns">{btn}{f'<a class="btn line-light" href="assets/cada-brochure.pdf" download>{svg(IC["dl"],"ico")} Download brochure</a>' if secondary else ''}</div></div></section>'''

def listing(s,i):
    cat,typ,name,zone,img,size,price,(tc,tl)=s
    return f'''<article class="lst reveal" data-cat="{cat}"><div class="li"><img src="assets/{img}" alt="{typ}, {name}" loading="lazy"><span class="tg dev">Under development</span></div><div class="lb"><small>{typ}</small><h3>{name}</h3><p class="loc">{svg(IC['pin'],'ico')} {zone}</p><dl><div><dt>Size</dt><dd>{size}</dd></div><div><dt>Indicative rate</dt><dd>{price}</dd></div></dl><a class="btn" href="contact.html" data-enquire data-type="invest" data-space="{name}">Enquire about this space</a></div></article>'''

def faq(items):
    return '<div class="faq">'+''.join(f'<details><summary>{q}</summary><div class="ans">{a}</div></details>' for q,a in items)+'</div>'

def media(img,alt,body,flip=False,badge=''):
    return f'<div class="media{" flip" if flip else ""}"><div class="mimg reveal"><img src="assets/{img}" alt="{alt}" loading="lazy">{badge}</div><div class="reveal">{body}</div></div>'

PILLARS='''<div class="pillars4">
 <div class="p4 c1 reveal"><small>Pillar 01</small><h3>Manufacture</h3><p>Precision-grade space to build components, systems and complete platforms.</p><a href="find-space.html">Find space</a></div>
 <div class="p4 c2 reveal"><small>Pillar 02</small><h3>Innovate</h3><p>R&amp;D labs, prototyping and a test airstrip for new ideas.</p><a href="business.html#testing">Test and certify</a></div>
 <div class="p4 c3 reveal"><small>Pillar 03</small><h3>Skill</h3><p>A skills centre and partners training the workforce the corridor needs.</p><a href="talent.html">Talent</a></div>
 <div class="p4 c4 reveal"><small>Pillar 04</small><h3>Sustain</h3><p>Clean power, water reuse and green cover, planned in from day one.</p><a href="sustainability.html">Sustainability</a></div>
</div>'''

MEMBERS=[('partner','VDUT-AI','Development partner','logo-vdut.png'),('partner','Alpha Investment Capital','Investment partner','logo-alpha.png'),
         ('gov','Government of Tamil Nadu','Partnerships','logo-gotn.png'),('gov','TIDCO','Industry body','logo-tidco.png'),('gov','Guidance Tamil Nadu','State agency','logo-guidance-tn.png')]
def members(n=12,filters=True):
    cats=[('all','All'),('partner','Partners'),('gov','Government')]
    chips=('<div class="chips-f" data-filter-group="#members-grid" role="group" aria-label="Filter members">'+''.join(f'<button type="button" data-f="{k}" class="{"on" if k=="all" else ""}" aria-pressed="{"true" if k=="all" else "false"}">{t}</button>' for k,t in cats)+'</div>') if filters else ''
    out=[];k=0
    for c,name,lab,ini in MEMBERS[:n]:
        if name: out.append(f'<div class="mem real reveal" data-cat="{c}"><span class="lg"><img src="assets/{ini}" alt="{name} logo"></span><small>{lab}</small></div>')
        else: k+=1; out.append(f'<div class="mem reveal" data-cat="{c}"><span class="mk">{k:02d}</span><b>Alliance member</b><small>{lab}</small></div>')
    items=''.join(out)
    return chips+f'<div class="members" id="members-grid">{items}</div>'

NEWS_REAL=[('https://en.channeliam.com/?p=127509','Channel iAM','TIDCO agreement reported for a Drone Industrial Cluster at Kanadukathan.','news-drone.jpg'),
 ('https://www.dtnext.in/news/tamilnadu/tamil-nadu-government-floats-rs-397-cr-tender-to-revive-chettinad-airstrip-as-aviation-hub','DT Next','Tamil Nadu floats a tender to revive the Karaikudi airstrip as an aviation hub.','airstrip.jpg'),
 ('https://swarajyamag.com/amp/story/news-brief/tamil-nadu-moves-to-revive-historic-chettinad-airport-as-aviation-and-training-hub-report','Swarajya · December 2025','Airstrip considered for flying training and drone testing.','b-tech.jpg')]
def story(u,src,t,img,kind='news',ext=True,cta='Read the report'):
    return f'<a class="story reveal" data-cat="{kind}" href="{u}"{" target=\"_blank\" rel=\"noopener\"" if ext else ""}><div class="si"><img src="assets/{img}" alt="" loading="lazy"></div><div class="sb"><small>{src}</small><h3>{t}</h3><span class="go">{cta} →</span></div></a>'

# ================================================================== HOME
h_hero='''<section class="hero" id="top">
 <img class="bg" src="assets/hero.jpg" alt="Aerial view of an industrial corridor">
 <div class="wrap">
  <h1>Building India's next <span>aerospace and drone corridor</span> in Tamil&nbsp;Nadu.</h1>
  <p>An integrated industrial park at the Karaikudi airstrip, for air, land, sea and space.</p>
  <div class="btns"><a class="btn light" href="business.html">Explore investment</a><a class="btn line-light" href="find-space.html">Find space</a></div>
 </div>
</section>'''
quick=f'''<section class="quick" aria-label="Quick links"><div class="wrap"><div class="grid">
 <a class="q q1" href="find-space.html"><span class="qi">{svg(IC['build'])}</span><span class="qt"><b>Find space</b><span>Units, hangars and land</span></span><span class="qa">{svg(IC['arrow'])}</span></a>
 <a class="q q2" href="business.html#incentives"><span class="qi">{svg(IC['coin'])}</span><span class="qt"><b>Invest</b><span>Support and incentives</span></span><span class="qa">{svg(IC['arrow'])}</span></a>
 <a class="q q3" href="business.html#testing"><span class="qi">{svg(IC['check'])}</span><span class="qt"><b>Test and certify</b><span>From prototype to approval</span></span><span class="qa">{svg(IC['arrow'])}</span></a>
 <a class="q q4" href="contact.html"><span class="qi">{svg(IC['phone'])}</span><span class="qt"><b>Get help</b><span>Talk to our team</span></span><span class="qa">{svg(IC['arrow'])}</span></a>
</div></div></section>'''
h_about=f'''<section class="sec connect2" id="about">
<img class="c2-bg" src="assets/airstrip.jpg" alt="">
<div class="wrap">
<div class="c2-head reveal"><h2>Everything you need, in one place.</h2><p>One site where an idea can travel from the drawing board to the runway.</p></div>
<div class="c2-viz reveal" role="img" aria-label="Manufacturers, suppliers, researchers and government converging at CADA">
<svg class="c2-lines" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="M12.5 67 C 12.5 50 50 50 50 41"/><path d="M37.5 67 C 37.5 52 50 48 50 41"/><path d="M62.5 67 C 62.5 52 50 48 50 41"/><path d="M87.5 67 C 87.5 50 50 50 50 41"/></svg>
<div class="c2-hub"><img src="assets/cada-logo.svg" alt="CADA"></div>
<div class="c2-row"><div class="c2-chip"><span class="ci2">{svg(IC['build'])}</span><b>Manufacturers</b></div><div class="c2-chip"><span class="ci2">{svg(IC['box'])}</span><b>Suppliers</b></div><div class="c2-chip"><span class="ci2">{svg(IC['flask'])}</span><b>Researchers</b></div><div class="c2-chip"><span class="ci2">{svg(IC['shield'])}</span><b>Government</b></div></div>
</div>
<div class="c2-cap reveal">
<p class="c2-bridge">One airfield to test, train, trial and certify.</p>
<div class="c2-caprow">
<div class="c2-capcard"><span class="ci2">{svg(IC['bolt'])}</span><b>Test</b><span class="capd">Ground and flight testing on a dedicated airstrip.</span></div>
<div class="c2-capcard"><span class="ci2">{svg(IC['people'])}</span><b>Train</b><span class="capd">Train pilots and operators.</span></div>
<div class="c2-capcard"><span class="ci2">{svg(IC['plane'])}</span><b>Trial</b><span class="capd">Run live flight trials before you scale up.</span></div>
<div class="c2-capcard"><span class="ci2">{svg(IC['check'])}</span><b>Certify</b><span class="capd">A clear path to certification, with partners on hand.</span></div>
</div>
</div>
<div class="c2-foot reveal"><a class="more" href="about.html">About the alliance</a></div>
</div></section>'''
h_pillars=f'<section>{PILLARS}</section>'
h_stats=sec(stats5(),cls='alt',title='The numbers.',lead='Targets at full build-out.')
domains=section('domains').replace('One alliance. Four domains of autonomy.','Four domains of autonomy.').replace('src="assets/space.jpg" alt="Earth seen from space"','src="assets/space.jpg" alt="Space telescope in orbit above Earth" style="object-position:center 12%"')
sect_items=[(ic,t,d,f'<div class="foot"><span>Typical space: <b>{sp}</b></span></div>','',('feature' if t.startswith('Testing') else '')) for ic,t,d,sp in SECTORS]
h_sectors=sec(cards(sect_items),id_='sectors',eyebrow='Sectors we serve',title='Built for every part of aerospace, drone and unmanned systems.',link='<a class="more" href="business.html#sectors">Explore sectors</a>')
h_spaces=sec(media('hero-find-space.jpg','Modern industrial buildings from above','''<h2>Units, hangars and land, under development.</h2><p class="lead">Six types of space are planned across five zones, from precision units to serviced land beside the runway.</p><div class="btns"><a class="btn" href="find-space.html">See planned spaces</a><a class="btn ghost" href="find-space.html#plan">See the master plan</a></div>''',flip=True,badge='<div class="badge"><b>200 acres</b><span>Planned corridor</span></div>'),cls='alt spaces-intro',title='Our spaces.')
eco=section('ecosystem')
h_members=sec(members(6,filters=False),cls='',title='Our partners.',lead='Government, industry, research and investment partners building the corridor together.',link='<a class="more" href="about.html#members">See all partners</a>')
h_conn=sec(media('hero-connectivity.jpg','Logistics park beside a highway','''<h2>Two international airports within about 100 km.</h2><p class="lead">Rail at Karaikudi and road links to the port of Thoothukudi.</p><a class="more" href="connectivity.html">Explore connectivity</a>'''),cls='alt')
h_talent=sec(media('hero-talent.jpg','Engineer at a test bench','''<div class="eyebrow">Talent</div><h2>A skills centre on campus.</h2><p class="lead">Training partners and a pipeline of engineers and technicians for the companies that set up here.</p><ul class="ticks"><li>Industry-designed courses for technicians</li><li>Internships and placements with alliance members</li></ul><a class="more" href="talent.html">Explore talent</a>''',flip=True))
h_quote=sec('''<div class="quote2 reveal"><svg viewBox="0 0 48 48" aria-hidden="true"><path d="M8 34c0-10 5-18 14-22l2 4c-5 3-8 7-8 11h7v12H8zm22 0c0-10 5-18 14-22l2 4c-5 3-8 7-8 11h7v12H30z"/></svg><div><blockquote>We are building the place where India's next generation of aircraft, drones and space systems will be designed, tested and made.</blockquote><cite>Chettinad Aerospace Development Alliance</cite></div></div>''',cls='alt')
h_stories=sec('<div class="stories">'+''.join(story(*n) for n in NEWS_REAL)+'</div>',cls='alt',title='Latest from CADA.',link='<a class="more" href="news.html">View all</a>')
h_help=section('help')
h_help=re.sub(r'<form id="f".*?</form>','''<div class="inline-form reveal"><div class="eyebrow">Ready to talk?</div><h3 style="font-size:24px">Enquire about space</h3><p style="color:var(--grey);margin:8px 0 18px">Tell us what you need and our team will get back to you within 2 business days.</p><a class="btn" href="contact.html" data-enquire>Enquire now</a><hr style="border:0;border-top:1px solid var(--line);margin:26px 0"><h3 style="font-size:20px">Prefer to talk?</h3><p style="color:var(--grey);margin-top:6px">See our address and how to reach us.</p><a class="more" href="contact.html">Contact CADA</a></div>''',h_help,flags=re.S)
for t,k in [('Setting up a company','invest'),('Research collaboration','alliance'),('Government and institutions','general'),('Investment','invest')]:
    h_help=h_help.replace(f'data-topic="{t}"',f'data-type="{k}"')
h_cta=cta2('Ready to build with CADA?','Talk to our team about space, incentives and timelines.')
LEADERS=[('Co-Founder and Chairman of the Board','Ampa Palaniappan','Chairs the board and sets the alliance’s direction.','leader-chairman.jpg?v=4'),
 ('Founder and Executive Director','Maj Gen M. Indrabalan (Retd.)','Leads day-to-day delivery of the corridor. Kargil War veteran with 37 years in the Indian Army; MBA, IIT Kharagpur.','leader-executive-director.jpg?v=5'),
 ('Co-Founder and Managing Partner','Krishna Kumar','Leads partnerships, investment and the alliance.','leader-managing-partner.jpg?v=2')]
leaders=''.join(f'<div class="leader reveal"><div class="ph{" has" if img else ""}">'+(f'<img src="assets/{img}" alt="{n}, {r}" loading="lazy">' if img else lead_ph)+f'</div><h3>{n}</h3><span class="role">{r}</span></div>' for r,n,d,img in LEADERS)
h_leaders=sec('<div class="leaders">'+leaders+'</div>',eyebrow='Leadership',title='Leadership.',link='<a class="more" href="about.html#leadership">More on leadership</a>')
home=head("CADA | Tamil Nadu's Advanced Manufacturing Ecosystem","CADA is an integrated aerospace and drone park and industry alliance at the Karaikudi airstrip in Tamil Nadu.")+'\n<body data-page="index.html">\n'+header('index.html')+'\n<main id="main">\n'+'\n'.join([h_hero,quick,domains,h_about,h_stats,eco,h_spaces,h_members,h_stories,h_help,h_cta])+'\n</main>\n'+footer(None)
open(f'{R}/index.html','w').write(home)

# ================================================================== ABOUT
lead_ph='<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="22" r="12" fill="#8b857a"/><path d="M8 62c0-14 11-24 24-24s24 10 24 24" fill="#8b857a"/></svg>'
ROAD=[('2026','TIDCO MoU signed','CADA and TIDCO sign the MoU for the ecosystem, 25 November 2026.','done'),('2027','Master plan approved','Land, zoning and infrastructure plan finalised.','now'),('2027','Phase 1 groundbreaking','Roads, utilities and the first ready-built units.',''),('2028','First tenants','Phase 1 units and hangars open.',''),('2030','Phase 2','Expansion to the full corridor.','')]
road='<div class="road">'+''.join(f'<div class="rm {c} reveal"><b>{y}</b><h3>{t}</h3><p>{d}</p>{"<span class=\"tg green\">Done</span>" if c=="done" else "<span class=\"tg amber\">In progress</span>" if c=="now" else ""}</div>' for y,t,d,c in ROAD)+'</div>'
about_body='\n'.join([
 hero('An alliance to transform India’s aerospace and drone landscape.','Brought together by experts in aerospace and drone, real estate and finance.','hero-about.jpg','Industrial corridor among trees, seen from above','About'),
 sec('<ul class="ticks"><li>Plan the corridor and its five zones</li><li>Build shared facilities and the test airstrip</li><li>Bring members, suppliers and skills partners together</li></ul><div style="margin-top:44px">'+PILLARS+'</div>',id_='who',eyebrow='Who we are',title='The whole value chain.',lead='CADA is an alliance of industry, research and government building an aerospace and drone corridor in Tamil Nadu. It plans the land, builds the shared infrastructure and brings the partners together, so companies can set up and scale faster.'),
 sec(cards([('eye','Vision','Tamil Nadu as a home for advanced aerospace, drone and autonomous systems, across air, land, sea and space.','','','feature'),('arrow','Mission','Give companies everything they need in one corridor, and grow the skills to match.'),('handshake','How we work','Open to every partner, fair to every tenant, and built to the standards global programmes expect.')],'c3',hov=False),cls='alt',id_='purpose',eyebrow='Purpose',title='Purpose-built for sovereign scale.'),
 sec(members(),id_='members',eyebrow='Our partners',title='Our partners.'),
 sec(road,id_='roadmap',cls='alt',eyebrow='Roadmap',title='Alliance roadmap.',lead='Milestones from charter to full build-out.'),
 sec(f'<div class="leaders">{leaders}</div><div class="gov">'+cards([('people','Board of directors','Further board members to be announced.'),('doc','Advisory council','Industry and academic advisers to be announced.')],'c2',hov=False)+'</div>',id_='leadership',eyebrow='Leadership',title='Leadership.'),
 cta2('Partner with CADA.','Join the alliance as a member, technology partner or research partner.','Become a partner','alliance')])
page('about.html','About CADA | Chettinad Aerospace Development Alliance','Who CADA is: the alliance, its purpose, members, roadmap and leadership.',about_body)

# ================================================================== BUSINESS
why=[('build','Built to specification','Units, clean rooms and hangars designed for precision work.'),('clock','Faster set-up','Ready-built units and single-window help, from enquiry to move-in.'),('share','Shared facilities','Labs, tool rooms and warehousing you don’t have to build yourself.'),
     ('check','Certification support','Help preparing for Indian and international approvals.'),('box','Supply chain on site','Suppliers and integrators in the same corridor.'),('coin','Cost-competitive location','Competitive land and lease rates in Tamil Nadu.')]
FAC=[('flask','NDT and inspection lab','Non-destructive testing for parts and assemblies.',('amber','Phase 1')),('ruler','Metrology and calibration','Precision measurement and calibration services.',('amber','Phase 1')),
     ('check','Test and certification cell','Support for test plans and approvals.',('amber','Phase 1')),('tools','Tool room and prototyping','Shared machines for prototypes and short runs.',('amber','Phase 1')),
     ('flame','Heat treatment and finishing','Common special-process facilities.',('red','Phase 2')),('lock','Secure bonded warehouse','Bonded storage for imported parts and materials.',('red','Phase 2'))]
fac=[(i,t,d,f'<div class="foot"><span class="tg {c}">{l}</span><span class="go">Enquire</span></div>') for i,t,d,(c,l) in FAC]
dev=''.join(story('find-space.html',s[3],s[2],s[4],'dev',False,'View space') for s in [SPACES[0],SPACES[2],SPACES[3],SPACES[5]][:3])
STAGES=[('wing','Fly','Runway access for ground runs, taxi trials and flight testing.'),
 ('check','Trial','Acceptance trials, demonstrations and user trials on the same site.'),
 ('flask','Test','Integrated testing and certification, a Common Facility Centre and telemetry, extending to BVLOS.'),
 ('cap','Train','An advanced training platform (AMTA) for aerospace, unmanned systems and MRO.'),
 ('shield','Certify','Certification-support infrastructure on site, with TIDCO facilitating approvals.'),
 ('build','Manufacture','Manufacturing, assembly and system integration, from avionics to propulsion.'),
 ('wrench','Maintain','MRO, hangars and final assembly and integration.')]
stages_cards=cards([(i,t,d) for i,t,d in STAGES],hov=False)
bus_body='\n'.join([
 hero('Everything your company needs to grow, in one place.','Space, shared facilities, testing and support, from your first unit to full-scale production.','hero-business.jpg','Dense industrial park with hills behind','Business',f'<a class="btn light" href="contact.html" data-enquire data-type="invest">Enquire now</a><a class="btn line-light" href="assets/cada-brochure.pdf" download>{svg(IC["dl"],"ico")} Download brochure</a>'),
 sec(cards(why,'c3',hov=False),id_='why',eyebrow='Why CADA',title='Why aerospace and drone companies choose CADA.'),
 sec(stages_cards,id_='stages',cls='alt',eyebrow='One site, every stage',title='From a drawing to an inducted capability, on one site.',lead='The seven stages that stand between an unmanned system and a fielded capability.'),
 sec(cards([(ic,t,d,f'<div class="foot"><span>Typical space: <b>{sp}</b></span></div>') for ic,t,d,sp in SECTORS]),id_='sectors',cls='alt',eyebrow='Sectors',title='Sectors we serve.'),
 sec(cards(fac,'c3'),id_='facilities',eyebrow='Shared facilities',title='Shared facilities and services.',lead='Built once, used by every tenant.'),
 sec(media('airstrip.jpg','Runway through open country','''<div class="eyebrow">Test and certify</div><h2>Test, prove, certify.</h2><p class="lead">Under the TIDCO MoU, the corridor is planned around an integrated testing, trials and certification architecture, with a Common Facility Centre, telemetry and validation, extending to BVLOS where the authorities permit.</p><a class="btn" href="contact.html" data-enquire data-type="invest">Plan a test campaign</a>'''),id_='testing'),
 '<section class="sec alt" style="padding:56px 0"><div class="wrap" style="display:flex;justify-content:space-between;align-items:center;gap:24px;flex-wrap:wrap"><div><div class="eyebrow">Now open</div><h2 style="font-size:clamp(24px,2.6vw,34px)">Expressions of interest for Phase 1.</h2><p style="color:var(--grey);margin-top:6px">Lock in early access to Phase 1 units, hangars and land.</p></div><div class="btns" style="margin:0"><a class="btn" href="contact.html" data-enquire data-type="invest">Express interest</a><a class="btn ghost" href="find-space.html">View spaces</a></div></div></section>',
 sec(cards([('handshake','Investment facilitation','A single point of contact for approvals, land and utilities.'),('doc','Policy support','Guidance on state and central policies.'),('coin','Early-tenant benefits','Preferential rates and terms for Phase 1 tenants.','','','feature')],'c3',hov=False),id_='incentives',eyebrow='Support',title='Support and incentives.'),
 cta2('Planning a facility?','Our team can walk you through space, incentives and timelines.')])
page('business.html','Business | CADA','Why CADA: sectors, shared facilities, testing and incentives.',bus_body)

# ================================================================== SPACES
chips=''.join(f'<button type="button" data-f="{k}" class="{"on" if k=="all" else ""}" aria-pressed="{"true" if k=="all" else "false"}">{t}</button>' for k,t in CATS)
summary='<div class="cards" style="margin-bottom:0">'+''.join(f'<div class="card reveal" style="padding:22px 24px"><b style="font:700 28px Archivo,sans-serif;color:var(--navy)">{a}</b><p style="margin-top:4px">{b}</p></div>' for a,b in [('200 acres','Planned corridor'),('6 typologies','From units to land'),('8 weeks','Plug-and-play move-in'),('ISO 7','Clean-room bays')])+'</div>'
zones='<ul class="zones">'+''.join(f'<li data-z="{z}" tabindex="0"><i style="background:{c}"></i><div><b>Zone {z} · {t}</b><span>{d}</span></div></li>' for z,c,t,d in ZONES)+'</ul>'
SPEC_COLS=['Ready-built unit','Clean-room bay','MRO hangar','Office and R&D','Land parcel']
SPEC=[('Size range',['5,000 to 25,000 sq ft','3,000 to 10,000 sq ft','20,000 to 60,000 sq ft','2,000 to 8,000 sq ft','2 to 50 acres']),
      ('Clear height',['10 m','6 m','18 m','4 m','As designed']),('Floor loading',['5 t/m²','3 t/m²','10 t/m²','0.5 t/m²','As designed']),
      ('Power',['500 kVA','750 kVA','1,000 kVA','150 kVA','Up to 5 MVA']),('Crane',['10 t EOT ready','None','20 t EOT','None','As designed']),
      ('Environment','Ambient,ISO 7 clean room,Ambient,Air-conditioned,—'.split(',')),('Airstrip access',['Road','Road','Direct','Road','Direct (Zone C)']),
      ('Lease term',['3 to 15 years','3 to 15 years','5 to 20 years','1 to 10 years','Up to 30 years'])]
table='<div class="tblwrap reveal"><table class="spec"><thead><tr><th scope="col">Specification</th>'+''.join(f'<th scope="col">{c}</th>' for c in SPEC_COLS)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r}</th>'+''.join(f'<td>{v}</td>' for v in vals)+'</tr>' for r,vals in SPEC)+'</tbody></table></div>'
PROC=[('Enquire','Tell us your space, power and timeline needs.','Week 1'),('Site visit','Tour the corridor and shortlisted spaces.','Week 2 to 3'),('Proposal','Receive a tailored offer and layout.','Week 4'),('Agreement','Sign the lease or allotment.','Week 6'),('Move in','Fit out and start operations.','From week 8')]
proc='<ol class="process">'+''.join(f'<li class="reveal"><h3>{t}</h3><p>{d}</p><small>{w}</small></li>' for t,d,w in PROC)+'</ol>'
SFAQ=[('How long does it take to move into a ready-built unit?','Typically about eight weeks from enquiry for plug-and-play units, depending on fit-out.'),
      ('Can I get a custom building on a land parcel?','Yes. Land parcels can be developed to your design, with CADA supporting approvals and utilities.'),
      ('Which spaces have direct airstrip access?','Hangars and land in Zone C sit beside the airstrip. Other zones connect by internal road.'),
      ('Are the clean-room bays certified?','Clean-room bays are designed to ISO 7. Validation reports are shared during the proposal stage.'),
      ('Do you offer short-term or flexible space?','Innovation Centre offices and some units will be offered on shorter terms. Send an enquiry to ask.')]
sp_body='\n'.join([
 hero('Find the right space for your startup.','Six types of space across five zones, from precision units to serviced land.','hero-find-space.jpg','Modern industrial building complex from above','Spaces and land'),
 sec(summary,cls='',id_='summary'),
 sec(f'<div class="listbar"><div class="chips-f" data-filter-group="#list-grid" role="group" aria-label="Filter spaces">{chips}</div><span data-filter-count aria-live="polite"></span></div><div class="listings" id="list-grid">'+''.join(listing(s,i) for i,s in enumerate(SPACES))+'</div>',id_='listings',cls='alt',eyebrow='In development',title='Spaces in development.',lead='Filter by type. Every listing can be enquired about directly.'),
 sec(f'<div class="plan"><div class="map reveal" id="planmap">{plan_svg()}</div>{zones}</div>',id_='plan',eyebrow='Master plan',title='Campus zoning and master plan.',lead='Five zones around the airstrip, each for a different part of the value chain.'), sec(proc,id_='process',eyebrow='Process',title='How to secure space at CADA.',link='<a class="btn" href="contact.html" data-enquire data-type="invest">Book a site visit</a>'),
 sec(faq(SFAQ),id_='faq',cls='alt',eyebrow='Questions',title='Frequently asked questions.'),
 cta2('Want a closer look at the plans?','Book a site visit or request detailed floor plans and specifications.')])
page('find-space.html','Spaces and land | CADA','Units, clean rooms, hangars and land at CADA, with the master plan and specifications.',sp_body)

# ================================================================== CONNECTIVITY
con_cards=[('rail','Karaikudi Junction','About 14 km. The nearest major railway station, on the line to Tiruchirappalli and Chennai.'),('plane','Tiruchirappalli International Airport','About 85 km by road. International connections.'),
           ('plane','Madurai Airport','About 105 km by road. Domestic and international flights.'),('ship','V.O. Chidambaranar Port, Thoothukudi','About 215 km by road. Container and bulk cargo.'),
           ('road','State and national highways','Road links to Madurai, Tiruchirappalli and the coast.'),('wifi','Digital','Fibre and 5G-ready infrastructure across the corridor.')]
util=[('bolt','Power','Dedicated substation with redundant feeds.'),('drop','Water','Assured supply with treatment and reuse.'),('wifi','Fibre','Fibre to every plot and building.'),('box','Logistics','Bonded warehousing and freight services on site.')]
con_body='\n'.join([
 hero('Connected to the world’s supply chains.','Airports, rail, port and digital links to the corridor.','hero-connectivity.jpg','Logistics park beside a highway','Connectivity'),
 sec(f'<div class="visit"><div>{cards(con_cards,"c2",hov=False)}</div><div class="map2 reveal">{gmap_embed()}</div></div>',eyebrow='Getting here',title='How the corridor connects.',lead='Distances are approximate.'),
 sec(cards(util,hov=False),cls='alt',eyebrow='Utilities',title='Infrastructure inside the corridor.'),
 cta2('Questions about logistics?','Talk to us about freight, utilities and getting your team here.')])
page('connectivity.html','Connectivity | CADA','Airports, rail, port, road and digital links to the CADA corridor.',con_body)

# ================================================================== SUSTAINABILITY
sus_stats='<div class="stats5 s4 reveal">'+''.join(f'<div class="stat5"><b data-count="{n}" data-suf="{s}">{n}{s}</b><i>{l}</i><span>{d}</span></div>' for n,s,l,d in [('40','%','Renewable power','Share of corridor power from solar and other renewables'),('100','%','Water reuse','Treated water reused across the corridor'),('30','%','Green cover','Share of the corridor kept green'),('0','','Liquid discharge','Zero liquid discharge from common facilities')])+'</div>'
sus_body='\n'.join([
 hero('A corridor planned to be green from the start.','Clean power, water reuse and green cover, built into the master plan.','hero-sustainability.jpg','Industrial buildings with solar panels on the roofs','Sustainability'),
 sec(sus_stats,eyebrow='Targets',title='Sustainability targets.'),
 sec(cards([('sun','Clean energy','Rooftop solar and renewable power purchase.'),('drop','Water','Rainwater harvesting, treatment and reuse.'),('leaf','Green buildings','Energy-efficient, green-rated buildings.'),('tree','Green cover','Parks, buffers and planting across the corridor.'),('recycle','Circular materials','Shared recycling and waste recovery.'),('bolt','EV-ready','Charging for vehicles and electric ground equipment.')],'c3',hov=False),cls='alt',eyebrow='How',title='How the corridor stays green.'),
 cta2('Have a sustainability solution?','Partner with CADA on clean energy, water or materials.')])
page('sustainability.html','Sustainability | CADA','How the CADA corridor plans to be green: energy, water and green cover.',sus_body)

# ================================================================== TALENT
tal_stats='<div class="stats5 s3 reveal">'+''.join(f'<div class="stat5"><b data-count="{n}" data-suf="{s}">{int(n):,}{s}</b><i>{l}</i><span>{d}</span></div>' for n,s,l,d in [('40000','','Jobs','Direct and indirect, targeted at full build-out'),('12','','Training partners','Targeted universities, colleges and institutes'),('1','','Skills centre','On campus, designed with industry')])+'</div>'
tal_body='\n'.join([
 hero('Talent from Tamil Nadu’s engineering heartland.','Skills, training and careers for the people who will build the corridor.','hero-talent.jpg','Engineer working at a test bench in a lab','Talent'),
 sec(tal_stats,eyebrow='Talent at a glance',title='Building the workforce.'),
 sec(cards([('cap','University partnerships','Joint programmes and research with universities.'),('tools','Technician training','Industry-designed courses in machining, composites and assembly.'),('drone','Advanced training platform (AMTA)','Training for aerospace, unmanned systems and MRO, against DGCA, EASA and other standards.'),('brief','Internships and placements','Pathways into alliance member companies.')],hov=False),cls='alt',eyebrow='Programmes',title='Skills programmes.'),
 sec(media('b-research.jpg','Scientist at a microscope','''<div class="eyebrow">Careers</div><h2>Build your career at the corridor.</h2><p class="lead">Jobs across manufacturing, engineering, testing and operations, with alliance member companies in the corridor.</p><a class="btn" href="contact.html" data-enquire data-type="general">Register your interest</a>''')),
 cta2('Want to partner on skills?','Universities, colleges and training providers: work with CADA.')])
page('talent.html','Talent | CADA','Skills, training and careers in the CADA corridor.',tal_body)

# ================================================================== COMMUNITY
EVENTS=[('Mar 2027','Supplier meet','Meet the anchor tenants and their supply-chain needs.'),('Jun 2027','Drone industry day','Demonstrations and talks at the airstrip.'),('Sep 2027','Skills fair','Courses, internships and jobs with alliance members.')]
ev='<div class="cards c3">'+''.join(f'<div class="card reveal"><span class="tg">{d}</span><h3 style="margin-top:16px">{t}</h3><p>{x}</p><div class="foot"><span>Kanadukathan</span><a class="go" href="contact.html" data-enquire data-type="general">Register interest</a></div></div>' for d,t,x in EVENTS)+'</div>'
com_body='\n'.join([
 hero('Rooted in Karaikudi, built for tomorrow.','A corridor that works for the people who work in it, and for the towns around it.','hero-community.jpg','Audience at an industry event','Community'),
 sec(ev,eyebrow='Events',title='Upcoming events.'),
 sec(cards([('people','Local hiring','Priority for local people in jobs and training.'),('tree','Spaces for people','Parks, canteens and places to meet.'),('handshake','Supplier development','Helping local firms join the corridor’s supply chain.'),('cal','Open days','Regular open days for families and schools.')],hov=False),cls='alt',eyebrow='Commitments',title='Our commitments to the community.'),
 cta2('Want to get involved?','Host an event, run a programme or partner with CADA locally.')])
page('community.html','Community | CADA','Events, local hiring and community programmes at CADA.',com_body)

# ================================================================== NEWS
ANN=[('#','CADA announcement','Phase 1 aerospace and drone units open for expressions of interest.','sp-precision-a1.jpg','announce'),
     ('#','CADA announcement','Alliance charter signed by founding partners.','hero-about.jpg','announce')]
featured=f'<a class="story reveal" href="business.html#stages" style="display:grid;grid-template-columns:1.3fr 1fr" data-cat="announce"><div class="si" style="aspect-ratio:auto;min-height:320px"><img src="assets/airstrip.jpg" alt="" loading="lazy"></div><div class="sb" style="padding:40px"><small>Featured · 25 November 2026</small><h3 style="font-size:clamp(24px,2.6vw,34px)">CADA and TIDCO sign an MoU to develop the Karaikudi ecosystem.</h3><p style="color:var(--grey)">Signed at the Vettri Tamil Nadu Investment and Conversion Conclave, the MoU gives the corridor runway access, regulatory facilitation and an integrated testing and certification architecture.</p><span class="go" style="margin-top:24px">What this enables →</span></div></a>'
grid=''.join(story(*n) for n in NEWS_REAL)+story('index.html#domains','Story','Air, land, sea and space: the four domains the corridor is built for.','space.jpg','stories',False,'Read the story')+story('assets/cada-brochure.pdf','Resource · PDF','CADA overview brochure.','hero.jpg','resources',False,'Download')+story('talent.html','Story','How the corridor will train its workforce.','hero-talent.jpg','stories',False,'Read the story')
ncats=[('all','All'),('news','In the news'),('announce','Announcements'),('stories','Stories'),('resources','Resources')]
nchips='<div class="chips-f" data-filter-group="#news-grid" role="group" aria-label="Filter">'+''.join(f'<button type="button" data-f="{k}" class="{"on" if k=="all" else ""}" aria-pressed="{"true" if k=="all" else "false"}">{t}</button>' for k,t in ncats)+'</div>'
news_body='\n'.join([
 hero('Stories and news.','Announcements, coverage and stories from the corridor.','hero-news.jpg','Team meeting in a modern office','News and stories'),
 sec(featured+'<div style="height:40px"></div>'+nchips+f'<div class="stories" id="news-grid">{grid}</div>'),
 cta2('Media enquiry?','Get in touch for interviews, images and press kits.','Contact us',href='contact.html',secondary=False)])
page('news.html','News and stories | CADA','Announcements, coverage and stories from CADA.',news_body)

# ================================================================== CONTACT
DESKS=[('#2D517F','Desk 01','Investment and leasing','Space, land, hangars and incentives.',['invest@cada.example','+91 XXXXX XXXXX'],'invest','Enquire now'),
       ('#147A72','Desk 02','Alliance and partnerships','Membership, technology and research partners.',['alliance@cada.example'],'alliance','Contact the alliance team'),
       ('#AA382E','Desk 03','General enquiries','Anything else about CADA.',['info@cada.example','+91 XXXXX XXXXX'],'general','Send a message'),
       ('#b97c14','Desk 04','Media and communications','Press, interviews and images.',['media@cada.example'],'general','Contact media'),
       ('#6b7680','Desk 05','Site visits and tours','Visit the corridor and the airstrip.',['visits@cada.example'],'invest','Schedule a visit')]
desks='<div class="desks">'+''.join(f'<div class="desk reveal" style="--c:{c}"><small>{n}</small><h3>{t}</h3><p>{d}</p><ul>'+''.join(f'<li><b>{x}</b></li>' for x in li)+f'</ul><button class="go" type="button" data-enquire data-type="{ty}">{b} →</button></div>' for c,n,t,d,li,ty,b in DESKS)+f'<div class="desk reveal" style="--c:var(--navy);background:var(--ivory)"><small>Already enquired?</small><h3>Track an enquiry</h3><p>See the status of an enquiry using its reference number.</p><a class="go" href="track.html" style="margin-top:auto">Track now →</a></div></div>'
CFAQ=[('How quickly will I hear back?','Our team responds to every enquiry within 2 business days.'),
      ('Can I visit the corridor?','Yes. Send an enquiry to book a guided visit of the corridor and the airstrip.'),
      ('Do you sign NDAs before sharing details?','Yes. NDAs can be signed before detailed technical or commercial information is shared.'),
      ('Which airport should international visitors use?','Tiruchirappalli International Airport and Madurai Airport are the closest, each about 85 to 100 km away.')]
gmaps='https://www.google.com/maps/search/?api=1&query=Chettinad+Airport+Kanadukathan'
visit=f'''<div class="visit"><div><div class="addr reveal"><h3>Email</h3><p><a href="mailto:info@cada-india.com">info@cada-india.com</a></p></div><div class="addr reveal"><h3>Corridor site office</h3><p>Karaikudi airstrip, Kanadukathan<br>Sivaganga district, Tamil Nadu</p><ul class="dist"><li><span>Madurai Airport</span><b>about 105 km</b></li><li><span>Tiruchirappalli International Airport</span><b>about 85 km</b></li><li><span>Karaikudi Junction</span><b>about 14 km</b></li></ul><a class="more" href="{gmaps}" target="_blank" rel="noopener">Open in Google Maps</a></div></div><div class="map2 reveal">{gmap_embed()}</div></div>'''
con_body='\n'.join([
 hero('Let’s build together.','Whether you’re exploring a facility, a partnership or have a general question, send us a note and we’ll get back to you.','hero-invest.jpg','Rows of industrial buildings under a misty sky','Contact'),
 sec(f'<div class="inline-form reveal">{enq_form("contact-form")}</div>',id_='form',cls='alt',eyebrow='Get in touch',title='Send an enquiry.',lead='Any organisation can reach us. Share your requirement, attach your details, or both, and our team will get back to you within 2 business days.'),
 sec(visit,id_='visit',eyebrow='Visit',title='Visit us.'),
 sec(faq(CFAQ),cls='alt',eyebrow='Questions',title='Frequently asked questions.'),
 cta2('Reserve a briefing slot.','Our team can walk you through the corridor, the spaces and the timelines.')])
page('contact.html','Contact | CADA','Contact CADA: enquiry form, email and address.',con_body)

# ================================================================== THANK YOU
ty_body=f'''<section class="ty"><div class="wrap" id="thanks" hidden>
 <div class="mark">{svg('<path d="M5 12.5l4.5 4.5L19 7.5"/>')}</div>
 <div class="eyebrow" style="justify-content:center">Enquiry received</div>
 <h1>Thank you, <span data-fill="first"></span>.</h1>
 <p class="lead">Your enquiry has been sent to the Chettinad Aerospace Development Alliance. Our team will review your requirement and contact you by <b data-fill="due"></b>.</p>
 <div class="refbox">
  <dl class="kv"><div><dt>Enquiry type</dt><dd data-fill="typeLabel"></dd></div><div data-if="orgtype"><dt>Organisation type</dt><dd data-fill="orgtype"></dd></div><div data-if="space"><dt>Space</dt><dd data-fill="space"></dd></div><div><dt>Organisation</dt><dd data-fill="company"></dd></div><div data-if="file"><dt>Attached</dt><dd data-fill="file"></dd></div><div><dt>Submitted</dt><dd data-fill="at"></dd></div></dl>
 </div>
</div></section>
{sec(cards([("dl","Download the brochure","The corridor, spaces and incentives in one PDF.",'<div class="foot"><span class="go">Download (PDF)</span></div>',"assets/cada-brochure.pdf"),("news","Read our stories","News and announcements from the corridor.",'<div class="foot"><span class="go">Stories and news →</span></div>',"news.html"),("pin","Explore spaces and land","Units, hangars and land parcels at the corridor.",'<div class="foot"><span class="go">See spaces →</span></div>',"find-space.html")],"c3"),eyebrow="What next",title="While you wait.")}
<section class="sec alt" style="padding:50px 0"><div class="wrap" style="display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;align-items:center"><p style="font:600 18px Archivo,sans-serif;color:var(--navy)">Need help sooner? Email info@cada-india.com and we’ll get back to you.</p><div class="btns" style="margin:0"><a class="btn ghost" href="find-space.html">Back to spaces</a><a class="btn" href="index.html">Home</a></div></div></section>'''
page('thank-you.html','Enquiry received | CADA','Your CADA enquiry has been received.',ty_body)

# ================================================================== PRIVACY
_pp='font-size:20px;color:var(--navy);margin:34px 0 10px'
privacy_body=f'''{hero('Privacy policy.','How the Chettinad Aerospace Development Alliance collects, uses and protects the information you share with us.','hero-invest.jpg','Industrial buildings under a misty sky','Privacy')}
<section class="sec"><div class="wrap narrow" style="max-width:820px">
 <p style="color:var(--grey)">Last updated 25 December 2026.</p>
 <p>This policy explains how the Chettinad Aerospace Development Alliance (“CADA”, “we”) handles the personal information you share through this website, mainly through our enquiry form. By sending an enquiry, you agree to the use of your information as set out below.</p>
 <h2 style="{_pp}">What we collect</h2>
 <p>When you send an enquiry, we collect the details you provide: your name, work email, mobile number, organisation, designation, the nature of your requirement, and any file you choose to attach. We also record the date and type of your enquiry.</p>
 <h2 style="{_pp}">How we use it</h2>
 <p>We use your information only to respond to your enquiry and to follow up with you about the facilities, partnership or information you asked about. We do not use it for unrelated marketing, and we do not sell or rent it to anyone.</p>
 <h2 style="{_pp}">How it is stored and who sees it</h2>
 <p>Enquiries are recorded securely and made available to the CADA team and the facilitation partner handling your request. Attachments are recorded by name. Access is limited to the people who need it to respond to you.</p>
 <h2 style="{_pp}">Sharing</h2>
 <p>We share your details only with people within CADA and its alliance and government partners who need them to respond to your enquiry, and only for that purpose. We do not sell or rent your information or use it for advertising.</p>
 <h2 style="{_pp}">Cookies</h2>
 <p>This website does not use advertising or tracking cookies. If you choose “save draft” on the enquiry form, a copy of your draft is stored on your own device only, so you can finish later; it is not sent to us until you submit.</p>
 <h2 style="{_pp}">Keeping and deleting your information</h2>
 <p>We keep enquiry records for as long as we need them to respond to you and to maintain our records. You can ask us to tell you what information we hold about you, to correct it, or to delete it, by emailing <a href="mailto:info@cada-india.com">info@cada-india.com</a>. We will act on reasonable requests.</p>
 <h2 style="{_pp}">Contact</h2>
 <p>For any question about this policy or your information, write to <a href="mailto:info@cada-india.com">info@cada-india.com</a>.</p>
 <h2 style="{_pp}">Changes to this policy</h2>
 <p>We may update this policy from time to time. The date at the top shows when it was last changed.</p>
</div></section>'''
page('privacy.html','Privacy policy | CADA','How CADA collects, uses and protects the information you share through this website.',privacy_body)

# ================================================================== 404
nf_body=f'''<section class="sec" style="padding-top:90px;text-align:center"><div class="wrap narrow" style="max-width:640px">
 <div class="eyebrow" style="justify-content:center">Page not found</div>
 <h1 style="font-size:clamp(40px,6vw,72px);color:var(--navy)">404</h1>
 <p class="lead" style="margin:14px 0 28px">The page you were looking for isn’t here. It may have moved, or the link may be wrong.</p>
 <div class="btns" style="justify-content:center"><a class="btn" href="index.html">Back to home</a><a class="btn ghost" href="contact.html">Contact us</a></div>
</div></section>'''
page('404.html','Page not found | CADA','The page you were looking for could not be found.',nf_body)

# ================================================================== redirects for old pages
for old,new in [('invest.html','business.html#incentives'),('test-certify.html','business.html#testing')]:
    open(f'{R}/{old}','w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved | CADA</title><meta http-equiv="refresh" content="0; url={new}"><link rel="canonical" href="{new}"></head><body><p>This page has moved to <a href="{new}">{new}</a>.</p></body></html>\n')

# ================================================================== sitemap + robots
_pages=['index.html','about.html','business.html','find-space.html','connectivity.html','sustainability.html','talent.html','community.html','news.html','contact.html','privacy.html']
_urls=''.join(f'<url><loc>{SITE}/{"" if p=="index.html" else p}</loc><lastmod>2026-12-25</lastmod></url>' for p in _pages)
open(f'{R}/sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{_urls}</urlset>\n')
open(f'{R}/robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
print('built v3')
