#!/usr/bin/env python3
"""Export the static CADA site content (src/build.py) into wordpress/cada/data/content.json.

Runs src/build.py in a sandbox (output redirected to a temp dir, nothing in the repo is
touched) with its HTML helpers swapped for recorders, so every string comes straight from
the static build. Re-run after changing src/build.py, then rebuild the theme zip.
"""
import re, os, json, sys, tempfile, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = (ROOT / 'src' / 'build.py').read_text()
TMP = tempfile.mkdtemp()
SRC = SRC.replace("R='/home/claude/cada-website'", f"R={TMP!r}")
# build.py reads its inputs from /home/claude/pdfwork; fall back to src/ copies when absent
if not os.path.exists('/home/claude/pdfwork/index.single.html'):
    SRC = (SRC.replace("'/home/claude/pdfwork/index.single.html'", repr(str(ROOT/'src'/'index.single.html')))
              .replace("'/home/claude/pdfwork/build_site.py'", repr(str(ROOT/'src'/'build_site.py')))
              .replace("V='/home/claude/pdfwork/v3'", f"V={str(ROOT/'src')!r}"))
MARK = '# ================================================================== HOME'
part1, part2 = SRC.split(MARK, 1)
ns = {}
exec(compile(part1, 'build.py[1]', 'exec'), ns)

IC = ns['IC']; REV = {v: k for k, v in IC.items()}
T0, T1, M0, M1 = '\x01', '\x02', '\x03', '\x04'
def tok(d): return T0 + json.dumps(d) + T1
card_sets = {}; faq_groups = {}; pages = {}
SET_NAMES = {'Built to specification': 'why', 'Fly': 'stages', 'Aerostructures and components': 'sectors',
             'NDT and inspection lab': 'facilities', 'Investment facilitation': 'incentives', 'Vision': 'purpose',
             'Board of directors': 'governance', 'Karaikudi Junction': 'connectivity', 'Power': 'utilities',
             'Clean energy': 'sustainability', 'University partnerships': 'skills', 'Local hiring': 'community',
             'Download the brochure': 'thanks-next'}

def r_svg(p, cls=''):
    name = REV.get(p, 'tick')
    return f'[cada_icon name="{name}"' + (f' class="{cls}"' if cls else '') + ']'
def r_cards(items, cols='', hov=True):
    name = SET_NAMES[items[0][1]]
    out = []
    for it in items:
        icon, t, d = it[:3]; extra = it[3] if len(it) > 3 else ''; href = it[4] if len(it) > 4 else ''; cls = it[5] if len(it) > 5 else ''
        c = {'set': name, 'title': t, 'text': d, 'icon': icon, 'href': href, 'feature': 1 if cls == 'feature' else 0}
        m = re.search(r'<span class="tg (\w+)">(.*?)</span>', extra)
        if m: c['tagc'], c['tag'] = m.group(1), m.group(2)
        m = re.search(r'<span class="go">(.*?)</span>', extra)
        if m: c['go'] = m.group(1)
        m = re.search(r'<span>(Typical space: <b>.*?</b>)</span>', extra)
        if m: c['foot'] = m.group(1)
        out.append(c)
    card_sets[name] = out
    return f'[cada_cards set="{name}"' + (f' cols="{cols}"' if cols else '') + ('' if hov else ' hover="0"') + ']'
def r_hero(title, lead, img, alt, crumb, btns=''):
    return tok({'layout': 'hero', 'title': title, 'lead': lead, 'image': img, 'alt': alt, 'crumb': crumb, 'cls': 'page',
                'body': f'<div class="btns">{btns}</div>' if btns else ''})
def r_sec(body, id_=None, cls='', eyebrow='', title='', lead='', link=''):
    return tok({'layout': 'section', 'body': body, 'id': id_ or '', 'cls': cls, 'eyebrow': eyebrow, 'title': title, 'lead': lead, 'link': link})
def r_media(img, alt, body, flip=False, badge=''):
    return M0 + json.dumps({'image': img, 'alt': alt, 'body': body, 'flip': 1 if flip else 0, 'badge': badge}) + M1
