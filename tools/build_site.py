"""Write the static pages into site/.

Run from the portfolio-site folder (after build_images.py):
    tools/.venv/bin/python tools/build_site.py

All project text lives in PROJECTS below. Edit it here and re-run,
or edit the generated HTML in site/ directly if you prefer.
"""
import json, os
from html import escape as e

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
IMG = json.load(open(os.path.join(ROOT, "tools", "images.json")))

NAME = "Swaine D. Napier"
EMAIL = "swainedn@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/swaine-d-napier-90baa4246"
RESUME = None  # PLACEHOLDER: set to "resume.pdf" once you put your résumé PDF in site/

PROJECTS = [
    {
        "id": "sloped-pavilion", "title": "The Sloped Pavilion", "short": "Sloped Pavilion",
        "place": "Chinatown, Boston", "focus": "Site, space and program", "type": "Studio project",
        "hero": "pav-render", "hero_alt": "Axonometric render of the Sloped Pavilion on its Chinatown site", "hero_pos": "50% 50%", "tile": "pav-ground", "tile_pos": "50% 60%",
        "statement": "How can a pavilion take on a public library’s core jobs, restrooms and public gathering, at a much smaller scale?",
        "text": [
            "This project was a precursor to our studio’s library project. Early versions struggled to fit the community space and the restrooms together without one getting in the way of the other. In one scheme, restroom access sat under the stage and would disrupt audiences during performances. In another, the restrooms and performance area felt too separate.",
            "The final design lets people watch performances from every part of the pavilion, including the upper roof, and brings the restrooms and the performance space into one cohesive system.",
        ],
        "chapters": [
            {"title": "Process", "note": "Early schemes tested where the restrooms and the performance space should sit.",
             "figs": [("pav-study-1", "Study model, early scheme"), ("pav-study-2", "Study model, alternate scheme")]},
            {"title": "Plans and Sections", "note": "The final layout, with the stage and restrooms in one system.",
             "figs": [("pav-plan", "Plan of the final design with section cuts AA and BB"), ("pav-sections", "Sections AA and BB")]},
            {"title": "Models and Renders", "note": "A stage visible from every level, with the restrooms folded into the same system.",
             "figs": [("pav-render", "Axonometric render of the final pavilion"), ("pav-ground", "Model, ground level during a performance"), ("pav-balcony", "Model, view from above the crowd")]},
        ],
    },
    {
        "id": "chinatown-library", "title": "Chinatown Public Library", "short": "Chinatown Library",
        "place": "Chinatown, Boston", "focus": "Site, space and program", "type": "Studio project",
        "hero": "lib-view-1", "hero_alt": "Night view of the Chinatown Public Library with light projected across the facade and plaza", "hero_pos": "50% 40%", "tile": "lib-view-2", "tile_pos": "62% 50%",
        "statement": "Giving a small Chinatown lot the benefits of a full-size branch library by building thin and vertical.",
        "text": [
            "Many of Boston’s public libraries sit on large properties with plenty of greenery, and even branches in the city are usually given room for a courtyard.",
            "This site is small. The challenge was to offer a Chinatown library the same benefits as those other branches on a fraction of the land. The answer was to build thin and vertical.",
        ],
        "chapters": [
            {"title": "Site and Context", "note": "A narrow lot hemmed in by dense city blocks.",
             "figs": [("lib-ground", "Figure-ground of the site with the ground floor plan"), ("lib-context", "Axonometric in the surrounding blocks"), ("lib-shadows", "Shadow study of the site")]},
            {"title": "Plans and Sections", "note": "Library program stacked up instead of spread out.",
             "figs": [("lib-section", "Section perspective"), ("lib-plans-1", "Floor plans, sheet 1"), ("lib-plans-2", "Floor plans, sheet 2")]},
            {"title": "Models and Renders", "note": "The library from the street, by day and at night.",
             "figs": [("lib-view-2", "Street view toward the library"), ("lib-view-1", "Night view")]},
        ],
    },
    {
        "id": "fenway-housing", "title": "Residential Housing", "short": "Residential Housing",
        "place": "Fenway, Boston", "focus": "Urban housing", "type": "Studio project",
        "hero": "fen-court", "hero_alt": "Outdoor render of the shared courtyard under the housing block", "hero_pos": "50% 60%",
        "tile": "fen-secmodel", "tile_pos": "50% 55%",
        "statement": "A new housing type that helps tenants build community through large shared spaces inside the building.",
        "text": [
            "My goal for this project was to develop a new housing type that helps tenants build community, by bringing large open spaces into the interior of the building.",
            "The work began with a map of the Fenway and an analysis of its existing housing types.",
        ],
        # Layout follows the 2140 Final Board: site and research, the oblique with its
        # diagrams and numbers, plans and sections in pairs, then models and the three renders.
        "chapters": [
            {"title": "Site and Context", "note": "A map of the Fenway’s existing housing types, then the site itself.",
             "rows": [
                 {"lead": ("fen-site", "Site map, 1/32″ = 1′-0″")},
                 {"figs": [("fen-types", "Fenway housing types, mapped. With Edwarda Parkison"),
                           ("fen-typology", "Existing housing typologies. With Edwarda Parkison")], "cols": 2, "aspect": "4/3"},
             ]},
            {"title": "Process", "note": "Shared open spaces carved into the interior, from the first diagrams to the oblique.",
             "rows": [
                 {"split": {"main": ("fen-axon", "Oblique"),
                            "side": [
                                {"figs": [("fen-dia-1", "Concept diagram 1"), ("fen-dia-2", "Concept diagram 2"), ("fen-dia-3", "Concept diagram 3")], "cols": 3, "aspect": "1/1"},
                                {"figs": [("fen-pubpriv", "Public vs private space")], "cols": 1, "aspect": "1/1"},
                                {"stats": [("FAR", "1.64"), ("Units", "30"), ("Percent units", "60%"),
                                           ("GAF", "196,874 sq ft"), ("Site area", "120,182.7 sq ft"), ("Typical floor", "97,546.5")]},
                            ]}},
             ]},
            {"title": "Plans and Sections", "note": "The shared spaces carried through plans and sections, and the unit layouts.",
             "rows": [
                 {"figs": [("fen-ground", "Ground plan, 1/16″ = 1′-0″"), ("fen-floor", "Typical plan, 1/16″ = 1′-0″")], "cols": 2, "aspect": "1/1"},
                 {"figs": [("fen-sec-bb", "Section perspective BB, 1/16″ = 1′-0″"), ("fen-sec-aa", "Section AA, 1/16″ = 1′-0″")], "cols": 2, "aspect": "16/9"},
                 {"figs": [("fen-unit-1", "Room plan 1, 1/4″ = 1′-0″"), ("fen-unit-2", "Room plan 2, 1/4″ = 1′-0″"),
                           ("fen-unit-3", "Room plan 3, 1/4″ = 1′-0″"), ("fen-unit-4", "Room plan 4, 1/4″ = 1′-0″")], "cols": 4, "aspect": "1/1"},
             ]},
            {"title": "Models and Renders", "note": "The physical models, and the shared spaces in use.",
             "rows": [
                 {"lead": ("fen-secmodel", "Section model")},
                 {"figs": [("fen-secmodel-2", "Section model, second view"), ("fen-massmodel", "Massing model")], "cols": 2, "aspect": "4/3"},
                 {"figs": [("fen-elev", "Front elevation render"), ("fen-hall", "Hallway render"), ("fen-court", "Outdoor render")], "cols": 3, "aspect": "16/9"},
             ]},
        ],
    },
    {
        "id": "chelsea-park", "title": "Chelsea Street Bridge Park", "short": "Chelsea Street Bridge Park",
        "place": "Chelsea, Massachusetts", "focus": "Sustainable design", "type": "Studio project",
        "hero": "che-model-2", "hero_alt": "Physical model of Chelsea Street Bridge Park, with terraces and the creekside boardwalk", "hero_pos": "50% 70%", "tile": "che-model-3", "tile_pos": "50% 55%",
        "statement": "A creekside park designed for the Chelsea residents who have the most at stake and the least say.",
        "text": [
            "A park for three city-owned parcels at the Chelsea landing of the Chelsea Street Bridge, on Chelsea Creek. The stakeholder analysis found that Chelsea residents, an environmental-justice community a few hundred meters from the site, have the most at stake and the least say over what happens to it.",
            "The design answers with lawn terraces, a boardwalk along the creek and a splash pad that turns into a stage when the jets are off. Paths and the boardwalk sit above the projected 2070 storm flood level.",
        ],
        "chapters": [
            {"title": "Site and Context", "note": "Who has power over the site, who has the most at stake, and what stands between residents and the creek.",
             "figs": [("che-stake", "Stakeholder network"), ("che-barriers", "Barriers to access"), ("che-context", "Site plan, 1\u00a0in\u00a0=\u00a0100\u00a0ft")]},
            {"title": "Process", "note": "A first zoning of the park, drawn over an aerial photo.",
             "figs": [("che-bubble", "Bubble diagram")]},
            {"title": "Plans and Sections", "note": "Terraces, stage and boardwalk, set above the projected 2070 storm level. A family’s splash day and an evening show, traced hour by hour.",
             "figs": [("che-plan", "Site plan, 1\u00a0in\u00a0=\u00a040\u00a0ft"), ("che-section", "Section A-A, projected from plan"), ("che-family", "A family with small kids: splash day, water on"), ("che-show", "A group headed to a performance: water off")]},
            {"title": "Models and Renders", "note": "The park as a styled axonometric and as a physical model.",
             "figs": [("che-axon", "Axonometric"), ("che-model-1", "Physical model, boardwalk and terraces"), ("che-model-2", "Physical model, overall view"), ("che-model-3", "Physical model from above")]},
        ],
    },
    {
        "id": "revit-samples", "title": "Revit Samples", "short": "Revit Samples",
        "place": "Detroit, Michigan", "focus": "Construction documents", "type": "Drawing set",
        "hero": "rev-a102", "sheet": True, "tile": "rev-a102",
        "statement": "Construction-document floor plans for a Detroit brownstone, drawn in Revit.",
        "text": ["Level 1 and Level 2 floor plans drawn in Revit from a design by Richard Fowler. The sheet includes dimensions, room areas and a room legend."],
        "chapters": [
            {"title": "Sheets", "note": "One sheet with room areas and a legend, one rendered.",
             "rows": [{"figs": [("rev-a101", "Sheet A101, plan with room areas and legend"),
                                ("rev-a102", "Sheet A102, rendered floor plan, 1/8″ = 1′-0″")], "cols": 2, "aspect": "auto"}]},
        ],
        "hero_cap": "Sheet A102, rendered floor plan, 1/8″ = 1′-0″",
    },
]
FEATURE = "chelsea-park"


