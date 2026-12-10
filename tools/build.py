#!/usr/bin/env python3
"""Builds the CASAVISION site (English only).

Outputs (repo root):
  index.html                 home: hero, projects, services, how we work, contact
  about.html                 about the atelier + what we believe in
  <slug>.html                one page per project
  ru/*.html                  redirects from the old Russian pages to the English ones
  404.html                   not-found page, redirects old Wix addresses
  .artifact/index.html       home page without the document wrapper (claude.ai Artifact)

Run:  python3 tools/build.py
"""
import hashlib
import html
import os
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def ver(rel):
    """short content hash, so browsers fetch the new file after every update"""
    with open(os.path.join(ROOT, rel), "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()[:8]
E = html.escape
SITE = "https://www.casavisiondesign.com/"

PHONE = "+971 50 306 5789"
WA = "https://wa.me/message/FJRZ6GT2EBZMH1"
WA_TEXT = WA  # WhatsApp Business short link (it carries its own greeting text)
WA_NUMBER = "971503065789"  # the contact form opens a chat with this number, message pre-filled
EMAIL = "casavisiondxb@gmail.com"
IG = "https://www.instagram.com/casavision.design/"
LI = "https://www.linkedin.com/company/casavision"

# not used: the contact form sends the request to WhatsApp (see WA_NUMBER)
FORM_KEY = ""

SERVICES = [
    ("Interior Design", "Homes, cafés, restaurants and retail spaces, from concept to visualisation.",
     ["fragments-de-paris", "the-hold", "confesso-milano"], "Interior"),
    ("Creative & Design Direction", "Concepts, styling, pop-ups, activations and events.",
     ["velvet-meadow", "sensorial-dive", "sliceit"], "Pop-up & activation"),
    ("Branding & Brand Strategy", "Naming, positioning and identity for new brands.",
     ["sliceit", "confesso-milano"], "Branding"),
    ("Consultancy", "Strategy, space planning and project management.", [], "Other"),
]
STEPS = [("Conversation", "We listen first."), ("Concept", "One idea, researched and defined."),
         ("Design", "Moodboards, plans, visuals."), ("Realisation", "With trusted production partners.")]
PROJECT_TYPES = ["Interior", "Branding", "Pop-up & activation", "Event", "Other"]
BUDGETS = ["Under AED 50,000", "AED 50,000 – 150,000", "AED 150,000 – 500,000", "AED 500,000+", "Not sure yet"]

# ---------------------------------------------------------------- projects
P = [
    dict(slug="fragments-de-paris", tag="Residential", key="fragments", name="Fragments de Paris",
         line="Concept · Residential interior · Paris",
         brief="A Paris apartment designed as a distillation of the city.",
         idea="Classical mouldings, quiet light, ivory and walnut. One gesture of opulence per room.",
         result="A home that feels timeless from the first day.",
         card="living", hero="bedroom",
         card_alt="Living room with a marble fireplace and curved sofas",
         gallery=[("living", "Living room with a marble fireplace and curved sofas", "w-full"),
                  ("kitchen-sketch", "Kitchen, watercolour sketch", "w-half-l"),
                  ("kitchen", "Kitchen with a marble island and walnut stools", "w-half-r"),
                  ("bathroom", "Marble bathroom with a view of Paris", "w-full"),
                  ("shower", "Shower room in travertine and dark wood", "w-half-l"),
                  ("bath2", "Second bathroom with a freestanding bath", "w-half-r")]),
    dict(slug="the-hold", tag="Interior", key="hold", name="The Hold",
         line="Concept · Specialty coffee shop · Dubai",
         brief="A specialty café for Dubai, developed as an independent design study.",
         idea="The Arabian desert as a design language. In a fast city, stillness is the luxury.",
         result="Blue sky panels, walnut and mirrored steel around a slow cup of coffee.",
         card="island", hero="bar",
         card_alt="Steel coffee island under a blue stone canopy",
         gallery=[("cover", "Concept image: a coffee bar in the desert", "w-half-l"),
                  ("@video:hold", "The concept in motion: sand, steel and sky", "w-half-r"),
                  ("island", "Steel coffee island under a blue stone canopy", "w-half-l"),
                  ("seating", "Seating area with walnut shelving", "w-half-r"),
                  ("bar-detail", "Brew bar, detail", "w-half-l"),
                  ("object", "Material study: stone, walnut, steel and coffee", "w-half-r")]),
    dict(slug="confesso-milano", tag="Interior", key="confesso", name="Confesso Milano",
         line="Concept · Hair salon · Milan",
         brief="Naming and interior for a salon rooted in Milanese beauty culture.",
         idea="Not just a salon. A place to talk, laugh and leave changed.",
         result="Terrazzo, burnished metal and warm plaster. A room that feels like it always belonged to its guests.",
         card="reception", hero="reception",
         card_alt="Salon entrance with a curved reception desk and lit arch shelving",
         gallery=[("washing", "Washing area under a marble arch", "w-full"),
                  ("station", "Hair styling station", "w-half-l"),
                  ("cover", "Two guests talking in the salon", "w-half-r"),
                  ("materials", "Material palette: terrazzo, leather, marble, metal", "w-full")]),
    dict(slug="velvet-meadow", tag="Event", key="velvet", name="Velvet Meadow",
         line="Concept · Spring/Summer brunch for Flabelus · Castello di Reschio, Umbria",
         brief="A countryside brunch for a spring/summer launch.",
         idea="A woman walking barefoot through a field in full bloom.",
         result="Striped long tables, wildflowers, and guests painting their own glassware.",
         card="long-table", hero="table",
         card_alt="Long striped table with wildflowers in a meadow",
         gallery=[("long-table", "Long striped table set in the meadow", "w-half-l"),
                  ("photomoment", "Mirrored photomoment area", "w-half-r"),
                  ("workshop", "Guests painting their own glassware", "w-half-l"),
                  ("table-black", "Round table with wildflowers and lamps", "w-half-r")]),
    dict(slug="sliceit", tag="Pop-up", key="slice", name="SLICEit",
         line="Concept · Pizza pop-up · Dubai",
         brief="Naming, identity and pop-up for a slice-only pizza window.",
         idea="The best pizza in Dubai, one slice, from a window, in under a minute.",
         result="Bold red on white, built to stop people mid-street and mid-scroll.",
         card="front", hero="pavilion",
         card_alt="Front view of the SLICEit pizza window",
         gallery=[("front", "Front view of the SLICEit pizza window", "w-half-l"),
                  ("side", "Side view with the wood-fired oven", "w-half-r"),
                  ("cover", "A slice with burrata and the SLICEit card", "w-half-l"),
                  ("box", "SLICEit boxes on a steel chair", "w-half-r"),
                  ("d2", "Slices in branded wrappers", "w-half-l"),
                  ("d1", "A slice on branded paper", "w-half-r")]),
    dict(slug="sensorial-dive", tag="Pop-up", key="sensorial", name="Sensorial Dive",
         line="Concept · Fragrance pop-up for Gucci",
         brief="What if a fragrance were a place, not something you wear?",
         idea="A corridor pulling you toward a purple light, and a room that opens like a secret.",
         result="A botanical plinth for each scent, with flowers that mirror its notes.",
         card="room", hero="room",
         card_alt="Pink fragrance room with a botanical plinth",
         gallery=[("corridor", "Purple corridor with a reflecting floor", "w-half-l"),
                  ("plan", "Pavilion in the city square", "w-half-r"),
                  ("@svg:sensorial/diagram", "Spatial concept of the pop-up", "w-full")]),
]


def img(p, name):
    return f"assets/img/{p['key']}/{name}.webp"


# ---------------------------------------------------------------- partials
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400;1,500&family=Raleway:wght@300;400;500;600&display=swap">')


def head(title, desc, page, og_img, artifact=False, extra=""):
    url = SITE + ("" if page == "index.html" else page)
    meta = (f'<title>{E(title)}</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
            f'<meta name="description" content="{E(desc)}">\n'
            f'<link rel="canonical" href="{url}">\n'
            f'<meta property="og:type" content="website">\n<meta property="og:site_name" content="CASAVISION">\n'
            f'<meta property="og:title" content="{E(title)}">\n<meta property="og:description" content="{E(desc)}">\n'
            f'<meta property="og:url" content="{url}">\n<meta property="og:image" content="{SITE}{og_img}">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n'
            f'{FONTS}\n<link rel="stylesheet" href="assets/css/site.css?v={ver('assets/css/site.css')}">\n'
            f'<link rel="icon" href="assets/brand/monogram.png">\n{extra}')
    if artifact:
        return meta + "\n"
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            f'{meta}\n</head>\n<body>\n')