def r_cta2(title, sub, label='Enquire now', typ='', href='', secondary=True):
    return tok({'layout': 'cta', 'title': title, 'lead': sub, 'link_text': label, 'etype': typ, 'link_url': href, 'brochure': 1 if secondary else 0})
def r_faq(items):
    g = 'spaces' if 'ready-built' in items[0][0] else 'contact'
    faq_groups[g] = items
    return f'[cada_faq group="{g}"]'
def r_members(n=12, filters=True):
    return '[cada_partners' + (f' limit="{n}"' if n != 12 else '') + ('' if filters else ' filters="0"') + ']'
def r_page(fname, title, desc, body, dark_hero=True):
    pages[fname] = {'title': title, 'desc': desc, 'body': body}

ns['plan_svg_orig'] = ns['plan_svg']
FORM_HTML = ns['enq_form']('CADAFID')
SEARCH_IDX = ns['SEARCH_IDX']
ns.update(svg=r_svg, cards=r_cards, hero=r_hero, sec=r_sec, media=r_media, cta2=r_cta2, faq=r_faq, members=r_members, page=r_page,
          stats5=lambda dark=False: '[cada_stats group="home"]', plan_svg=lambda: '[cada_plan_svg]', gmap_embed=lambda: '[cada_map]',
          enq_form=lambda fid: f'[cada_enquiry_form id="{fid}"]', story=lambda *a, **k: '', listing=lambda s, i: '')
exec(compile(part2, 'build.py[2]', 'exec'), ns)

# ------------------------------------------------------------------ helpers
SLUGS = {'index.html': '', 'about.html': 'about', 'business.html': 'business', 'find-space.html': 'find-space', 'connectivity.html': 'connectivity',
         'sustainability.html': 'sustainability', 'talent.html': 'talent', 'community.html': 'community', 'news.html': 'news',
         'contact.html': 'contact', 'thank-you.html': 'thank-you', 'track.html': 'track'}
def fix(s):
    """Rewrite static links/assets to WordPress placeholders."""
    if not isinstance(s, str): return s
    def link(m):
        f, frag = m.group(2) + '.html', m.group(3) or ''
        if f not in SLUGS: return m.group(0)
        slug = SLUGS[f]
        return m.group(1) + ('/' + slug + '/' if slug else '/') + frag + '"'
    s = re.sub(r'(href=")([a-z-]+)\.html(#[^"]*)?"', link, s)
    s = s.replace('assets/cada-brochure.pdf', '#brochure')
    s = re.sub(r'(?:src=")assets/([^"?]+)(?:\?v=\d+)?"', r'src="{{asset:\1}}"', s)
    s = s.replace('<a href="mailto:info@cada-india.com">info@cada-india.com</a>', '[cada_email link="1"]').replace('info@cada-india.com', '[cada_email]')
    return s
def fixurl(u):
    if not u or u.startswith(('http', '#', '/')): return u
    return fix(f'href="{u}"')[6:-1]
def deep(o):
    if isinstance(o, dict): return {k: (fixurl(v) if k in ('href', 'link_url', 'url') else deep(v)) for k, v in o.items()}
    if isinstance(o, list): return [deep(v) for v in o]
    return fix(o)
def img(name): return re.sub(r'\?v=\d+$', '', name)
def split_link(html):
    """sec() head link -> (text, url, style)."""
    if not html: return '', '', ''
    m = re.search(r'<a class="(\w+)" href="([^"]*)"([^>]*)>(.*?)</a>', html)
    cls, url, rest, text = m.groups()
    style = 'more' if cls == 'more' else 'btn'
    et = re.search(r'data-type="(\w+)"', rest)
    if 'data-enquire' in rest: style = 'enquire-' + (et.group(1) if et else 'invest')
    return text, url, style

sections = []
def add(page, sec):
    sec = dict(sec); sec['page'] = SLUGS[page] or 'home'; sec['order'] = (len([s for s in sections if s['page'] == sec['page']]) + 1) * 10
    if 'link' in sec:
        sec['link_text'], sec['link_url'], sec['link_style'] = split_link(sec.pop('link'))
    b = sec.get('body', '')
    m = re.fullmatch(re.escape(M0) + r'(.*)' + re.escape(M1), b, re.S)
    if m:
        md = json.loads(m.group(1)); sec.update(layout='media', image=md['image'], alt=md['alt'], flip=md['flip'], body=md['body'])
        bm = re.search(r'<div class="badge"><b>(.*?)</b><span>(.*?)</span></div>', md['badge'])
        if bm: sec['badge_big'], sec['badge_small'] = bm.groups()
    if 'image' in sec: sec['image'] = img(sec['image'])
    sections.append(sec)

