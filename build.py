"""Static site generator for the portfolio.

Edit data/site.json, then run:  python build.py
It writes index.html, projects/<slug>.html, sitemap.xml and 404.html.
No third-party packages are needed.
"""
import json
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).parent
DATA = json.loads((ROOT / "data" / "site.json").read_text(encoding="utf-8"))
S = DATA["site"]

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">')

ICONS = {
    "github": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 .5a12 12 0 0 0-3.8 23.4c.6.1.8-.3.8-.6v-2.1c-3.3.7-4-1.4-4-1.4-.6-1.4-1.4-1.8-1.4-1.8-1.1-.7.1-.7.1-.7 1.2.1 1.9 1.2 1.9 1.2 1.1 1.8 2.8 1.3 3.5 1 .1-.8.4-1.3.8-1.6-2.7-.3-5.5-1.3-5.5-5.9 0-1.3.5-2.4 1.2-3.2-.1-.3-.5-1.5.1-3.2 0 0 1-.3 3.3 1.2a11.5 11.5 0 0 1 6 0C17.3 4.6 18.3 5 18.3 5c.7 1.7.3 2.9.1 3.2.8.8 1.2 1.9 1.2 3.2 0 4.6-2.8 5.6-5.5 5.9.4.4.8 1.1.8 2.2v3.3c0 .3.2.7.8.6A12 12 0 0 0 12 .5Z"/></svg>',
    "linkedin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M20.4 20.5h-3.6v-5.6c0-1.3 0-3-1.8-3s-2.1 1.4-2.1 2.9v5.7H9.3V9h3.4v1.6h.1c.5-.9 1.6-1.8 3.4-1.8 3.6 0 4.3 2.4 4.3 5.5v6.2ZM5.3 7.4a2.1 2.1 0 1 1 0-4.2 2.1 2.1 0 0 1 0 4.2ZM7.1 20.5H3.5V9h3.6v11.5ZM22.2 0H1.8C.8 0 0 .8 0 1.7v20.6c0 .9.8 1.7 1.8 1.7h20.4c1 0 1.8-.8 1.8-1.7V1.7C24 .8 23.2 0 22.2 0Z"/></svg>',
    "download": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M12 3v12m0 0 5-5m-5 5-5-5M4 21h16"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M3 6h18v12H3zM3 7l9 6 9-6"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M5 12h14m-6-6 6 6-6 6"/></svg>',
    "sun": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><path stroke="currentColor" stroke-width="2" stroke-linecap="round" d="M12 2v2m0 16v2M4.9 4.9l1.4 1.4m11.4 11.4 1.4 1.4M2 12h2m16 0h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>',
    "moon": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" d="M21 13A9 9 0 1 1 11 3a7 7 0 0 0 10 10Z"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12Z"/><circle cx="12" cy="10" r="2.5" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
}


def head(title, desc, path, depth=0, image="assets/img/og-cover.png"):
    up = "../" * depth
    url = S["url"] + "/" + path
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="{e(S['name'])}">
<link rel="canonical" href="{e(url)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{e(url)}">
<meta property="og:image" content="{e(S['url'] + '/' + image)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0B1220">
<link rel="icon" href="{up}assets/img/favicon.svg" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="{up}assets/css/style.css">
<script>try{{var t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t;}}catch(_){{}}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def nav(depth=0):
    up = "../" * depth
    home = f"{up}index.html" if depth else ""
    links = [("About", "#about"), ("Skills", "#skills"), ("Projects", "#projects"), ("Experience", "#experience"),
             ("Certifications", "#certifications"), ("Contact", "#contact")]
    items = "".join(f'<li><a href="{home}{h}">{t}</a></li>' for t, h in links)
    return f"""<header class="nav" id="top">
  <div class="wrap nav-in">
    <a class="brand" href="{up}index.html" aria-label="Home"><span class="mono">ME</span><span>{e(S['name'])}</span></a>
    <nav aria-label="Main"><ul class="nav-links" id="navLinks">{items}</ul></nav>
    <div class="nav-actions">
      <button class="icon-btn" id="themeToggle" aria-label="Switch colour theme"><span class="i-sun">{ICONS['sun']}</span><span class="i-moon">{ICONS['moon']}</span></button>
      <a class="btn btn-sm" href="{up}{S['cv']}" download>{ICONS['download']}<span>CV</span></a>
      <button class="icon-btn menu-btn" id="menuBtn" aria-label="Open menu" aria-expanded="false" aria-controls="navLinks"><span></span><span></span></button>
    </div>
  </div>
</header>
"""