def preloader():
    return '''<div class="preloader" aria-hidden="true">
  <div class="pl-in">
    <span class="pl-word">CASAVISION</span>
    <span class="pl-sub">Creative atelier</span>
  </div>
</div>
'''


def header(home):
    h = "#" if home else "index.html#"
    return f'''{preloader()}<header class="hdr wrap">
  <div class="grid">
    <a class="brand" href="{'#top' if home else 'index.html'}" aria-label="CASAVISION, home"><span class="mono"></span><span class="logo"></span></a>
    <a class="hdr-wa label" href="{WA_TEXT}" target="_blank" rel="noopener">WhatsApp</a>
    <a class="hdr-cta btn solid" href="{h}contact">Discuss a project <i></i></a>
    <button class="hdr-menu label" type="button" data-menu-open aria-controls="menu" aria-expanded="false"><span class="burger" aria-hidden="true"><span></span><span></span></span>Menu</button>
  </div>
</header>
'''


def menu(home):
    h = "#" if home else "index.html#"
    items = [
        ("Home", "#top" if home else "index.html", "assets/img/home/cave.webp", "CASAVISION, creative atelier", ""),
        ("Projects", f"{h}projects", "assets/img/velvet/long-table.webp", "Six concepts",
         "".join(f'<a href="{p["slug"]}.html">{E(p["name"])}</a>' for p in P)),
        ("Services", f"{h}services", "assets/img/confesso/reception.webp", "Four disciplines, one team",
         "".join(f'<a href="{h}services">{E(s[0])}</a>' for s in SERVICES)),
        ("How we work", f"{h}approach", "assets/img/fragments/kitchen-sketch.webp", "From a conversation to the opening", ""),
        ("About", "about.html", "assets/img/fragments/living.webp", "The atelier and what we believe in", ""),
        ("Contact", f"{h}contact", "assets/img/hold/island.webp", "Tell us about your project", ""),
    ]
    nav = "\n".join(
        f'      <div class="mn-item" data-cap="{E(cap)}"><a class="mn-link" href="{href}">{E(t)}</a><div class="mn-sub">{sub}</div></div>'
        for t, href, im, cap, sub in items)
    imgs = "".join(f'<img src="{im}" alt=""{" class=\"is-on\"" if i == 0 else ""} loading="lazy">' for i, (t, href, im, cap, sub) in enumerate(items))
    return f'''<div class="menu" id="menu" aria-hidden="true">
  <div class="menu-panel wrap" role="dialog" aria-modal="true" aria-label="Menu">
    <div class="menu-top grid">
      <a class="brand" href="{'#top' if home else 'index.html'}" aria-label="CASAVISION, home"><span class="mono"></span><span class="logo"></span></a>
      <button class="menu-close label" type="button" data-menu-close>Close <span class="x" aria-hidden="true"></span></button>
    </div>
    <div class="menu-body grid">
      <nav class="menu-nav" aria-label="Main">
{nav}
      </nav>
      <figure class="menu-preview" aria-hidden="true">{imgs}<figcaption class="label">{items[0][3]}</figcaption></figure>
    </div>
    <div class="menu-info grid">
      <div><span class="label">Write to us</span><a href="mailto:{EMAIL}">{EMAIL}</a><span>{PHONE}</span></div>
      <div><span class="label">Socials</span><a href="{IG}" target="_blank" rel="noopener">Instagram</a><a href="{LI}" target="_blank" rel="noopener">LinkedIn</a><a href="{WA_TEXT}" target="_blank" rel="noopener">WhatsApp</a></div>
      <div><span class="label">Studio</span><span>CASAVISION L.L.C-FZ</span><span>Dubai, United Arab Emirates</span></div>
      <div class="mi-cta"><span class="label">New project</span><a class="btn solid" href="{h}contact">Discuss a project <i></i></a></div>
    </div>
  </div>
</div>
'''