TOK_RE = re.compile(re.escape(T0) + r'(.*?)' + re.escape(T1), re.S)
def parse_body(page, body, overrides=None):
    pos = 0
    for m in TOK_RE.finditer(body):
        raw = body[pos:m.start()].strip()
        if raw: add(page, {'layout': 'bare', 'body': raw})
        d = json.loads(m.group(1))
        if isinstance(d.get('body'), str): d['body'] = d['body'].replace(ns['PILLARS'], '[cada_pillars]')
        key = d.get('id') or d.get('title')
        if overrides and key in overrides: d['body'] = overrides[key]
        add(page, d); pos = m.end()
    raw = body[pos:].strip()
    if raw: add(page, {'layout': 'bare', 'body': raw})

# ------------------------------------------------------------------ HOME (assembled by hand in build.py)
h = ns
m = re.search(r'<img class="bg" src="assets/([^"]+)" alt="([^"]*)">.*?<h1>(.*?)</h1>\s*<p>(.*?)</p>\s*<div class="btns">(.*?)</div>', h['h_hero'], re.S)
add('index.html', {'layout': 'hero', 'cls': '', 'crumb': '', 'image': m.group(1), 'alt': m.group(2), 'title': m.group(3), 'lead': m.group(4), 'body': f'<div class="btns">{m.group(5)}</div>'})
quick = []
for qm in re.finditer(r'<a class="q q\d" href="([^"]+)"><span class="qi">\[cada_icon name="(\w+)"\]</span><span class="qt"><b>(.*?)</b><span>(.*?)</span></span>', h['quick']):
    quick.append({'set': 'quick', 'href': qm.group(1), 'icon': qm.group(2), 'title': qm.group(3), 'text': qm.group(4)})
card_sets['quick'] = quick
add('index.html', {'layout': 'bare', 'body': '[cada_quick]', 'name': 'Quick links'})
dm = h['domains']
doms = []
for d in re.finditer(r'<div class="d( space)? reveal">\s*<img class="scene" ([^>]*)>\s*<div class="num">\d+</div>\s*<h3>(.*?)</h3><p>(.*?)</p>', dm, re.S):
    attrs = d.group(2)
    doms.append({'set': 'domains', 'title': d.group(3), 'text': d.group(4), 'cls': 'space' if d.group(1) else '',
                 'image': re.search(r'src="assets/([^"]+)"', attrs).group(1), 'alt': re.search(r'alt="([^"]*)"', attrs).group(1),
                 'imgpos': (re.search(r'object-position:([^"]+)"', attrs) or [None, ''])[1]})
card_sets['domains'] = doms
add('index.html', {'layout': 'domains', 'id': 'domains', 'title': re.search(r'<h2 class="reveal">(.*?)</h2>', dm).group(1),
                   'body': '<p class="note">' + re.search(r'<p class="note">(.*?)</p>', dm).group(1) + '</p>'})
ab = h['h_about']
card_sets['connect'] = [{'set': 'connect', 'icon': c.group(1), 'title': c.group(2)} for c in re.finditer(r'<span class="ci2">\[cada_icon name="(\w+)"\]</span><b>(.*?)</b>', ab)]
m = re.search(r'<h2>(.*?)</h2><p>(.*?)</p>', ab)
add('index.html', {'layout': 'connect', 'id': 'about', 'image': re.search(r'c2-bg" src="assets/([^"]+)"', ab).group(1), 'alt': '', 'title': m.group(1), 'lead': m.group(2),
                   'body': re.search(r'<div class="c2-foot reveal">(.*?)</div>', ab).group(1)})