def footer(depth=0):
    up = "../" * depth
    return f"""<footer class="foot">
  <div class="wrap foot-in">
    <p>© 2026 {e(S['name'])} · Built with HTML, CSS and JavaScript</p>
    <p><a href="{e(S['github'])}" rel="noopener" target="_blank">GitHub</a> · <a href="{e(S['linkedin'])}" rel="noopener" target="_blank">LinkedIn</a> · <a href="#top">Back to top ↑</a></p>
  </div>
</footer>
<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Screenshot viewer" hidden>
  <button class="lb-close" aria-label="Close">×</button>
  <button class="lb-prev" aria-label="Previous">‹</button>
  <figure><img alt=""><figcaption></figcaption></figure>
  <button class="lb-next" aria-label="Next">›</button>
</div>
<script src="{up}assets/js/main.js" defer></script>
</body>
</html>
"""


def chips(items, cls="chip"):
    return "".join(f'<span class="{cls}">{e(x)}</span>' for x in items)


def project_card(p, depth=0):
    up = "../" * depth
    hl = "".join(f'<div><b>{e(h["value"])}</b><span>{e(h["label"])}</span></div>' for h in p["highlights"])
    return f"""<article class="card pcard reveal">
  <a class="pcard-img" href="{up}projects/{p['slug']}.html" aria-label="Open case study: {e(p['title'])}">
    <img src="{up}assets/img/{p['cover']}" alt="{e(p['title'])} dashboard" loading="lazy" width="1400" height="784">
    <span class="pcard-cat">{e(p['category'])}</span>
  </a>
  <div class="pcard-body">
    <h3><a href="{up}projects/{p['slug']}.html">{e(p['title'])}</a></h3>
    <p>{e(p['short'])}</p>
    <div class="pcard-hl">{hl}</div>
    <div class="chips">{chips(p['tools'][:5])}</div>
    <div class="pcard-links">
      <a class="link" href="{up}projects/{p['slug']}.html">Read case study {ICONS['arrow']}</a>
      <a class="link muted" href="{e(p['repo'])}" target="_blank" rel="noopener">{ICONS['github']} GitHub</a>
    </div>
  </div>
</article>"""