def footer(home):
    h = "#" if home else "index.html#"
    return f'''<footer class="ftr tone-ink" data-tone="dark">
  <div class="wrap">
    <div class="grid ftr-cols">
      <div class="fc-1"><p>Creative atelier in Dubai, with Italian design roots.</p></div>
      <div class="fc-2"><span class="label">Menu</span><a href="{'#top' if home else 'index.html'}">Home</a><a href="{h}projects">Projects</a><a href="{h}services">Services</a><a href="{h}approach">How we work</a><a href="about.html">About</a><a href="{h}contact">Contact</a></div>
      <div class="fc-3"><span class="label">Projects</span>{''.join(f'<a href="{p["slug"]}.html">{E(p["name"])}</a>' for p in P)}</div>
      <div class="fc-4"><span class="label">Socials</span><a href="{IG}" target="_blank" rel="noopener">Instagram</a><a href="{LI}" target="_blank" rel="noopener">LinkedIn</a><a href="{WA_TEXT}" target="_blank" rel="noopener">WhatsApp</a></div>
      <div class="fc-5"><span class="label">Contact</span><a href="mailto:{EMAIL}">{EMAIL}</a><span>{PHONE}</span><span>Dubai, UAE</span></div>
    </div>
    <div class="ftr-mark" aria-hidden="true"><div class="blurmark" data-fit="1">CASAVISION</div></div>
    <div class="ftr-base"><span>© <span data-year>2026</span> CASAVISION Creative Atelier L.L.C-FZ</span><span>Dubai, United Arab Emirates</span></div>
  </div>
</footer>
<a class="wa-float" href="{WA_TEXT}" target="_blank" rel="noopener" aria-label="Write on WhatsApp"><svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.9 2 6.9L3 29l6.5-2c2 1.1 4.2 1.6 6.5 1.6 7.2 0 13-5.7 13-12.8S23.2 3 16 3zm0 23.3c-2.1 0-4.1-.6-5.8-1.6l-.4-.3-3.9 1.2 1.2-3.7-.3-.4c-1.2-1.8-1.8-3.8-1.8-5.9C5 9.9 9.9 5.2 16 5.2s11 4.7 11 10.6-4.9 10.5-11 10.5zm6-7.8c-.3-.2-2-1-2.3-1.1-.3-.1-.5-.2-.8.2-.2.3-.9 1.1-1.1 1.3-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.7-1.7-1-.9-1.7-2-1.9-2.3-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.4.3-.6.1-.2 0-.4 0-.6l-1.1-2.5c-.3-.7-.6-.6-.8-.6h-.7c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.8s1.2 3.2 1.4 3.5c.2.2 2.4 3.6 5.8 5 .8.4 1.4.6 1.9.7.8.3 1.6.2 2.2.1.7-.1 2-.8 2.3-1.6.3-.8.3-1.4.2-1.6-.1-.1-.3-.2-.6-.4z"/></svg></a>
<script>window.CV_FORM_KEY = "{FORM_KEY}";</script>
<script src="assets/js/site.js?v={ver('assets/js/site.js')}"></script>
'''