def srcset(key, prefix):
    m = IMG[key]
    parts = [f"{prefix}img/{key}-{w}.webp {m['sizes'][w] if isinstance(m['sizes'], dict) else w}w" for w in m["sizes"]]
    largest = max(int(w) for w in m["sizes"])
    if m["w"] > largest * 1.05:
        parts.append(f"{prefix}img/{key}-full.webp {m['w']}w")
    return ", ".join(parts)


def default_src(key, prefix, want=1600):
    sizes = sorted(int(w) for w in IMG[key]["sizes"])
    pick = max([w for w in sizes if w <= want] or sizes)
    return f"{prefix}img/{key}-{pick}.webp"


def img(key, prefix, alt, sizes, lazy=True, style="", cls=""):
    m = IMG[key]
    h = round(m["h"] * 1600 / m["w"])
    attrs = [
        f'src="{default_src(key, prefix)}"',
        f'srcset="{srcset(key, prefix)}"',
        f'sizes="{sizes}"',
        f'width="1600" height="{h}"',
        f'alt="{e(alt)}"',
    ]
    attrs.append('loading="lazy" decoding="async"' if lazy else 'fetchpriority="high"')
    if style:
        attrs.append(f'style="{style}"')
    if cls:
        attrs.append(f'class="{cls}"')
    return "<img " + " ".join(attrs) + ">"