parse_body('index.html', h['h_stats'])
eco = h['eco']
imgs = re.findall(r'<img src="assets/([^"]+)"', eco)
rows = re.findall(r'<span class="rt">(.*?)</span><span class="rd">(.*?)</span>', eco)
card_sets['ecosystem'] = [{'set': 'ecosystem', 'title': t, 'text': d, 'image': imgs[i], 'alt': ''} for i, (t, d) in enumerate(rows)]
m = re.search(r'<h2 class="reveal">(.*?)</h2>\s*<p class="reveal">(.*?)</p>', eco, re.S)
add('index.html', {'layout': 'ecosystem', 'id': 'ecosystem', 'title': m.group(1), 'lead': m.group(2)})
parse_body('index.html', h['h_spaces']); parse_body('index.html', h['h_members'])
parse_body('index.html', h['h_stories'], {'Latest from CADA.': '[cada_stories kind="news" limit="3"]'})
hp = h['h_help']
card_sets['help-routes'] = [{'set': 'help-routes', 'etype': r.group(1), 'title': r.group(2)} for r in re.finditer(r'<button class="route" type="button" data-type="(\w+)">(.*?)</button>', hp)]
m = re.search(r'<h2 class="reveal">(.*?)</h2>\s*<p class="reveal"[^>]*>(.*?)</p>', hp, re.S)
add('index.html', {'layout': 'help', 'id': 'help', 'title': m.group(1), 'lead': m.group(2),
                   'body': re.search(r'<div class="inline-form reveal">(.*?)</div>\s*</div>\s*</section>', hp, re.S).group(1)})
parse_body('index.html', h['h_cta'])

# ------------------------------------------------------------------ other pages
pl = re.findall(r'<div class="p4 c\d reveal"><small>.*?</small><h3>(.*?)</h3><p>(.*?)</p><a href="([^"]+)">(.*?)</a></div>', h['PILLARS'])
card_sets['pillars'] = [{'set': 'pillars', 'title': t, 'text': d, 'href': u, 'go': g} for t, d, u, g in pl]
OV = {
 'about.html': {'roadmap': '[cada_roadmap]', 'leadership': '[cada_leaders]<div class="gov">[cada_cards set="governance" cols="c2" hover="0"]</div>'},
 'find-space.html': {'summary': '[cada_cards set="space-summary" style="summary"]', 'listings': '[cada_spaces]', 'plan': '[cada_plan]',
                     'process': '[cada_cards set="process" style="process"]'},
 'sustainability.html': {'Sustainability targets.': '[cada_stats group="sustainability" class="s4"]'},
 'talent.html': {'Building the workforce.': '[cada_stats group="talent" class="s3"]'},
 'community.html': {'Upcoming events.': '[cada_cards set="events" style="event" cols="c3"]'},
}
for f in ['about.html', 'business.html', 'find-space.html', 'connectivity.html', 'sustainability.html', 'talent.html', 'community.html', 'news.html', 'contact.html', 'thank-you.html', 'track.html']:
    body = pages[f]['body'].replace(h['PILLARS'], '[cada_pillars]')
    if f == 'news.html':
        body = TOK_RE.sub(lambda m: tok({**json.loads(m.group(1)), 'body': '[cada_news]'}) if json.loads(m.group(1))['layout'] == 'section' else m.group(0), body)
    if f == 'thank-you.html':
        body = re.sub(r'<section class="ty">.*?</section>', '[cada_thanks]', body, flags=re.S)
    if f == 'track.html':
        body = '[cada_track]'
    parse_body(f, body, OV.get(f))
for s in sections:
    assert M0 not in s.get('body', ''), s

card_sets['space-summary'] = [{'set': 'space-summary', 'title': a, 'text': b} for a, b in [('200 acres', 'Planned corridor'), ('6 typologies', 'From units to land'), ('8 weeks', 'Plug-and-play move-in'), ('ISO 7', 'Clean-room bays')]]
card_sets['zones'] = [{'set': 'zones', 'tag': z, 'tagc': c, 'title': t, 'text': d} for z, c, t, d in h['ZONES']]
card_sets['process'] = [{'set': 'process', 'title': t, 'text': d, 'tag': w} for t, d, w in h['PROC']]
card_sets['events'] = [{'set': 'events', 'tag': d, 'title': t, 'text': x, 'foot': 'Kanadukathan', 'go': 'Register interest', 'etype': 'general'} for d, t, x in h['EVENTS']]
# sanity: hand-copied literals above must still exist in build.py
for lit in ["('200 acres','Planned corridor'),('6 typologies','From units to land'),('8 weeks','Plug-and-play move-in'),('ISO 7','Clean-room bays')",
            "('40','%','Renewable power','Share of corridor power from solar and other renewables'),('100','%','Water reuse','Treated water reused across the corridor'),('30','%','Green cover','Share of the corridor kept green'),('0','','Liquid discharge','Zero liquid discharge from common facilities')",
            "('40000','','Jobs','Direct and indirect, targeted at full build-out'),('12','','Training partners','Targeted universities, colleges and institutes'),('1','','Skills centre','On campus, designed with industry')"]:
    assert lit in SRC, 'build.py literal changed: ' + lit[:40]