def card(p, i):
    return f'''      <a class="pcard" href="{p["slug"]}.html" data-r style="--d:{(i % 2) * 0.08:.2f}s">
        <span class="pcard-img"><img src="{img(p, p["card"])}" alt="{E(p["name"])}: {E(p["card_alt"])}" loading="lazy"></span>
        <span class="pcard-txt"><span class="pcard-name">{E(p["name"])}</span><span class="pcard-line">{E(p["line"])}</span></span>
      </a>'''


# ---------------------------------------------------------------- home
def home(artifact=False):
    by = {p["slug"]: p for p in P}
    svc = []
    for name, line, seen, ptype in SERVICES:
        links = ", ".join(f'<a href="{s}.html">{E(by[s]["name"])}</a>' for s in seen)
        seen_html = f'<p class="svc-seen"><span class="label">Seen in</span> {links}</p>' if links else ''
        svc.append(f'''        <div class="svc2" data-r>
          <h3 class="svc2-name">{E(name)}</h3>
          <div class="svc2-body"><p class="svc2-line">{E(line)}</p>{seen_html}</div>
          <div class="svc2-cta"><a class="more" href="#contact" data-type="{E(ptype)}">Discuss a project <i></i></a></div>
        </div>''')
    steps = "\n".join(f'        <li class="step" data-r style="--d:{i*0.06:.2f}s"><span class="step-n">{i+1:02d}</span><h3>{E(a)}</h3><p>{E(b)}</p></li>' for i, (a, b) in enumerate(STEPS))
    form_types = "".join(f'<option value="{E(x)}">{E(x)}</option>' for x in PROJECT_TYPES)
    form_budgets = "".join(f'<option value="{E(x)}">{E(x)}</option>' for x in BUDGETS)

    body = f'''{header(True)}{menu(True)}
<main id="top">

  <section class="hero" data-tone="dark">
    <div class="hero-media"><video autoplay muted loop playsinline disablepictureinpicture disableremoteplayback x-webkit-airplay="deny" tabindex="-1" preload="auto" poster="assets/video/hero-poster.jpg"><source src="assets/video/hero.mp4" type="video/mp4" media="(min-width: 761px)"><source src="assets/video/hero-720.mp4" type="video/mp4"></video></div>
    <div class="hero-in wrap">
      <div class="hero-copy">
        <h1 class="hero-title" data-r>Spaces, brands and moments built on one idea.</h1>
        <p class="hero-sub" data-r style="--d:.08s">Creative atelier in Dubai, with Italian design roots.</p>
        <div data-r style="--d:.16s"><a class="btn solid" href="#contact">Discuss a project <i></i></a></div>
      </div>
      <a class="hero-down" href="#projects" aria-label="Scroll to projects"><i></i></a>
    </div>
  </section>

  <section class="projects tone-light" id="projects" data-tone="light">
    <div class="wrap">
      <div class="grid sec-head">
        <span class="label" data-r>Projects</span>
        <h2 data-r>Selected <em>concepts</em></h2>
        <p data-r>Six concepts across interiors, brands and events. Open a project to see the brief, the idea and the result.</p>
      </div>
      <div class="pgrid">
{chr(10).join(card(p, i) for i, p in enumerate(P))}
      </div>
    </div>
  </section>

  <section class="services tone-ink" id="services" data-tone="dark">
    <div class="wrap">
      <div class="grid sec-head">
        <span class="label" data-r>Services</span>
        <h2 data-r>Four disciplines, <em>one team</em></h2>
        <p data-r>Every project is calculated individually, on request.</p>
      </div>
      <div class="svc2-list">
{chr(10).join(svc)}
      </div>
    </div>
  </section>

  <section class="approach tone-light" id="approach" data-tone="light">
    <div class="wrap">
      <div class="grid sec-head">
        <span class="label" data-r>How we work</span>
        <h2 data-r>From a conversation to <em>the opening</em></h2>
      </div>
      <ol class="steps steps-4">
{steps}
      </ol>
    </div>
  </section>

  <section class="contact tone-light" id="contact" data-tone="light">
    <div class="wrap"><div class="grid ct">
      <div class="ct-left">
        <span class="label" data-r>Contact</span>
        <h2 data-r>Tell us about <em>your project</em></h2>
        <p data-r>What you're launching, where and when. We reply within 24 hours.</p>
        <form class="form" id="brief" novalidate data-r data-email="{EMAIL}" data-wa="{WA_NUMBER}">
          <div class="f-row">
            <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required></div>
            <div class="field"><label for="f-city">City</label><input id="f-city" name="city" autocomplete="address-level2"></div>
          </div>
          <div class="f-row">
            <div class="field"><label for="f-type">Project type</label><select id="f-type" name="project_type" required><option value="" disabled selected>Choose</option>{form_types}</select></div>
            <div class="field"><label for="f-budget">Project budget</label><select id="f-budget" name="budget"><option value="" disabled selected>Choose</option>{form_budgets}</select></div>
          </div>
          <div class="field"><label for="f-contact">Email or WhatsApp</label><input id="f-contact" name="contact" autocomplete="email" required></div>
          <div class="field"><label for="f-msg">Message <span class="opt">(optional)</span></label><textarea id="f-msg" name="message" rows="3"></textarea></div>
          <input type="checkbox" name="botcheck" class="sr" tabindex="-1" autocomplete="off">
          <div class="f-foot"><button class="btn solid" type="submit">Send via WhatsApp <i></i></button><p class="f-hint">Your message opens in WhatsApp, ready to send.</p></div>
        </form>
        <div class="f-done" role="status" hidden><p class="f-done-t">Thank you. Press “Send” in WhatsApp and we'll be in touch within 24 hours.</p><p class="f-hint">WhatsApp didn't open? <a class="f-wa-again" href="#" target="_blank" rel="noopener">Open the chat again</a></p></div>
        <div class="ct-lines" data-r>
          <div class="ct-line"><span class="label">Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></div>
          <div class="ct-line"><span class="label">WhatsApp</span><a href="{WA_TEXT}" target="_blank" rel="noopener">{PHONE}</a></div>
          <div class="ct-line"><span class="label">Socials</span><span><a href="{IG}" target="_blank" rel="noopener">Instagram</a>, <a href="{LI}" target="_blank" rel="noopener">LinkedIn</a></span></div>
        </div>
      </div>
      <div class="ct-media"><video autoplay muted loop playsinline disablepictureinpicture disableremoteplayback x-webkit-airplay="deny" tabindex="-1" preload="none" poster="assets/video/contact-poster.jpg"><source src="assets/video/contact.mp4" type="video/mp4"></video></div>
    </div></div>
  </section>
</main>
{footer(True)}'''
    title = "CASAVISION — Creative atelier in Dubai"
    desc = "Spaces, brands and moments built on one idea. Interior design, creative direction, branding and consultancy in Dubai, with Italian design roots."
    out = head(title, desc, "index.html", "assets/og/home.jpg", artifact) + body
    if not artifact:
        out += "</body>\n</html>\n"
    return out