def head(title, desc, prefix, preload=None):
    pre = ""
    if preload:
        pre = f'\n<link rel="preload" as="image" href="{default_src(preload, prefix)}" imagesrcset="{srcset(preload, prefix)}" imagesizes="(min-width: 1320px) 1240px, 94vw" fetchpriority="high">'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0c0c0c">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<link rel="preload" href="{prefix}fonts/instrument-sans.woff2" as="font" type="font/woff2" crossorigin>{pre}
<link rel="icon" href="data:,">
<link rel="stylesheet" href="{prefix}css/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="wrap">
  <header class="top">
    <a class="mark" href="{prefix}index.html" translate="no">{NAME}</a>
    <nav aria-label="Main">
      <a href="{prefix}index.html#work">Work</a>
      <a class="hide-sm" href="{prefix}index.html#about">About</a>
      <a class="pill dark" href="{prefix}index.html#contact">Get in Touch</a>
    </nav>
  </header>
"""


def foot(prefix, viewer=False):
    v = ""
    if viewer:
        v = """
<dialog class="viewer" id="viewer" aria-label="Drawing viewer">
  <div class="in">
    <div class="bar">
      <span class="count" aria-live="polite"></span>
      <span class="cap"></span>
      <button type="button" class="ghost" data-act="prev" aria-label="Previous drawing">←</button>
      <button type="button" class="ghost" data-act="next" aria-label="Next drawing">→</button>
      <button type="button" class="ghost" data-act="zoom" aria-pressed="false">Zoom</button>
      <button type="button" data-act="close">Close</button>
    </div>
    <div class="stage"><img alt=""></div>
  </div>