stats = [{'group': 'home', 'num': n, 'pre': pre, 'suf': suf, 'label': lab, 'desc': d} for n, pre, suf, lab, d in h['STATS']]
stats += [{'group': 'sustainability', 'num': n, 'pre': '', 'suf': s, 'label': l, 'desc': d} for n, s, l, d in [('40', '%', 'Renewable power', 'Share of corridor power from solar and other renewables'), ('100', '%', 'Water reuse', 'Treated water reused across the corridor'), ('30', '%', 'Green cover', 'Share of the corridor kept green'), ('0', '', 'Liquid discharge', 'Zero liquid discharge from common facilities')]]
stats += [{'group': 'talent', 'num': n, 'pre': '', 'suf': s, 'label': l, 'desc': d} for n, s, l, d in [('40000', '', 'Jobs', 'Direct and indirect, targeted at full build-out'), ('12', '', 'Training partners', 'Targeted universities, colleges and institutes'), ('1', '', 'Skills centre', 'On campus, designed with industry')]]

leaders = [{'role': r, 'name': n, 'bio': d, 'image': img(i)} for r, n, d, i in h['LEADERS']]
milestones = [{'year': y, 'title': t, 'text': d, 'state': c} for y, t, d, c in h['ROAD']]
spaces = [{'cat': c, 'type': ty, 'name': n, 'zone': z, 'image': i, 'size': sz, 'price': p, 'status': 'Under development'} for c, ty, n, z, i, sz, p, _ in h['SPACES']]
partners = [{'cat': c, 'name': n, 'label': l, 'image': i} for c, n, l, i in h['MEMBERS']]
stories = [{'kind': 'news', 'url': u, 'source': s, 'title': t, 'image': i, 'external': 1, 'cta': 'Read the report'} for u, s, t, i in h['NEWS_REAL']]
stories += [{'kind': 'stories', 'url': 'index.html#domains', 'source': 'Story', 'title': 'Air, land, sea and space: the four domains the corridor is built for.', 'image': 'space.jpg', 'external': 0, 'cta': 'Read the story'},
            {'kind': 'resources', 'url': 'assets/cada-brochure.pdf', 'source': 'Resource · PDF', 'title': 'CADA overview brochure.', 'image': 'hero.jpg', 'external': 0, 'cta': 'Download'},
            {'kind': 'stories', 'url': 'talent.html', 'source': 'Story', 'title': 'How the corridor will train its workforce.', 'image': 'hero-talent.jpg', 'external': 0, 'cta': 'Read the story'}]
for lit in ["story('index.html#domains','Story','Air, land, sea and space: the four domains the corridor is built for.','space.jpg','stories',False,'Read the story')",
            "story('assets/cada-brochure.pdf','Resource · PDF','CADA overview brochure.','hero.jpg','resources',False,'Download')",
            "story('talent.html','Story','How the corridor will train its workforce.','hero-talent.jpg','stories',False,'Read the story')"]:
    assert lit in SRC, 'build.py story changed: ' + lit[:40]
fm = re.search(r'href="([^"]+)".*?<img src="assets/([^"]+)".*?<small>(.*?)</small><h3[^>]*>(.*?)</h3><p[^>]*>(.*?)</p><span class="go"[^>]*>(.*?) →</span>', h['featured'], re.S)
stories.insert(0, {'kind': 'announce', 'featured': 1, 'url': fm.group(1), 'image': fm.group(2), 'source': fm.group(3), 'title': fm.group(4), 'summary': fm.group(5), 'cta': fm.group(6), 'external': 0})
faqs = [{'group': g, 'q': q, 'a': a} for g, items in faq_groups.items() for q, a in items]
cards = [dict(c, order=(i + 1) * 10) for name, items in card_sets.items() if name != 'sectors' or True for i, c in enumerate(items)]