def index():
    st = "".join(f'<div class="stat reveal"><b class="num">{e(x["value"])}</b><span>{e(x["label"])}</span></div>' for x in S["stats"])
    ab = DATA["about"]
    interests = "".join(f"<li>{e(i)}</li>" for i in S["interests"])
    skills = "".join(f'<div class="card skill reveal"><h3>{e(g["group"])}</h3><div class="chips">{chips(g["items"])}</div></div>' for g in DATA["skills"])
    projects = "".join(project_card(p) for p in DATA["projects"])
    more = ""
    for m in DATA["more"]:
        img = f'<img src="assets/img/{m["img"]}" alt="{e(m["title"])}" loading="lazy" width="1312" height="731">' if m["img"] else '<div class="ph" aria-hidden="true">{ ML }</div>'
        more += f'<a class="card mcard reveal" href="{e(m["link"])}" target="_blank" rel="noopener">{img}<div><h3>{e(m["title"])}</h3><p>{e(m["text"])}</p><div class="chips">{chips(m["tags"], "chip chip-sm")}</div></div></a>'
    exp = ""
    for x in DATA["experience"]:
        pts = "".join(f"<li>{e(p)}</li>" for p in x["points"])
        exp += f'<div class="tl-item reveal"><div class="tl-dot"></div><div class="card"><div class="tl-head"><h3>{e(x["role"])}</h3><span class="date">{e(x["date"])}</span></div><p class="org">{e(x["org"])}</p><ul>{pts}</ul></div></div>'
    certs = "".join(f'<div class="card cert reveal"><span class="date">{e(c["date"])}</span><h3>{e(c["name"])}</h3><p>{e(c["org"])}{" · " + e(c["detail"]) if c["detail"] else ""}</p></div>' for c in DATA["certifications"])
    aw = DATA["award"]
    summary = "".join(f"<p>{e(p)}</p>" for p in ab["summary"])
    desc = f"{S['name']}: {S['title']}. Portfolio of data analytics, ETL and Power BI case studies."
    return head(f"{S['name']} | {S['title']}", desc, "") + nav() + f"""
<main id="main">
<section class="hero">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap hero-in">
    <div class="hero-text">
      <p class="eyebrow"><span class="pulse"></span>Open to Data Analyst & BI roles</p>
      <h1>{e(S['name'])}</h1>
      <p class="role">{e(S['title'])}</p>
      <p class="lead">{e(S['tagline'])}</p>
      <p class="sub">{e(S['intro'])}</p>
      <div class="btns">
        <a class="btn" href="{S['cv']}" download>{ICONS['download']}<span>Download CV</span></a>
        <a class="btn btn-ghost" href="{e(S['github'])}" target="_blank" rel="noopener">{ICONS['github']}<span>GitHub</span></a>
        <a class="btn btn-ghost" href="{e(S['linkedin'])}" target="_blank" rel="noopener">{ICONS['linkedin']}<span>LinkedIn</span></a>
      </div>
    </div>
    <a class="hero-shot reveal" href="projects/commercial-sales-intelligence.html" aria-label="Featured project: Commercial Sales Intelligence Dashboard">
      <img src="assets/img/sales-sales_overview.webp" alt="Sales dashboard built in Power BI" width="1312" height="734" fetchpriority="high">
      <span class="tag">Featured · Power BI</span>
    </a>
  </div>
  <div class="wrap stats">{st}</div>
</section>

<section id="about" class="sec">
  <div class="wrap">
    <p class="kicker">01 · About</p>
    <h2>From scattered spreadsheets to decisions</h2>
    <div class="about-grid">
      <div class="about-text reveal">{summary}<p>{e(ab['background'])}</p></div>
      <div class="about-side">
        <div class="card reveal"><h3>Education</h3><p class="strong">{e(ab['education']['degree'])}</p><p>{e(ab['education']['school'])}</p><span class="date">{e(ab['education']['date'])}</span></div>
        <div class="card reveal"><h3>What I enjoy working on</h3><ul class="ticks">{interests}</ul></div>
        <div class="card reveal"><h3>Looking for</h3><p>{e(ab['career'])}</p></div>
      </div>
    </div>
  </div>
</section>

<section id="skills" class="sec alt">
  <div class="wrap">
    <p class="kicker">02 · Skills</p>
    <h2>Technical skills, grouped by how I use them</h2>
    <div class="skills-grid">{skills}</div>
  </div>
</section>

<section id="projects" class="sec">
  <div class="wrap">
    <p class="kicker">03 · Featured projects</p>
    <h2>Case studies</h2>
    <p class="intro">Each project is written up as a case study: the business problem, the data, how it was cleaned and modeled, the KPIs and what the numbers say.</p>
    <div class="pgrid">{projects}</div>
    <h3 class="more-title">More work</h3>
    <div class="mgrid">{more}</div>
  </div>
</section>

<section id="experience" class="sec alt">
  <div class="wrap">
    <p class="kicker">04 · Experience</p>
    <h2>Where I have applied it</h2>
    <div class="timeline">{exp}</div>
  </div>
</section>

<section id="certifications" class="sec">
  <div class="wrap">
    <p class="kicker">05 · Certifications & training</p>
    <h2>Structured training in analytics and BI</h2>
    <div class="cgrid">{certs}</div>
    <div class="card award reveal"><span class="date">{e(aw['date'])}</span><h3>🏅 {e(aw['name'])}</h3><p>{e(aw['org'])}. {e(aw['detail'])}</p></div>
  </div>
</section>

<section id="contact" class="sec alt">
  <div class="wrap contact reveal">
    <p class="kicker">06 · Contact</p>
    <h2>Let's talk about your data</h2>
    <p class="intro">I'm open to Data Analyst and Business Intelligence opportunities. The fastest way to reach me is email or LinkedIn.</p>
    <div class="btns center">
      <a class="btn" href="mailto:{e(S['email'])}">{ICONS['mail']}<span>{e(S['email'])}</span></a>
      <a class="btn btn-ghost" href="{e(S['linkedin'])}" target="_blank" rel="noopener">{ICONS['linkedin']}<span>LinkedIn</span></a>
      <a class="btn btn-ghost" href="{e(S['github'])}" target="_blank" rel="noopener">{ICONS['github']}<span>GitHub</span></a>
    </div>
    <p class="loc">{ICONS['pin']} {e(S['location'])}</p>
  </div>
</section>
</main>
""" + footer()