</dialog>
<script src="%sjs/viewer.js" defer></script>""" % prefix
    return f"""  <footer class="site">
    <span>© 2026 {NAME}</span>
    <a href="mailto:{EMAIL}">{EMAIL}</a>
  </footer>
</div>{v}
</body>
</html>
"""


def contact_block():
    resume = (f'<a href="{RESUME}">Download PDF</a>' if RESUME else
              '<!-- PLACEHOLDER: résumé. Put your PDF in site/ and link it here -->\n'
              '        <span class="placeholder">Résumé PDF coming soon</span>')
    return f"""
    <section class="contact" id="contact" aria-labelledby="contact-h">
      <h2 class="h-section" id="contact-h">Hiring Interns? Let’s Talk.</h2>
      <dl>
        <dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd>
        <dt>LinkedIn</dt><dd><a href="{LINKEDIN}" rel="noopener">swaine-d-napier</a></dd>
        <dt>Résumé</dt><dd>
        {resume}
        </dd>
      </dl>
    </section>"""


def build_home():
    p = ""
    chelsea = next(x for x in PROJECTS if x["id"] == FEATURE)
    order = [chelsea] + [x for x in PROJECTS if x["id"] != FEATURE]
    tiles = []
    for x in order:
        feat = x["id"] == FEATURE
        cls = "tile" + (" feat" if feat else "") + (" sheet" if x.get("sheet") else "")
        sizes = "(min-width: 1320px) 640px, (min-width: 961px) 48vw, (min-width: 641px) 94vw, 94vw" if feat else \
                "(min-width: 1320px) 320px, (min-width: 961px) 24vw, (min-width: 641px) 47vw, 94vw"
        style = f"object-position:{x['tile_pos']}" if x.get("tile_pos") else ""
        tiles.append(f"""      <a class="{cls}" href="projects/{x['id']}.html">
        {img(x['tile'], p, '', sizes, style=style)}
        <span class="lab"><span>{e(x['short'])}</span><span>{e(x['place'])}</span></span>
      </a>""")
    index = "\n".join(f"""      <li><a href="projects/{x['id']}.html"><strong>{e(x['title'])}</strong><span>{e(x['place'])}</span><span>{e(x['focus'])}</span></a></li>""" for x in PROJECTS)

    html = head(f"{NAME}, Architecture Portfolio",
                "Architecture portfolio of Swaine D. Napier, architecture student at Northeastern University: a pavilion and a library in Boston’s Chinatown, Fenway housing, and Chelsea Street Bridge Park.",
                p, preload="che-model-1")
    html += f"""
  <main id="main">
    <section class="hero" aria-labelledby="hero-h">
      {img('che-model-1', p, 'Physical model of Chelsea Street Bridge Park, with the boardwalk and terraces along the creek', '(min-width: 1320px) 1240px, 94vw', lazy=False)}
      <div class="copy">
        <h1 class="h-display" id="hero-h" translate="no">{NAME}</h1>
        <p>Architecture student at Northeastern University. Studio work and side projects, from site analysis to physical models.</p>
        <a class="pill white" href="#work">See the Work</a>
      </div>
    </section>

    <section class="about" id="about" aria-labelledby="about-h">
      <div>
        <h2 class="label" id="about-h">About</h2>
        <p class="lead">I’m a full-time architecture student at Northeastern University. My projects move from site and stakeholder analysis to program, plans, sections and physical models.</p>
        <p>I’m looking for architecture and design internships.</p>
      </div>
      <dl class="facts">
        <div><dt>Studying</dt><dd>Architecture, Northeastern University</dd></div>
        <div><dt>Focus</dt><dd>Site, space and program; urban housing</dd></div>
        <div><dt>Tools</dt><dd>Rhino, Revit, Adobe Creative Suite</dd></div>
        <div><dt>Looking for</dt><dd>Architecture and design internships</dd></div>
      </dl>
    </section>

    <section id="work" aria-labelledby="work-h">
      <div class="work-head">
        <h2 class="h-section" id="work-h">Selected Work</h2>
        <p>A set of Revit drawings and 4 studio projects, from site analysis to built models.</p>
      </div>
      <div class="bento">
{chr(10).join(tiles)}
      </div>
      <h3 class="visually-hidden">All projects by name</h3>
      <ul class="index">
{index}
      </ul>
    </section>
{contact_block()}
  </main>