# ---------------------------------------------------------------- about
BELIEFS = [
    ("Human First", "Every brief begins not with dimensions, but with understanding who will live inside the work. People are not the audience. They are the origin."),
    ("Collective Intelligence", "The atelier is a meeting point. Designers, clients, artisans and collaborators think together, because the best ideas are never the product of a single mind."),
    ("Cultural Depth", "Rooted in Italian design culture, we draw from history and craft, not from trends. Our work is grounded, but never static."),
    ("Conviction in Detail", "Nothing in a CASAVISION project is accidental. Every material, every object, every line is a position taken."),
    ("Vision for Longevity", "We design for the people who will inhabit a space in twenty years, not just the ones who commission it today."),
    ("Warmth & Rigour", "The care of a home and the precision of an atelier, always together. Emotion and craft are the same thing, seen differently."),
]


def about():
    body = f'''{header(False)}{menu(False)}
<main id="top">
  <section class="page-top tone-light" data-tone="light">
    <div class="wrap">
      <div class="grid intro-head about-head">
        <span class="label" data-r>About</span>
        <h1 class="intro-statement" data-r>CASAVISION is a creative atelier in Dubai with Italian design roots. Every project starts with one idea, and that idea runs through the space, the brand and the launch.</h1>
      </div>
      <div class="grid facts">
        <div class="fact" data-r><b>One team</b><p>Brand, space and activation, led by the same people.</p></div>
        <div class="fact" data-r style="--d:.06s"><b>From name to first store</b><p>Naming, identity, interior, opening.</p></div>
        <div class="fact" data-r style="--d:.12s"><b>Made from scratch</b><p>No templates. Every concept starts with research.</p></div>
      </div>
      <div class="grid about-media">
        <figure class="am-img" data-r><img src="assets/img/home/brand.webp" alt="CASAVISION brand image: a silhouette with blue flowers and the monogram" loading="lazy"></figure>
        <figure class="am-vid" data-r><video autoplay muted loop playsinline disablepictureinpicture disableremoteplayback x-webkit-airplay="deny" tabindex="-1" preload="none" poster="assets/video/about-poster.jpg" aria-label="A figure walking through a field of flowers at sunset"><source src="assets/video/about.mp4" type="video/mp4"></video></figure>
      </div>
    </div>
  </section>
  <section class="beliefs tone-dark" id="beliefs" data-tone="dark">
    <div class="wrap">
      <div class="grid sec-head">
        <span class="label" data-r>What we believe in</span>
        <h2 data-r>Design is not what you see. <em>It is what you feel inside it.</em></h2>
      </div>
      <div class="bel-grid">
{chr(10).join(f'        <div class="bel" data-r><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in BELIEFS)}
      </div>
    </div>
  </section>
  <section class="p-cta tone-light" data-tone="light">
    <div class="wrap"><div class="grid">
      <h2 data-r>Tell us about <em>your project</em></h2>
      <div class="pc-side" data-r><p>What you're launching, where and when. We reply within 24 hours.</p><div><a class="btn solid" href="index.html#contact">Discuss a project <i></i></a></div></div>
    </div></div>
  </section>
</main>
{footer(False)}</body>
</html>
'''
    return head("About CASAVISION — Creative atelier in Dubai",
                "CASAVISION is a creative atelier in Dubai with Italian design roots. One team for brand, space and activation.",
                "about.html", "assets/og/home.jpg") + body


