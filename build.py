"""Builds the Applewood Farms website pages from content/site.json and content/catalog.json.
To preview on your own computer:  python3 build.py   (then open index.html)
"""
import json, os, re
from html import escape as e

BASE = os.path.dirname(os.path.abspath(__file__)) + '/'
S = json.load(open(BASE + 'content/site.json', encoding='utf-8'))
CAT = json.load(open(BASE + 'content/catalog.json', encoding='utf-8'))['sections']

NAME = S['name']
PHONE = S['phone']
TEL = '+1' + re.sub(r'\D', '', PHONE)
ADDR = S['address']
CITYLINE = f"{S['city']}, {S['state_abbr']} {S['zip']}"
STORE = S['store_url'].rstrip('/') + '/'
MAPQ = re.sub(r'\s+', '+', f"{ADDR} {S['city']} {S['state']} {S['zip']}")
NAV = [('index.html', 'Home'), ('shop.html', 'The Shop'), ('about.html', 'Our Story'),
       ('shipping.html', 'Shipping & Pickup'), ('gifts.html', 'Gifts & Wholesale'), ('visit.html', 'Visit')]


def photo(name):
    p = f'photos/{name}.jpg'
    return p if name and os.path.exists(BASE + p) else ''


def paras(text, cls=''):
    c = f' class="{cls}"' if cls else ''
    return ''.join(f'<p{c}>{e(p.strip())}</p>' for p in re.split(r'\n\s*\n', text or '') if p.strip())


def store_link(path=''):
    return STORE + path


def orn():
    return '<div class="orn" aria-hidden="true"><span></span><i>&#9733;</i><span></span></div>'


def heading(kicker, title, tag='h2'):
    k = f'<p class="kicker">{e(kicker)}</p>' if kicker else ''
    return f'<div class="head">{k}<{tag}>{e(title)}</{tag}>{orn()}</div>'


HOURS = ''.join(f'<li><span>{e(h["days"])}</span><b>{e(h["time"])}</b></li>' for h in S['hours'])
HOURS_NOTES = ''.join(f'<p>{e(n)}</p>' for n in S.get('hours_notes', []))


def page(fname, title, desc, body, hero=''):
    nav = ''.join(f'<a href="{h}"' + (' class="active"' if h == fname else '') + f'>{t}</a>' for h, t in NAV)
    announce = f'<div class="announce"><span>&#9733;</span> {e(S["announcement"])} <span>&#9733;</span></div>' if S.get('announcement') else ''
    social = ''.join(f'<a href="{e(S[k])}" target="_blank" rel="noopener">{l}</a>' for k, l in
                     (('facebook', 'Facebook'), ('instagram', 'Instagram'), ('blog', 'Blog')) if S.get(k))
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<div class="topstrip">{e(S['kind'])} &middot; {e(S['city_line'])} &middot; {e(S['tagline'])}</div>
<header class="site-header">
  <a class="brand" href="index.html"><img src="photos/logo.jpg" alt="{e(NAME)}"></a>
  <nav id="nav">{nav}</nav>
  <a class="btn btn-small" href="{e(STORE)}" target="_blank" rel="noopener">Order Online</a>
  <button class="menu-btn" id="menuBtn" aria-label="Open menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
</header>
{announce}
<main>
{hero}
{body}
</main>
<footer class="site-footer">
  <div class="foot-grid">
    <div><img class="foot-logo" src="photos/logo.jpg" alt="{e(NAME)}"><p class="tag">{e(S['tagline'])}</p></div>
    <div><h3>Visit</h3><p>{e(ADDR)}<br>{e(CITYLINE)}</p><p><a href="tel:{TEL}">{e(PHONE)}</a><br><a href="mailto:{e(S['email'])}">{e(S['email'])}</a></p></div>
    <div><h3>Hours</h3><ul class="hours">{HOURS}</ul></div>
    <div><h3>Follow</h3><p class="social">{social}</p></div>
  </div>
  <p class="legal">&copy; <span id="y">2026</span> {e(S['legal_name'])}. All rights reserved.</p>