"""
    html += foot(p)
    open(os.path.join(SITE, "index.html"), "w").write(html)


def fig(key, cap, n, prefix, lead=False, cols=3):
    m = IMG[key]
    photo = m["kind"] == "photo"
    desk = {1: "620px", 2: "620px", 3: "400px", 4: "300px"}[cols]
    vw = {1: "32vw", 2: "47vw", 3: "30vw", 4: "23vw"}[cols]
    sizes = "(min-width: 1320px) 1240px, 94vw" if lead else \
            f"(min-width: 1320px) {desk}, (min-width: 961px) {vw}, (min-width: 641px) 46vw, 94vw"
    cls = "fig" + (" lead" if lead else "")
    link_cls = "fig-link" + (" photo" if photo else "")
    full = f"{prefix}img/{key}-full.webp"
    return f"""        <figure class="{cls}">
          <a class="{link_cls}" href="{full}" data-fig data-cap="Fig. {n}  {e(cap)}" data-alt="{e(cap)}" aria-label="Open full screen: {e(cap)}">
            {img(key, prefix, cap, sizes)}
          </a>
          <figcaption><b>Fig. {n}</b><span>{e(cap)}</span></figcaption>
        </figure>"""


def chapter_html(k, c, body):
    return f"""
    <section class="chapter" id="ch-{k+1}" aria-labelledby="ch-{k+1}-h">
      <div class="ch-head">
        <span class="ch-num" aria-hidden="true">{k+1:02d}</span>
        <div>
          <h2 class="h-section" id="ch-{k+1}-h"><span class="visually-hidden">{k+1:02d} </span>{e(c['title'])}</h2>
          <p>{e(c['note'])}</p>
        </div>
      </div>
{body}
    </section>"""


def render_rows(rows, counter, p):
    """Board-style layout. Row kinds: lead, figs (with cols/aspect), split, stats."""
    out = []
    for r in rows:
        if "lead" in r:
            counter[0] += 1
            out.append(fig(r["lead"][0], r["lead"][1], counter[0], p, lead=True))
        elif "figs" in r:
            cols = r.get("cols", len(r["figs"]))
            ar = r.get("aspect", "4/3")
            items = []
            for key, cap in r["figs"]:
                counter[0] += 1
                items.append(fig(key, cap, counter[0], p, cols=min(cols, 4)))
            cls = f"supports c{cols}" + (" natural" if ar == "auto" else "")
            style = "" if ar == "auto" else f' style="--ar: {ar.replace("/", " / ")}"'
            out.append(f"""      <div class="{cls}"{style}>
{chr(10).join(items)}
      </div>""")
        elif "split" in r:
            sp = r["split"]
            counter[0] += 1
            main = fig(sp["main"][0], sp["main"][1], counter[0], p, cols=2).replace('class="fig"', 'class="fig main"', 1)
            side = render_rows(sp["side"], counter, p)
            out.append(f"""      <div class="split">
{main}
        <div class="side">
{side}
        </div>
      </div>""")
        elif "stats" in r:
            dl = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in r["stats"])
            out.append(f"""      <dl class="stats" aria-label="{e(r.get('label', 'Project numbers'))}">{dl}</dl>""")
    return "\n".join(out)


def build_project(i, x):
    p = "../"
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    chips = f'<div class="chips"><span>{e(x["place"])}</span><span>{e(x["focus"])}</span><span>{e(x["type"])}</span></div>'
    n = 0
    if x.get("sheet"):
        n = 1
        hero = f"""
    <figure class="p-hero sheet">
      <a class="fig-link" href="{p}img/{x['hero']}-full.webp" data-fig data-cap="Fig. 1  {e(x['hero_cap'])}" data-alt="{e(x['hero_cap'])}" aria-label="Open full screen: {e(x['hero_cap'])}">
        {img(x['hero'], p, x['hero_cap'], '(min-width: 1320px) 1240px, 94vw', lazy=False)}
      </a>
    </figure>
    <div class="sheet-title">
      <h1 class="h-display">{e(x['title'])}</h1>
      {chips}
    </div>"""
    else:
        hero = f"""
    <section class="p-hero" aria-labelledby="title">
      {img(x['hero'], p, x['hero_alt'], '(min-width: 1320px) 1240px, 94vw', lazy=False, style=f"object-position:{x.get('hero_pos', '50% 50%')}")}
      <div class="title">
        <h1 class="h-display" id="title">{e(x['title'])}</h1>
        {chips}
      </div>
    </section>"""

    contents = ""
    if x["chapters"]:
        contents = '<ol class="contents" aria-label="Chapters">' + "".join(
            f'<li><a href="#ch-{k+1}"><span>{k+1:02d}</span><b>{e(c["title"])}</b></a></li>' for k, c in enumerate(x["chapters"])) + "</ol>"

    chapters = []
    for k, c in enumerate(x["chapters"]):
        if "rows" in c:
            counter = [n]
            body = render_rows(c["rows"], counter, p)
            n = counter[0]
            chapters.append(chapter_html(k, c, body))
            continue
        figs = c["figs"]
        n += 1
        lead = fig(figs[0][0], figs[0][1], n, p, lead=True)
        extra = figs[1:]
        k_n = len(extra)
        cols = 1 if k_n == 1 else (k_n if k_n <= 4 else (4 if k_n % 4 in (0, 3) else 3))
        rest = []
        for key, cap in extra:
            n += 1
            rest.append(fig(key, cap, n, p, cols=cols))
        if k_n == 1 and IMG[extra[0][0]]["w"] / IMG[extra[0][0]]["h"] <= 2.3:
            # one supporting drawing sits beside the lead, like a board
            body = f"""      <div class="board-pair">
{lead}
        <div class="supports">
{rest[0]}
        </div>
      </div>"""
        else:
            cls = "supports solo" if k_n == 1 else f"supports c{cols}"
            if k_n > 1 and all(IMG[k]["w"] / IMG[k]["h"] < 0.9 for k, _ in extra):
                cls += " portrait"
            body = lead + (f"""
      <div class="{cls}">
{chr(10).join(rest)}
      </div>""" if rest else "")
        chapters.append(chapter_html(k, c, body))

    facts = f"""<dl class="facts">
          <div><dt>Location</dt><dd>{e(x['place'])}</dd></div>
          <div><dt>Focus</dt><dd>{e(x['focus'])}</dd></div>
          <div><dt>Type</dt><dd>{e(x['type'])}</dd></div>
        </dl>"""
    body_text = "".join(f"<p>{e(t)}</p>" for t in x["text"])
    nxt_style = "" if nxt.get("sheet") else f' style="object-position:{nxt.get("hero_pos", "50% 50%")}"'
    nxt_img = img(nxt["hero"], p, "", "(min-width: 1320px) 1240px, 94vw")
    if nxt_style:
        nxt_img = nxt_img.replace("<img ", f"<img{nxt_style} ", 1)

    html = head(f"{x['title']} | {NAME}", x["statement"], p, preload=x["hero"])
    html += f"""
  <main id="main">
    <p class="crumb"><a class="pill line" href="{p}index.html#work">All Work</a></p>
{hero}

    <section class="brief" aria-label="Design question">
      <p class="statement">{e(x['statement'])}</p>
      <div class="brief-grid">
        <div class="body">{body_text}</div>
        <div>
        {facts}
        {contents}
        </div>
      </div>
    </section>
{''.join(chapters)}

    <a class="next{' sheet' if nxt.get('sheet') else ''}" href="{nxt['id']}.html">
      {nxt_img}
      <span class="nx"><span>Next Project</span><strong>{e(nxt['title'])}</strong></span>
    </a>
  </main>

"""
    html += foot(p, viewer=True)
    open(os.path.join(SITE, "projects", f"{x['id']}.html"), "w").write(html)


if __name__ == "__main__":
    os.makedirs(os.path.join(SITE, "projects"), exist_ok=True)
    build_home()
    for i, x in enumerate(PROJECTS):
        build_project(i, x)
    print("built", 1 + len(PROJECTS), "pages")