# ---------------------------------------------------------------- project page
def project(i):
    p = P[i]
    nxt = P[(i + 1) % len(P)]
    gal = []
    for name, alt, cls in p["gallery"]:
        if name.startswith("@svg:"):
            base = os.path.join(ROOT, "assets/img", name.split(":", 1)[1])
            svg = open(base + ".svg", encoding="utf-8").read()
            mob = open(base + "-m.html", encoding="utf-8").read() if os.path.exists(base + "-m.html") else ""
            gal.append(f'        <figure class="pg-item {cls} pg-svg" data-r><div class="media"><div class="dg-d">{svg}</div>{mob}</div></figure>')
            continue
        if name.startswith("@video:"):
            v = name.split(":", 1)[1]
            gal.append(f'        <figure class="pg-item {cls}" data-r><div class="media"><video autoplay muted loop playsinline disablepictureinpicture disableremoteplayback x-webkit-airplay="deny" tabindex="-1" preload="none" poster="assets/video/{v}-poster.jpg" aria-label="{E(p["name"])}: {E(alt)}"><source src="assets/video/{v}.mp4" type="video/mp4"></video></div></figure>')
            continue
        gal.append(f'        <figure class="pg-item {cls}" data-r><div class="media"><img src="{img(p, name)}" alt="{E(p["name"])}: {E(alt)}" loading="lazy"></div></figure>')
    body = f'''{header(False)}{menu(False)}
<main id="top">
  <section class="cs-hero" data-tone="dark">
    <img class="cs-hero-img" src="{img(p, p['hero'])}" alt="{E(p['name'])}: {E(p['card_alt'])}" fetchpriority="high">
    <div class="cs-hero-in wrap">
      <span class="label cs-tag">{E(p['tag'])}</span>
      <h1 class="cs-title">{E(p['name'])}</h1>
      <p class="cs-line">{E(p['line'])}</p>
    </div>
  </section>

  <section class="cs-story tone-light" data-tone="light">
    <div class="wrap"><div class="grid cs-3">
      <div class="cs-col" data-r><span class="label">Brief</span><p>{E(p['brief'])}</p></div>
      <div class="cs-col" data-r style="--d:.06s"><span class="label">Idea</span><p>{E(p['idea'])}</p></div>
      <div class="cs-col" data-r style="--d:.12s"><span class="label">Result</span><p>{E(p['result'])}</p></div>
    </div></div>
  </section>

  <section class="p-gallery tone-light" data-tone="light">
    <div class="wrap"><div class="grid pg">
{chr(10).join(gal)}
    </div></div>
  </section>

  <section class="p-cta tone-light" data-tone="light">
    <div class="wrap"><div class="grid">
      <h2 data-r>Start a <em>similar project</em></h2>
      <div class="pc-side" data-r><p>What you're launching, where and when. We reply within 24 hours.</p><div><a class="btn solid" href="index.html#contact">Start a similar project <i></i></a></div></div>
    </div></div>
  </section>

  <a class="p-next" href="{nxt['slug']}.html" data-tone="dark">
    <img src="{img(nxt, nxt['card'])}" alt="" loading="lazy">
    <span class="pn-in wrap"><span class="label">Next project</span><span class="pn-title">{E(nxt['name'])}</span><span class="pn-line">{E(nxt['line'])}</span></span>
  </a>
</main>
{footer(False)}</body>
</html>
'''
    title = f"{p['name']} — {p['line'].replace('Concept · ', '')} | CASAVISION"
    desc = f"{p['name']}, a CASAVISION concept. {p['brief']} {p['idea']}"
    return head(title, desc, p["slug"] + ".html", f"assets/og/{p['slug']}.jpg") + body