</footer>
<script>
document.getElementById('y').textContent=new Date().getFullYear();
var b=document.getElementById('menuBtn'),n=document.getElementById('nav');
b.addEventListener('click',function(){{var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Close menu':'Open menu');}});
n.addEventListener('click',function(ev){{if(ev.target.tagName==='A'){{n.classList.remove('open');b.setAttribute('aria-expanded','false');}}}});
var lb=document.createElement('div');lb.className='lightbox';lb.innerHTML='<img alt="">';document.body.appendChild(lb);
document.addEventListener('click',function(ev){{var a=ev.target.closest&&ev.target.closest('a.zoom');if(a){{ev.preventDefault();lb.firstChild.src=a.href;lb.classList.add('on');}}else if(lb.classList.contains('on')){{lb.classList.remove('on');}}}});
document.addEventListener('keydown',function(ev){{if(ev.key==='Escape')lb.classList.remove('on');}});
</script>
</body>
</html>
"""


def sec(inner, cls=''):
    return f'<section class="section {cls}"><div class="wrap">{inner}</div></section>'


def write(fname, html):
    open(BASE + fname, 'w', encoding='utf-8').write(html)


# ---------------- HOME ----------------
hero = f"""<section class="hero">
  <div class="poster">
    <p class="kicker">{e(S['kind'])} &middot; {e(S['city_line'])}</p>
    <h1>{e(S['hero_headline'])}</h1>
    {orn()}
    <p class="lead">{e(S['hero_sub'])}</p>
    <p class="since">Family owned for more than 75 years &middot; Shipped coast to coast</p>
    <div class="actions">
      <a class="btn" href="shop.html">Shop Turkeys, Hams &amp; More</a>
      <a class="btn btn-outline-dark" href="shipping.html">Shipping &amp; Pickup</a>
    </div>
  </div>
  <div class="heropic" style="background-image:url({photo('hero-feast')})" role="img" aria-label="Roast turkey dinner"></div>
</section>"""

tiles = [('turkeys', 'tile-turkeys', 'Turkeys'), ('hams', 'tile-hams', 'Hams'), ('steaks', 'tile-meats', 'Craft Meats'),
         ('poultry', 'tile-poultry', 'Poultry'), ('grapes', 'tile-grapes', 'Wine Grapes')]
tile_html = ''
for cid, ph, label in tiles:
    sect = next((c for c in CAT if c['id'] == cid), None)
    if not sect:
        continue
    tile_html += (f'<a class="tile" href="shop.html#{cid}"><span class="img"><img src="{photo(ph)}" alt="{e(label)}" loading="lazy"></span>'
                  f'<span class="t">{e(label)}</span><span class="k">{e(sect["kicker"])}</span></a>')

seals = ''.join(f'<div class="seal s{i % 2}"><i>{e(x["top"])}</i><b>{e(x["mid"])}</b><i>{e(x["bottom"])}</i></div>'
                for i, x in enumerate(S['seals']))

hist = ''.join(
    f'<figure class="snap r{i % 3}"><a class="zoom" href="{photo(k)}"><img src="{photo(k)}" alt="{e(S["captions"][k])}" loading="lazy"></a></figure>'
    for i, k in enumerate(['history-1b', 'history-2', 'history-6']))

home = sec(heading('Fresh from the farm', 'On the Shelves') + f'<div class="tiles">{tile_html}</div>'
           f'<p class="center"><a class="btn" href="shop.html">See everything in the shop</a></p>')
home += sec(heading('Since the harbor days', S['story_title']) + f'<div class="snaps">{hist}</div>'
            f'<div class="two single">{paras(S["story"].split(chr(10)*2)[0])}</div>'
            f'<p class="center"><a class="btn btn-outline-dark" href="about.html">Read our story</a></p>')
home += sec(heading('Our promise', S['intro_title']) + f'<div class="two"><div>{paras(S["intro"])}<p class="sign">{e(S["owner_line"])}</p></div>'
            f'<div class="seals">{seals}</div></div>', 'band-red')
ways = f"""<div class="cards">
  <div class="card"><h3>Local pickup</h3><p>Pick up at our Schererville warehouse, Bay #4. Pickup begins after 10 a.m.; steaks, chops and seafood are ready Monday, Wednesday and Friday.</p></div>
  <div class="card"><h3>Shipped to your door</h3><p>Coast to coast in one to three business days, packed by hand with ice bricks and tracked every mile.</p></div>
  <div class="card"><h3>Free local delivery</h3><p>{e(S['delivery_free'])} Corporate and gift orders delivered by our own fleet.</p></div>
</div>"""
home += sec(heading('However you like it', 'Ways to Get It') + ways +
            '<p class="center"><a class="btn btn-outline-dark" href="shipping.html">Shipping details</a></p>', 'band-green')
home += sec(heading('Come see us', 'Visit the Warehouse') + f"""<div class="visit-strip">
  <div><p><strong>{e(ADDR)}</strong><br>{e(CITYLINE)}</p><p><a href="tel:{TEL}">{e(PHONE)}</a></p></div>
  <div><ul class="hours dark">{HOURS}</ul></div>
  <div>{HOURS_NOTES}</div></div>
  <p class="center"><a class="btn" href="visit.html">Directions</a></p>""")
write('index.html', page('index.html', f"{NAME} | {S['kind']} | {S['city']}, {S['state']}",
                         f"{S['hero_sub']} {NAME}, {CITYLINE}. Call {PHONE}.", home, hero))

# ---------------- SHOP ----------------
jump = ''.join(f'<a href="#{c["id"]}">{e(c["title"])}</a>' for c in CAT)
shop = ''
for c in CAT:
    cards = ''
    for it in c['items']:
        ph = photo(it.get('photo', ''))
        img = f'<a class="zoom pic" href="{ph}"><img src="{ph}" alt="{e(it["name"])}" loading="lazy"></a>' if ph else ''
        note = f'<p class="note">{e(it["note"])}</p>' if it.get('note') else ''
        opts = ''.join(f'<li><span class="l">{e(o["label"])}</span><span class="d"></span><span class="p">{e(o["price"])}</span></li>' for o in it['options'])
        cards += f'<article class="item{" has-pic" if ph else ""}">{img}<div><h3>{e(it["name"])}</h3>{note}<ul class="opts">{opts}</ul></div></article>'
    banner = f'<img class="catpic" src="{photo(c["photo"])}" alt="{e(c["title"])}" loading="lazy">' if photo(c.get('photo', '')) and not c['items'] else ''
    items = f'<div class="items">{cards}</div>' if cards else ''
    shop += (f'<section class="cat" id="{c["id"]}"><div class="cathead"><p class="kicker">{e(c["kicker"])}</p><h2>{e(c["title"])}</h2></div>'
             f'<p class="blurb">{e(c["blurb"])}</p>{banner}{items}'
             f'<p class="order"><a class="btn" href="{e(store_link(c["link"]))}" target="_blank" rel="noopener">{e(c["link_label"])} &rarr;</a></p></section>')
shop_body = sec(heading('Poultry, hams, steaks & more', 'The Shop', 'h1') +
                '<p class="center lead2">Browse what we offer, then place your order in our secure online shop. Prices and availability change through the year, so the shop always has the final word.</p>'
                f'<p class="jump">{jump}</p>' + shop)
write('shop.html', page('shop.html', f'The Shop | {NAME}', f'Turkeys, hams, steaks, poultry, hot dogs, seafood and wine grapes from {NAME} in {CITYLINE}.', shop_body))

# ---------------- ABOUT ----------------
snaps = ''.join(
    f'<figure class="snap r{i % 3}"><a class="zoom" href="{photo(k)}"><img src="{photo(k)}" alt="{e(S["captions"][k])}" loading="lazy"></a><figcaption>{e(S["captions"][k])}</figcaption></figure>'
    for i, k in enumerate(['history-1a', 'history-1b', 'history-2', 'history-3', 'history-4', 'history-5', 'history-6', 'history-7']))
clips = ''.join(f'<figure class="clip"><a class="zoom" href="{photo(k)}"><img src="{photo(k)}" alt="Newspaper clipping about Creme Valley Foods" loading="lazy"></a></figure>' for k in ('article-1', 'article-3'))
reasons = ''.join(f'<li>{e(r)}</li>' for r in S['reasons'])
about = sec(heading(S['tagline'], f'About {NAME}', 'h1') +
            f'<div class="two single big">{paras(S["intro"])}</div><p class="sign center">{e(S["owner_line"])}</p>')
about += sec(heading('', 'Where It All Started') + f'<div class="two single">{paras(S["story"])}</div><div class="snaps wide">{snaps}</div>'
             f'<h3 class="center sub">From the newspapers</h3><div class="clips">{clips}</div>', 'band-red')
about += sec(heading('The quality we stand behind', 'Why Applewood') + f'<p class="center">{e(S["reasons_intro"])}</p><ol class="reasons">{reasons}</ol>'
             '<p class="center"><a class="btn" href="shop.html">Visit the shop</a></p>')
write('about.html', page('about.html', f'Our Story | {NAME}', f'The story of {NAME}: a Northwest Indiana family in the poultry and meat business for more than 75 years.', about))

# ---------------- SHIPPING ----------------
blocks = ''.join(f'<div class="card"><h3>{e(b["title"])}</h3><p>{e(b["text"])}</p></div>' for b in S['delivery_blocks'])
ship = sec(heading(S['delivery_free'], 'Shipping & Pickup', 'h1') + f'<div class="two single big">{paras(S["delivery_intro"])}</div>'
           f'<p class="center"><img class="boxes" src="{photo("shipping-boxes")}" alt="Applewood Farms shipping boxes"></p>'
           f'<div class="cards">{blocks}</div>'
           '<h2 class="sub2">Local pickup</h2>'
           f'<div class="two single">{"".join(f"<p>{e(n)}</p>" for n in S["hours_notes"])}<p>Pickup address: <strong>{e(ADDR)}, {e(CITYLINE)}</strong>.</p></div>'
           f'<p class="center"><a class="btn" href="{e(STORE)}" target="_blank" rel="noopener">Order online</a> <a class="btn btn-outline-dark" href="visit.html">Hours &amp; directions</a></p>')
write('shipping.html', page('shipping.html', f'Shipping & Pickup | {NAME}', f'Delivery, shipping and local pickup from {NAME} in {CITYLINE}.', ship))

# ---------------- GIFTS ----------------
gb = ''.join(f'<div class="card"><h3>{e(b["title"])}</h3><p>{e(b["text"])}</p></div>' for b in S['gifts_blocks'])
gifts = sec(heading('Corporate gifts, fundraisers & more', 'Gifts & Wholesale', 'h1') + f'<div class="two single big"><p>{e(S["gifts_intro"])}</p></div>'
            f'<div class="cards">{gb}</div>'
            f'<p class="center">To plan your gift program or ask for a wholesale quote, call <a href="tel:{TEL}">{e(PHONE)}</a> or write <a href="mailto:{e(S["email"])}">{e(S["email"])}</a>.</p>'
            f'<p class="center"><a class="btn" href="{e(store_link("gift.asp"))}" target="_blank" rel="noopener">Gift options</a> '
            f'<a class="btn btn-outline-dark" href="{e(store_link("wholesale.asp"))}" target="_blank" rel="noopener">Request a wholesale quote</a></p>')
write('gifts.html', page('gifts.html', f'Gifts & Wholesale | {NAME}', f'Corporate gift programs and wholesale turkeys, hams and hot dogs from {NAME}.', gifts))

# ---------------- VISIT ----------------
routes = ''.join(f'<div class="card"><h3>{e(r["title"])}</h3><ol>{"".join(f"<li>{e(s)}</li>" for s in r["steps"])}</ol></div>' for r in S['routes'])
visit = sec(heading('Distribution & pickup location', 'Visit Us', 'h1') + f"""<div class="two">
  <div class="plaque"><h2>Address</h2><p><strong>{e(ADDR)}</strong><br>{e(CITYLINE)}</p>
  <h2>Hours</h2><ul class="hours dark">{HOURS}</ul>{HOURS_NOTES}
  <h2>Contact</h2><p>Phone: <a href="tel:{TEL}">{e(PHONE)}</a><br>Email: <a href="mailto:{e(S['email'])}">{e(S['email'])}</a></p>
  <p><a class="btn" href="https://www.google.com/maps/search/?api=1&query={MAPQ}" target="_blank" rel="noopener">Get directions</a></p></div>
  <iframe class="map" title="Map to {e(NAME)}" loading="lazy" src="https://www.google.com/maps?q={MAPQ}&amp;output=embed"></iframe></div>
  <h2 class="sub2">Construction on US 30</h2><p class="center">{e(S['announcement'])} Use these routes to reach Bay #4.</p>
  <div class="cards">{routes}</div>""")
write('visit.html', page('visit.html', f'Visit | {NAME}, {CITYLINE}', f'Hours, address and directions for {NAME}, {ADDR}, {CITYLINE}.', visit))
print('Built 6 pages.')