TEASER = {SLUGS[k]: v for k, v in h['NEXT_DESC'].items()}
page_list = [{'slug': 'home', 'name': 'Home', 'title': "CADA | Tamil Nadu's Advanced Manufacturing Ecosystem", 'desc': 'CADA is an integrated aerospace and drone park and industry alliance at the Karaikudi airstrip in Tamil Nadu.', 'order': 0, 'front': 1}]
NAMES = dict(h['PAGES']); NAMES.update({'thank-you.html': 'Enquiry received', 'track.html': 'Track an enquiry'})
for i, f in enumerate([p for p, _ in h['PAGES']] + ['thank-you.html', 'track.html']):
    page_list.append({'slug': SLUGS[f], 'name': NAMES[f], 'title': pages[f]['title'], 'desc': pages[f]['desc'], 'teaser': TEASER.get(SLUGS[f], ''), 'order': i + 1 if f in dict(h['PAGES']) else 0})

def nav_item(u, t, d=''): return {'label': t, 'url': fix(f'href="{u}"')[6:-1], 'desc': d}
primary = []
for item in h['NAV']:
    if isinstance(item[1], list): primary.append({'label': item[0], 'url': '#', 'children': [nav_item(*x) for x in item[1]]})
    else: primary.append(nav_item(item[0], item[1]))
ft = re.findall(r'<div><h4>(Explore|More)</h4>(.*?)</div>', h['footer'](None))
menus = {'primary': primary}
for name, links in ft:
    menus['footer-' + name.lower()] = [nav_item(u, t) for u, t in re.findall(r'<a href="([^"]+)">(.*?)</a>', links)]

an = re.search(r'<div class="announce"><div class="wrap"><p>(.*?) <a href="([^"]+)">(.*?)</a></p>', h['header']('index.html'))
ftr = h['footer'](None)
options = {
 'email': 'info@cada-india.com', 'address': re.search(r'</a></p><p>(.*?)</p>', ftr).group(1),
 'announce_text': an.group(1), 'announce_link_text': an.group(3), 'announce_link_url': fix(f'href="{an.group(2)}"')[6:-1],
 'footer_name': 'Chettinad Aerospace<br>Development Alliance', 'footer_desc': re.search(r'<p class="fdesc">(.*?)</p>', ftr).group(1),
 'footer_copy': re.search(r'<div class="fine">\s*<span>(.*?)</span>', ftr).group(1), 'footer_note': re.search(r'<div class="fine">\s*<span>.*?</span>\s*<span>(.*?)</span>', ftr).group(1),
 'form_endpoint': re.search(r"const FORM_ENDPOINT='([^']+)'", (ROOT/'src'/'site.js').read_text()).group(1),
 'map_lat': '10.1600', 'map_lng': '78.7870', 'map_zoom': '15', 'map_type': 'h', 'map_title': 'Google Maps: CADA site, Kanadukathan',
 'drawer_eyebrow': re.search(r'<div class="dh"><div class="eyebrow">(.*?)</div>', h['DRAWER']).group(1),
 'drawer_title': re.search(r'<h2 id="drawer-title">(.*?)</h2>', h['DRAWER']).group(1),
 'drawer_intro': re.search(r'<h2 id="drawer-title">.*?</h2><p>(.*?)</p>', h['DRAWER']).group(1),
 'partner_cats': 'partner | Partners\ngov | Government',
 'space_cats': '\n'.join(f'{k} | {t}' for k, t in h['CATS'] if k != 'all'),
}
assert '10.1600,78.7870&z=15&t=h' in SRC