def redirect(target):
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>CASAVISION</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="{SITE}{'' if target == 'index.html' else target}">
<meta http-equiv="refresh" content="0; url=../{target}">
<script>location.replace('../{target}' + location.hash);</script>
</head><body><a href="../{target}">CASAVISION</a></body></html>
'''


def page404():
    # old Wix addresses -> new pages; anything else shows a short not-found page
    return """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found | CASAVISION</title><meta name="robots" content="noindex">
<script>
(function () {
  var map = {
    "/about": "/about.html", "/portfolio": "/#projects", "/contact": "/#contact",
    "/english-privacy-policy": "/",
    "/portfolio-collections/my-portfolio/contemporary-homes": "/fragments-de-paris.html",
    "/portfolio-collections/my-portfolio/editorial-portraits": "/confesso-milano.html",
    "/portfolio-collections/my-portfolio/seasonal-lookbook": "/velvet-meadow.html",
    "/portfolio-collections/my-portfolio/branding-campaign": "/sliceit.html",
    "/portfolio-collections/my-portfolio/design-objects": "/sensorial-dive.html"
  };
  var path = location.pathname.replace(/\\/+$/, "").toLowerCase();
  var to = map[path];
  if (!to && path.indexOf("/portfolio") === 0) to = "/#projects";
  if (to) location.replace(to);
})();
</script>
<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#1c110c;color:#f1e9e0;font-family:Georgia,"Times New Roman",serif;text-align:center;padding:24px}a{color:#f1e9e0}p{font-family:Arial,sans-serif;font-size:15px;opacity:.8}</style>
</head><body><div><h1 style="font-weight:400;font-size:42px;letter-spacing:.06em;margin:0 0 12px">CASAVISION</h1><p>This page has moved.</p><p><a href="/">Go to the home page</a></p></div></body></html>
"""


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


def main():
    write(os.path.join(ROOT, "index.html"), home())
    write(os.path.join(ROOT, "about.html"), about())
    for i, p in enumerate(P):
        write(os.path.join(ROOT, p["slug"] + ".html"), project(i))
    for page in ["index.html"] + [p["slug"] + ".html" for p in P]:
        write(os.path.join(ROOT, "ru", page), redirect(page))
    write(os.path.join(ROOT, ".artifact", "index.html"), home(artifact=True))
    write(os.path.join(ROOT, "404.html"), page404())
    print("built")


if __name__ == "__main__":
    main()