def case(p, i):
    others = [q for q in DATA["projects"] if q["slug"] != p["slug"]]
    nxt = DATA["projects"][(i + 1) % len(DATA["projects"])]
    hl = "".join(f'<div class="stat"><b class="num">{e(h["value"])}</b><span>{e(h["label"])}</span></div>' for h in p["highlights"])
    objectives = "".join(f"<li>{e(o)}</li>" for o in p["objectives"])
    steps = "".join(f'<li class="step reveal"><span class="step-n">{n + 1:02d}</span><div><b>{e(s["step"])}</b><p>{e(s["text"])}</p></div></li>' for n, s in enumerate(p["etl"]))
    etl_img = (f'<figure class="shot reveal"><img src="../assets/img/{p["etl_image"]}" alt="ETL process diagram" loading="lazy" data-lb data-cap="ETL process diagram"></figure>'
               if p.get("etl_image") else "")
    kpis = "".join(f"<li>{e(k)}</li>" for k in p["kpis"])
    insights = "".join(f'<div class="card insight reveal"><span class="ins-n">{n + 1}</span><p>{e(t)}</p></div>' for n, t in enumerate(p["insights"]))
    gallery = "".join(f'<figure class="shot reveal"><img src="../assets/img/{f}" alt="{e(c)}" loading="lazy" data-lb data-cap="{e(c)}"><figcaption>{e(c)}</figcaption></figure>' for f, c in p["gallery"])
    desc = f"Case study: {p['title']}. {p['short']}"
    body = f"""
<main id="main" class="case">
<section class="case-hero">
  <div class="hero-bg" aria-hidden="true"></div>
  <div class="wrap">
    <a class="back link" href="../index.html#projects">← All projects</a>
    <p class="kicker">{e(p['category'])}</p>
    <h1>{e(p['title'])}</h1>
    <p class="lead">{e(p['short'])}</p>
    <div class="chips">{chips(p['tools'])}</div>
    <div class="btns"><a class="btn" href="{e(p['repo'])}" target="_blank" rel="noopener">{ICONS['github']}<span>View on GitHub</span></a></div>
    <div class="stats case-stats">{hl}</div>
    <p class="note">ⓘ {e(p['note'])}</p>
  </div>
</section>
<div class="wrap case-body">
  <aside class="toc" aria-label="On this page"><ol>
    <li><a href="#problem">Business problem</a></li><li><a href="#data">Dataset</a></li><li><a href="#etl">ETL & cleaning</a></li>
    <li><a href="#model">Data model</a></li><li><a href="#kpis">KPIs</a></li><li><a href="#insights">Insights</a></li><li><a href="#gallery">Dashboard</a></li></ol></aside>
  <div class="case-main">
    <section id="problem" class="block reveal"><h2>Business problem</h2><p>{e(p['problem'])}</p><h3>Objectives</h3><ul class="ticks">{objectives}</ul></section>
    <section id="data" class="block reveal"><h2>Dataset</h2><p>{e(p['dataset'])}</p></section>
    <section id="etl" class="block"><h2>ETL, cleaning & transformation</h2><ol class="steps">{steps}</ol>{etl_img}</section>
    <section id="model" class="block reveal"><h2>Data model</h2><p>{e(p['modeling'])}</p></section>
    <section id="kpis" class="block reveal"><h2>KPIs & metrics</h2><ul class="kpi-list">{kpis}</ul></section>
    <section id="insights" class="block"><h2>Key insights</h2><div class="insights">{insights}</div></section>
    <section id="gallery" class="block"><h2>Dashboard</h2><p class="muted">Click a screenshot to enlarge.</p><div class="gallery">{gallery}</div></section>
    <a class="card next reveal" href="{nxt['slug']}.html"><span>Next case study</span><b>{e(nxt['title'])} {ICONS['arrow']}</b></a>
  </div>
</div>
</main>
"""
    return head(f"{p['title']} | {S['name']}", desc, f"projects/{p['slug']}.html", 1, "assets/img/" + p["cover"]) + nav(1) + body + footer(1)


def write(path, text):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    print("wrote", path)


def main():
    write("index.html", index())
    for i, p in enumerate(DATA["projects"]):
        write(f"projects/{p['slug']}.html", case(p, i))
    urls = [S["url"] + "/"] + [f"{S['url']}/projects/{p['slug']}.html" for p in DATA["projects"]]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {S['url']}/sitemap.xml\n")
    page404 = (head(f"Page not found | {S['name']}", "Page not found", "404.html") + nav()
          + '<main id="main" class="sec"><div class="wrap center"><p class="kicker">404</p><h1>Page not found</h1><p class="intro">The page you are looking for does not exist.</p><div class="btns center"><a class="btn" href="/index.html">Back to home</a></div></div></main>' + footer())
    # 404 is served from any URL depth, so its links must be root-absolute
    for attr in ('href="', 'src="'):
        page404 = page404.replace(attr + 'assets/', attr + '/assets/').replace(attr + 'index.html', attr + '/index.html')
    page404 = page404.replace('href="#', 'href="/index.html#').replace('href="/index.html#top"', 'href="#top"').replace('href="/index.html#main"', 'href="#main"')
    write("404.html", page404)


if __name__ == "__main__":
    main()