used = set()
def collect(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == 'image' and v: used.add(v)
            collect(v)
    elif isinstance(o, list):
        for v in o: collect(v)
    elif isinstance(o, str): used.update(re.findall(r'\{\{asset:([^}]+)\}\}', o))
data = deep({'version': 1, 'pages': page_list, 'sections': sections, 'cards': cards, 'stats': stats, 'leaders': leaders,
             'milestones': milestones, 'spaces': spaces, 'partners': partners, 'stories': stories, 'faqs': faqs, 'menus': menus})
data['options'] = options
collect(data)
data['images'] = sorted(used | {'cada-brochure.pdf'})
for i in data['images']: assert (ROOT/'assets'/i).exists(), i
icons = "<?php\n// Generated by wordpress/tools/export_content.py from src/build.py. Line icons (24x24 viewBox path data).\nreturn array(\n" + ''.join(f"\t'{k}' => '{v}',\n" for k, v in IC.items()) + "\t'tick' => '<path d=\"M5 12.5l4.5 4.5L19 7.5\"/>',\n);\n"
(ROOT / 'wordpress' / 'cada' / 'inc').mkdir(exist_ok=True)
(ROOT / 'wordpress' / 'cada' / 'inc' / 'icons.php').write_text(icons)
(ROOT / 'wordpress' / 'cada' / 'template-parts').mkdir(exist_ok=True)
(ROOT / 'wordpress' / 'cada' / 'template-parts' / 'plan.svg').write_text(h['plan_svg_orig']())
TP = ROOT / 'wordpress' / 'cada' / 'template-parts'
# enquiry form: exact static markup; sector options come from the "Sectors" cards at render time
sect_opts = ''.join(f'<option value="{x[1]}">{x[1]}</option>' for x in h['SECTORS'])
assert sect_opts in FORM_HTML
(TP / 'enquiry-form.html').write_text(FORM_HTML.replace(sect_opts, '{{sectors}}'))
ty = re.search(r'<section class="ty">.*?</section>', pages['thank-you.html']['body'], re.S).group(0)
(TP / 'thanks.html').write_text(fix(ty))
(TP / 'track.html').write_text(fix(pages['track.html']['body']))
# front-end script: same file as the static site with the four page links and the endpoint made configurable
js = (ROOT / 'src' / 'site.js').read_text()
def sub(a, b, n=1):
    global js
    assert js.count(a) == n, (a, js.count(a))
    js = js.replace(a, b)
sub("const FORM_ENDPOINT='" + options['form_endpoint'] + "';", "const WPC=window.CADA_WP||{};const FORM_ENDPOINT=WPC.endpoint||'';function wpu(k,q){const u=WPC[k]||'/';return q?u+(u.indexOf('?')<0?'?':'&')+q:u}")
sub("try{fetch(FORM_ENDPOINT,", "try{if(FORM_ENDPOINT)fetch(FORM_ENDPOINT,")
sub("location.href='thank-you.html?ref='+encodeURIComponent(ref)", "location.href=wpu('thanks','ref='+encodeURIComponent(ref))")
sub('href="thank-you.html?ref=${encodeURIComponent(r.ref)}"', 'href="${wpu(\'thanks\',\'ref=\'+encodeURIComponent(r.ref))}"')
sub('<a href="track.html">', '<a href="${wpu(\'track\')}">')
sub('<a href="contact.html">', '<a href="${wpu(\'contact\')}">')
assert '.html' not in js
for d in ('js', 'css'): (ROOT / 'wordpress' / 'cada' / d).mkdir(exist_ok=True)
(ROOT / 'wordpress' / 'cada' / 'js' / 'site.js').write_text(js)
(ROOT / 'wordpress' / 'cada' / 'css' / 'site.css').write_text((ROOT / 'css' / 'site.css').read_text())
options['search_index'] = '\n'.join(' | '.join([e['t'], e['d'], fixurl(e['u'].replace('assets/cada-brochure.pdf', '#brochure')), e['k'], 'top' if e.get('top') else '']).rstrip(' |') for e in SEARCH_IDX)
data['options'] = options
out = ROOT / 'wordpress' / 'cada' / 'data' / 'content.json'
out.write_text(json.dumps(data, ensure_ascii=False, indent=1))
print('pages', len(page_list), 'sections', len(sections), 'cards', len(cards), 'sets', sorted(card_sets), 'stories', len(stories), 'images', len(data['images']))
for s in sections: print(f"  {s['page']:14} {s['order']:3} {s['layout']:9} {(s.get('id') or ''):11} {(s.get('title') or s.get('name') or s.get('body',''))[:60]!r}")
