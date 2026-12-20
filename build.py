#!/usr/bin/env python3
"""Builds mehmet.akcin.net in English, Turkish, Spanish (Colombia) and Portuguese (Brazil).

Sources
  src/home/NN-name.html    English homepage, one file per section, joined in name order
  src/home/NN-name.py      that section's translations (en -> tr, es, pt), optional
  content/posts/<id>/      meta.json + en.html, tr.html, es.html, pt.html

Output (committed; GitHub Pages serves it as-is, .nojekyll)
  /, /tr/, /es/, /pt/                   homepages
  /blog/, /tr/blog/, /es/blog/, /pt/blog/  blog indexes
  /<lang>/blog/<slug>/                  posts
  feed.xml per language, sitemap.xml, robots.txt, llms.txt, llms-full.txt, 404.html, og images
"""
import base64, hashlib, html, json, os, re, shutil, sys, datetime as dt
from email.utils import format_datetime
from content import journal, talks, press, projects, profile, navigation, upstream
UPSTREAM = upstream.load()
PROJ = projects.load()

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://mehmet.akcin.net"
sys.path.insert(0, os.path.join(ROOT, "src"))

HOME_DIR = os.path.join(ROOT, "src", "home")

def load_home():
    """Join the section files into the English page and collect their translation rows."""
    names = sorted(f[:-5] for f in os.listdir(HOME_DIR) if f.endswith(".html"))
    page, rows = "", []
    for n in names:
        with open(os.path.join(HOME_DIR, n + ".html"), encoding="utf-8") as f:
            part = f.read()
        page += part
        py = os.path.join(HOME_DIR, n + ".py")
        if os.path.exists(py):
            ns = {}
            with open(py, encoding="utf-8") as f:
                exec(compile(f.read(), py, "exec"), ns)
            for r in ns["T"]:
                if len(r) != 4:
                    raise SystemExit(f"{n}.py: row needs 4 strings (en, tr, es, pt): {r[0][:60]!r}")
                if r[0] not in part:
                    raise SystemExit(f"{n}.py: English text not found in {n}.html: {r[0][:80]!r}")
                rows.append(r)
    return page, rows


import importlib.util as _ilu
_spec = _ilu.spec_from_file_location("privacy", os.path.join(os.path.dirname(os.path.abspath(__file__)), "content", "privacy.py"))
_pm = _ilu.module_from_spec(_spec); _spec.loader.exec_module(_pm)
PRIVACY, PRIVACY_UPDATED, PRIVACY_UPDATED_LABEL = _pm.PRIVACY, _pm.UPDATED, _pm.UPDATED_LABEL

def flag(code):
    if code == "us":
        stripes = "".join(f'<rect y="{i*20/13:.3f}" width="30" height="{20/13:.3f}" fill="#b22234"/>' for i in range(0, 13, 2))
        return f'<svg viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#fff"/>{stripes}<rect width="12" height="10.77" fill="#3c3b6e"/></svg>'
    if code == "tr":
        import math
        cx, cy, R, r = 17.4, 10, 2.35, 0.95
        pts = []
        for k in range(10):
            a = math.pi / 2 + k * math.pi / 5
            rad = R if k % 2 == 0 else r
            pts.append(f"{cx + rad*math.cos(a+math.pi/2):.2f},{cy - rad*math.sin(a+math.pi/2):.2f}")
        return ('<svg viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#e30a17"/>'
                '<circle cx="11.2" cy="10" r="5" fill="#fff"/><circle cx="12.45" cy="10" r="4" fill="#e30a17"/>'
                f'<polygon points="{" ".join(pts)}" fill="#fff"/></svg>')
    if code == "co":
        return ('<svg viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="10" fill="#fcd116"/>'
                '<rect y="10" width="30" height="5" fill="#003893"/><rect y="15" width="30" height="5" fill="#ce1126"/></svg>')
    if code == "br":
        return ('<svg viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#009c3b"/>'
                '<polygon points="15,2.2 27.6,10 15,17.8 2.4,10" fill="#ffdf00"/><circle cx="15" cy="10" r="4.3" fill="#002776"/>'
                '<path d="M11 9.3c2.6-.6 5.6-.2 8 1" stroke="#fff" stroke-width=".7" fill="none"/></svg>')

LANGS = {
    "en": dict(prefix="/",    html="en",    hreflang=["en"],          og="en_US", name="English",   short="EN", flag="us", idx=1),
    "tr": dict(prefix="/tr/", html="tr",    hreflang=["tr"],          og="tr_TR", name="Türkçe",    short="TR", flag="tr", idx=2),
    "es": dict(prefix="/es/", html="es-CO", hreflang=["es-CO", "es"], og="es_CO", name="Español",   short="ES", flag="co", idx=3),
    "pt": dict(prefix="/pt/", html="pt-BR", hreflang=["pt-BR", "pt"], og="pt_BR", name="Português", short="PT", flag="br", idx=4),
}
ORDER = ["en", "tr", "es", "pt"]

UI = {
    "en": dict(nav_aria="Main", tools="Tools", press="Press &amp; talks", booknav="Book time", blog="Blog", writing="Latest writing", allposts="All posts →", read="Read →", minread="{n} min read",
               by="By Mehmet Akcin", sources="Sources", alsoin="Also available in", home="Home", back="← mehmet.akcin.net",
               blog_title="DNS, Networks and AI | Mehmet Akcin", blog_h="Blog", blog_intro="Notes on internet infrastructure, security, data centers and building a company in the Americas. Each post is in English, Turkish, Spanish and Portuguese.",
               empty="First posts are on the way.", rss="RSS feed", share="Share", copy="Copy link", copied="Link copied",
               book="book_time() →", updated="Updated", published="Published", toc="On this page",
               day="Day", night="Night", theme_aria="Switch between day and night mode", lang_aria="Choose language",
               nf_title="Page not found", nf_body="This page does not exist, or it moved.", foot="hand-built HTML · cookie-free analytics"),
    "tr": dict(nav_aria="Ana menü", tools="Araçlar", press="Basın", booknav="Randevu al", blog="Blog", writing="Son yazılar", allposts="Tüm yazılar →", read="Oku →", minread="{n} dk okuma",
               by="Yazan: Mehmet Akcin", sources="Kaynaklar", alsoin="Diğer diller", home="Ana sayfa", back="← mehmet.akcin.net",
               blog_title="DNS, Ağlar ve Yapay Zekâ | Mehmet Akcin", blog_h="Blog", blog_intro="İnternet altyapısı, güvenlik, veri merkezleri ve Amerika kıtasında girişimcilik üzerine notlar. Her yazı İngilizce, Türkçe, İspanyolca ve Portekizce yayımlanır.",
               empty="İlk yazılar yolda.", rss="RSS akışı", share="Paylaş", copy="Bağlantıyı kopyala", copied="Bağlantı kopyalandı",
               book="randevu_al() →", updated="Güncellendi", published="Yayımlandı", toc="Bu sayfada",
               day="Gündüz", night="Gece", theme_aria="Gündüz ve gece modu arasında geçiş yap", lang_aria="Dil seçin",
               nf_title="Sayfa bulunamadı", nf_body="Bu sayfa yok ya da taşındı.", foot="elle kodlanmış HTML · çerezsiz istatistik"),
    "es": dict(nav_aria="Principal", tools="Herramientas", press="Prensa", booknav="Agendar", blog="Blog", writing="Lo más reciente", allposts="Todos los artículos →", read="Leer →", minread="{n} min de lectura",
               by="Por Mehmet Akcin", sources="Fuentes", alsoin="También disponible en", home="Inicio", back="← mehmet.akcin.net",
               blog_title="DNS, redes e IA | Mehmet Akcin", blog_h="Blog", blog_intro="Notas sobre infraestructura de internet, seguridad, data centers y emprender en las Américas. Cada artículo se publica en inglés, turco, español y portugués.",
               empty="Los primeros artículos vienen en camino.", rss="Feed RSS", share="Compartir", copy="Copiar enlace", copied="Enlace copiado",
               book="agendar_reunión() →", updated="Actualizado", published="Publicado", toc="En esta página",
               day="Día", night="Noche", theme_aria="Cambiar entre modo día y modo noche", lang_aria="Elegir idioma",
               nf_title="Página no encontrada", nf_body="Esta página no existe o se movió.", foot="HTML hecho a mano · estadísticas sin cookies"),
    "pt": dict(nav_aria="Principal", tools="Ferramentas", press="Imprensa", booknav="Agendar", blog="Blog", writing="Textos recentes", allposts="Todos os textos →", read="Ler →", minread="{n} min de leitura",
               by="Por Mehmet Akcin", sources="Fontes", alsoin="Também disponível em", home="Início", back="← mehmet.akcin.net",
               blog_title="DNS, redes e IA na prática | Mehmet Akcin", blog_h="Blog", blog_intro="Notas sobre infraestrutura da internet, segurança, data centers e empreender nas Américas. Cada texto é publicado em inglês, turco, espanhol e português.",
               empty="Os primeiros textos estão a caminho.", rss="Feed RSS", share="Compartilhar", copy="Copiar link", copied="Link copiado",
               book="agendar_conversa() →", updated="Atualizado", published="Publicado", toc="Nesta página",
               day="Dia", night="Noite", theme_aria="Alternar entre modo dia e modo noite", lang_aria="Escolher idioma",
               nf_title="Página não encontrada", nf_body="Esta página não existe ou mudou de lugar.", foot="HTML feito à mão · estatísticas sem cookies"),
}

MONTHS = {
    "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
    "tr": ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"],
    "es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
    "pt": ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"],
}
def fdate(d, l):
    m = MONTHS[l][d.month - 1]
    return {"en": f"{m} {d.day}, {d.year}", "tr": f"{d.day} {m} {d.year}", "es": f"{d.day} de {m} de {d.year}", "pt": f"{d.day} de {m} de {d.year}"}[l]

esc = html.escape
def url(path): return SITE + path

# ---------------------------------------------------------------- posts
def load_posts():
    out = []
    pdir = os.path.join(ROOT, "content", "posts")
    if not os.path.isdir(pdir): return out
    for pid in sorted(os.listdir(pdir)):
        d = os.path.join(pdir, pid)
        with open(os.path.join(d, "meta.json"), encoding="utf-8") as f:
            meta = json.load(f)
        if meta.get("draft"): continue
        post = dict(id=pid, date=dt.date.fromisoformat(meta["date"]), updated=dt.date.fromisoformat(meta.get("updated", meta["date"])),
                    sources=meta.get("sources", []), langs={})
        for l in ORDER:
            m = meta["langs"][l]
            with open(os.path.join(d, f"{l}.html"), encoding="utf-8") as f:
                body = f.read().strip()
            words = len(re.sub(r"<[^>]+>", " ", body).split())
            post["langs"][l] = dict(m, body=body, path=f"{LANGS[l]['prefix']}blog/{m['slug']}/", minutes=max(1, round(words / 220)))
        out.append(post)
    out.sort(key=lambda p: p["date"], reverse=True)
    return out

# ---------------------------------------------------------------- shared fragments
def alternates(paths):
    """paths: {lang: path}. Returns hreflang link tags."""
    out = []
    for l in ORDER:
        for h in LANGS[l]["hreflang"]:
            out.append(f'<link rel="alternate" hreflang="{h}" href="{url(paths[l])}">')
    out.append(f'<link rel="alternate" hreflang="x-default" href="{url(paths["en"])}">')
    return "\n".join(out)

def og_alts(l):
    return "\n".join(f'<meta property="og:locale:alternate" content="{LANGS[o]["og"]}">' for o in ORDER if o != l)

def lang_switch(l, paths):
    me = LANGS[l]
    items = []
    for o in ORDER:
        L = LANGS[o]
        cur = ' aria-current="page"' if o == l else ""
        items.append(f'<li><a href="{paths[o]}" hreflang="{L["html"]}" lang="{L["html"]}" data-l="{o}"{cur}><span class="fl">{flag(L["flag"])}</span>{L["name"]}<small>{L["short"]}</small></a></li>')
    return (f'<details class="lang"><summary><span class="vh">{UI[l]["lang_aria"]}: </span><span class="fl" aria-hidden="true">{flag(me["flag"])}</span>'
            f'<span class="lcode">{me["short"]}</span></summary><ul>{"".join(items)}</ul></details>')

import subprocess as _sp
from zoneinfo import ZoneInfo as _ZI
def build_timestamp():
    """Use a supplied build epoch for repeatable output; default to current UTC."""
    value = os.environ.get("SOURCE_DATE_EPOCH")
    if value is None:
        return dt.datetime.now(dt.timezone.utc)
    try:
        epoch = int(value)
        if epoch < 0:
            raise ValueError("negative epoch")
        return dt.datetime.fromtimestamp(epoch, dt.timezone.utc)
    except (ValueError, OverflowError, OSError):
        raise SystemExit("SOURCE_DATE_EPOCH must be a valid non-negative Unix timestamp")


BUILD_TIME = build_timestamp()
BUILD_DATE = BUILD_TIME.date()
try:
    _n = int(_sp.run(["git", "rev-list", "--count", "HEAD"], cwd=os.path.dirname(os.path.abspath(__file__)), capture_output=True, text=True).stdout.strip() or 0)
except Exception:
    _n = 0
VERSION = f"v1.{_n + 1}"
UPDATED_WORD = {"en": "updated", "tr": "güncellendi", "es": "actualizado", "pt": "atualizado"}

def build_info(l):
    iso = BUILD_TIME.isoformat(timespec="minutes")
    shown = BUILD_TIME.strftime("%Y-%m-%d %H:%M") + " UTC"
    return f'<span class="buildinfo">{UPDATED_WORD[l]} <time datetime="{iso}">{shown}</time> · {VERSION}</span>'

def foot_langs(paths):
    return '<span class="footlangs">' + "".join(
        f'<a href="{paths[o]}" hreflang="{LANGS[o]["html"]}" lang="{LANGS[o]["html"]}" data-l="{o}">{LANGS[o]["name"]}</a>' for o in ORDER) + "</span>"

def writing_block(l, posts):
    if not posts: return ""
    u = UI[l]
    cards = []
    for p in posts[:3]:
        P = p["langs"][l]
        cards.append(f'''        <a class="card post-card" href="{P['path']}">
          <time datetime="{p['date'].isoformat()}">{fdate(p['date'], l)} · {u['minread'].format(n=P['minutes'])}</time>
          <h3>{esc(P['title'])}</h3>
          <p>{esc(P['description'])}</p>
          <span class="more">{u['read']}</span>
        </a>''')
    return f'''    <section id="writing-latest" class="reveal">
      <div class="sh"><span class="num">00</span><h2>{u['writing']}</h2><span class="cmd">$ ls ~/blog</span></div>
      <div class="posts">
{chr(10).join(cards)}
      </div>
      <p class="allposts-row"><a class="allposts" href="{LANGS[l]['prefix']}blog/">{u['allposts']}</a> · {profile.link(LANGS[l]["prefix"], l, "research")} · {profile.link(LANGS[l]["prefix"], l, "behind-the-internet")}</p>
    </section>

'''

# Project dates are reviewed snapshots, not build timestamps.
PROJECT_DATE_LABELS = {
    "en": {"published": "Published", "repository_created": "Repository created", "updated": "Last updated"},
    "tr": {"published": "Yayımlandı", "repository_created": "Depo oluşturuldu", "updated": "Son güncelleme"},
    "es": {"published": "Publicado", "repository_created": "Repositorio creado", "updated": "Última actualización"},
    "pt": {"published": "Publicado", "repository_created": "Repositório criado", "updated": "Última atualização"},
}

with open(os.path.join(ROOT, "content", "project-dates.json"), encoding="utf-8") as f:
    PROJECT_DATES = json.load(f)


def project_date_tags(key, l):
    record = PROJECT_DATES[key]
    first = "published" if "published" in record else "repository_created"
    start, updated = (dt.date.fromisoformat(record[k]) for k in (first, "updated"))
    if updated < start:
        raise ValueError(f"Project update predates publication: {key}")
    out = "".join(
        f'<small class="project-date">{PROJECT_DATE_LABELS[l][label]}: '
        f'<time datetime="{d.isoformat()}">{fdate(d, l)}</time></small>'
        for label, d in ((first, start), ("updated", updated)))
    return out, record["updated"]


def project_dates(page, l):
    seen = set()
    def render(m):
        key = m.group(2)
        if key in seen or key not in PROJECT_DATES:
            raise ValueError(f"Missing or duplicate project date: {key}")
        seen.add(key)
        return m.group(1) + project_date_tags(key, l)[0] + m.group(3)
    page = re.sub(r'(<article class="proj" id="p-([a-z0-9-]+)">\s*<div class="pname">.*?)(</div>)',
                  render, page, flags=re.S)
    if seen != set(PROJECT_DATES):
        raise ValueError(f"Unused project date records: {set(PROJECT_DATES) - seen}")
    return page

# ---------------------------------------------------------------- homepage
def _asset_version(path):
    """Short content hash, so browsers fetch a changed script instead of a cached old copy."""
    with open(os.path.join(ROOT, path.lstrip("/")), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()[:10]

ANALYTICS_SCRIPT = f'<script defer src="/assets/analytics.js?v={_asset_version("/assets/analytics.js")}"></script>'
# Editorial dates, not the day a build happens to run.
PROFILE_MODIFIED = "2026-12-19T21:36:00+00:00"
PROFILE_REVISED = PROFILE_MODIFIED[:10]
TALKS_REVISED = "2026-12-18"
PRESS_REVISED = "2026-12-12"

def build_home(posts):
    src, T = load_home()
    paths = {l: LANGS[l]["prefix"] for l in ORDER}
    pages = {}
    for l in ORDER:
        s = src
        if l != "en":
            col = {"tr": 1, "es": 2, "pt": 3}[l]
            for row in sorted(T, key=lambda r: -len(r[0])):
                en, tx = row[0], row[col]
                if en not in s:
                    raise SystemExit(f"[{l}] translation source not found in template: {en[:80]!r}")
                s = s.replace(en, tx)
        s = (s.replace("%%HTMLLANG%%", LANGS[l]["html"])
              .replace("%%URL%%", url(paths[l]))
              .replace("%%ALTERNATES%%", alternates(paths) + f'\n<link rel="alternate" type="application/rss+xml" title="Mehmet Akcin — {UI[l]["blog"]}" href="{url(LANGS[l]["prefix"] + "feed.xml")}">')
              .replace("%%OGLOCALE%%", LANGS[l]["og"])
              .replace("%%OGALTS%%", og_alts(l))
              .replace("%%BLOGURL%%", LANGS[l]["prefix"] + "blog/")
              .replace("%%LANGSW%%", lang_switch(l, paths))
              .replace("%%WRITING%%", writing_block(l, posts))
              .replace("%%LATEST_POST%%", posts[0]["langs"][l]["path"] if posts else paths[l] + "blog/")
              .replace("%%PROJECTS%%", projects.home_section(PROJ, l, LANGS[l]["prefix"]))
              .replace("%%FOOTLANGS%%", reader_links(l) + build_info(l))
              .replace("%%PROFILE_MODIFIED%%", PROFILE_MODIFIED))
        prefix = paths[l]
        s = s.replace("%%TALKS%%", TALKS[l]).replace("%%PATENTS%%", prefix + "patents/")
        s = s.replace("%%SHARED_MENU%%", navigation.menu(l, prefix, UI[l], prefix))
        commands = [dict(t=profile.local(l, labels), k=slug, h=prefix + slug + "/", s="/" + slug)
                    for slug, labels in profile.LABELS.items() if slug != "patents"]
        s = s.replace("%%PROFILE_COMMANDS%%", ", ".join(json.dumps(item, ensure_ascii=False) for item in commands) + ",")
        story = next(p for p in posts if p["id"] == journal.FEATURE)
        s = (s.replace("%%PREFIX%%", prefix)
             .replace("%%CEREMONY%%", story["langs"][l]["path"])
             .replace("%%TOOL_COUNT%%", str(len(PROJ["tools"])))
             .replace("%%TOOLS_URL%%", prefix + "tools/")
             .replace("%%ALL_TOOLS%%", projects.all_tools_label(PROJ, l)))
        invite = profile.local(l, ("Speaking &amp; teaching", "Konuşmalar ve dersler", "Charlas y clases", "Palestras e aulas"))
        s = s.replace("%%TEACH%%", f'<a class="btn" href="#speaking">{invite} →</a>')
        website = {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website",
                   "url": SITE + "/", "name": "Mehmet Akcin",
                   "publisher": {"@id": SITE + "/#person"}, "inLanguage": [LANGS[o]["html"] for o in ORDER]}
        s = s.replace("</head>", '<link rel="describedby" type="text/plain" title="Mehmet Akcin — machine-readable site summary" href="' + SITE + '/llms.txt">\n<script type="application/ld+json">' + json.dumps(website, ensure_ascii=False) + '</script>\n</head>', 1)
        s = s.replace('</body>', ANALYTICS_SCRIPT + '\n</body>', 1)
        # renumber section labels after inserting/removing sections
        n = [0]
        def nx(m):
            n[0] += 1
            return f'<span class="num">{n[0]:02d}</span>'
        s = re.sub(r'<span class="num">\d\d</span>', nx, s)
        s = upstream.apply(s, UPSTREAM, l)
        assert "%%" not in s, f"unfilled placeholder in {l}"
        pages[l] = s
        # Keep complete records for the impact and patents pages.
        write(paths[l] + "index.html", profile.home_highlights(s, prefix, l))
    return pages

# ---------------------------------------------------------------- blog pages
def extract_style(home_html):
    a = home_html.index("<style>") + len("<style>")
    return home_html[a:home_html.index("</style>", a)]

ARTICLE_CSS = """
  .crumbs { font-family: var(--mono); font-size: 12.5px; color: var(--muted); margin: 36px 0 18px; }
  .crumbs a { color: var(--muted); } .crumbs a:hover { color: var(--signal); }
  .post-head h1 { font-size: clamp(32px, 5vw, 52px); line-height: 1.08; letter-spacing: -1.4px; margin: 0 0 16px; font-weight: 700; }
  .post-head .dek { font-size: clamp(18px, 2.2vw, 21px); color: var(--muted); margin: 0 0 22px; max-width: 62ch; }
  .byline { display: flex; align-items: center; gap: 12px; font-family: var(--mono); font-size: 12.5px; color: var(--muted); flex-wrap: wrap; }
  .byline img { width: 40px; height: 40px; border-radius: 50%; object-fit: cover; border: 2px solid var(--signal); padding: 1px; }
  .byline b { color: var(--ink); font-weight: 500; font-family: var(--body); font-size: 15px; }
  .post-wrap { display: grid; grid-template-columns: minmax(0, 1fr) 240px; gap: 48px; align-items: start; margin-top: 34px; }
  .prose { font-size: 18px; line-height: 1.75; max-width: 72ch; }
  .prose h2 { font-family: var(--display); font-size: 27px; letter-spacing: -.5px; margin: 46px 0 12px; line-height: 1.2; scroll-margin-top: 80px; }
  .prose p { margin: 0 0 18px; }
  .prose ul, .prose ol { padding-left: 22px; margin: 0 0 20px; } .prose li { margin: 0 0 10px; }
  .prose li::marker { color: var(--signal); font-weight: 600; }
  .prose b { font-weight: 600; } .prose i { color: var(--muted); }
  .prose a { text-decoration: underline; text-underline-offset: 3px; text-decoration-color: color-mix(in srgb, var(--signal) 45%, transparent); }
  .prose > h2:first-child { margin-top: 0; }
  .prose code { font-family: var(--mono); font-size: .88em; background: var(--panel-2); border-radius: 6px; padding: 1px 6px; }
  .prose pre { background: var(--panel); border: 1px solid var(--line); border-radius: 12px; padding: 14px 18px; overflow-x: auto; margin: 0 0 20px; line-height: 1.55; }
  .prose pre code { background: none; padding: 0; font-size: 14.5px; }
  .prose > h2:first-child + ul { background: var(--panel); border: 1px solid var(--line); border-radius: 16px; padding: 20px 22px 8px 40px; box-shadow: var(--shadow); }
  .toc { position: sticky; top: 84px; font-size: 14px; }
  .toc .k { font-family: var(--mono); font-size: 12px; color: var(--signal); margin-bottom: 10px; }
  .toc ol { list-style: none; padding: 0; margin: 0 0 22px; border-left: 1px solid var(--line); }
  .toc li a { display: block; padding: 5px 0 5px 14px; color: var(--muted); margin-left: -1px; border-left: 2px solid transparent; line-height: 1.35; }
  .toc li a:hover, .toc li a.on { color: var(--ink); border-left-color: var(--signal); text-decoration: none; }
  .sharebar { display: flex; flex-wrap: wrap; gap: 8px; }
  .sharebar a, .sharebar button { font-family: var(--mono); font-size: 12px; padding: 6px 10px; border-radius: 8px; border: 1px solid var(--line); background: var(--panel); color: var(--ink); cursor: pointer; }
  .sharebar a:hover, .sharebar button:hover { border-color: var(--signal); text-decoration: none; }
  .alsoin { margin: 40px 0 0; padding-top: 22px; border-top: 1px dashed var(--line); display: flex; flex-wrap: wrap; gap: 10px; align-items: center; font-size: 14px; color: var(--muted); }
  .alsoin a { display: inline-flex; align-items: center; gap: 8px; padding: 6px 11px; border: 1px solid var(--line); border-radius: 999px; background: var(--panel); color: var(--ink); }
  .alsoin a:hover { border-color: var(--signal); text-decoration: none; }
  .srcs { margin-top: 40px; font-size: 14px; } .srcs h2 { font-size: 20px; margin: 0 0 10px; }
  .srcs ol { padding-left: 20px; color: var(--muted); } .srcs li { margin: 0 0 6px; }
  .cta-end { margin-top: 40px; display: flex; gap: 10px; flex-wrap: wrap; align-items: center; }
  .blog-list { display: grid; gap: 14px; margin-top: 26px; }
  .blog-list .post-card { flex-direction: column; }
  .blog-empty { margin-top: 26px; color: var(--muted); }
  .rsslink { font-family: var(--mono); font-size: 12.5px; }
  @media (max-width: 980px) { .post-wrap { grid-template-columns: 1fr; } .toc { position: static; order: -1; display: none; } }
  @media (max-width: 560px) { .prose { font-size: 17px; } .prose h2 { font-size: 23px; } }
"""

# Post page (hero facts strip and share toolbar)
for _l, _x in {
    "en": dict(copy_summary="Copy summary", summary_copied="Summary copied", sections="Sections", languages="Languages", reading="Reading time", link_copied="Link copied"),
    "tr": dict(copy_summary="Özeti kopyala", summary_copied="Özet kopyalandı", sections="Bölüm", languages="Dil", reading="Okuma süresi", link_copied="Bağlantı kopyalandı"),
    "es": dict(copy_summary="Copiar resumen", summary_copied="Resumen copiado", sections="Secciones", languages="Idiomas", reading="Lectura", link_copied="Enlace copiado"),
    "pt": dict(copy_summary="Copiar resumo", summary_copied="Resumo copiado", sections="Seções", languages="Idiomas", reading="Leitura", link_copied="Link copiado"),
}.items():
    UI[_l].update(_x)

POST_CSS = """
  body:has(article.post) { background-image: radial-gradient(900px 420px at 10% -8%, var(--signal-soft), transparent 70%), radial-gradient(700px 380px at 95% 0%, color-mix(in srgb, var(--signal-2) 10%, transparent), transparent 70%); background-size: auto; background-repeat: no-repeat; }
  .post .crumbs { margin-top: 30px; }
  .post .eyebrow { display: inline-flex; align-items: center; gap: 8px; font-family: var(--mono); font-size: 12px; color: var(--signal); background: var(--signal-soft); padding: 4px 11px; border-radius: 999px; margin-bottom: 14px; }
  .post .eyebrow i { width: 7px; height: 7px; border-radius: 50%; background: #16a34a; box-shadow: 0 0 0 3px rgba(22,163,74,.2); }
  .post .post-head h1 { font-family: var(--body); font-weight: 750; letter-spacing: -1.6px; font-size: clamp(32px, 5.2vw, 54px); line-height: 1.06; max-width: 22ch; }
  .post .post-head h1 .grad { background: linear-gradient(90deg, var(--signal), var(--signal-2)); -webkit-background-clip: text; background-clip: text; color: transparent; }
  .post .post-head .dek { font-size: clamp(17px, 2vw, 20px); }
  .post .facts { display: grid; grid-template-columns: repeat(5, 1fr); margin-top: 26px; background: var(--panel); border: 1px solid var(--line); border-radius: 18px; box-shadow: 0 1px 2px rgba(15,27,43,.05), 0 8px 24px -12px rgba(15,27,43,.18); overflow: hidden; }
  .post .facts > div { padding: 14px 18px; border-left: 1px solid var(--line); min-width: 0; }
  .post .facts > div:first-child { border-left: 0; }
  .post .facts .k { font-size: 11.5px; text-transform: uppercase; letter-spacing: .06em; color: var(--dim); font-weight: 600; }
  .post .facts .v { font-size: 21px; font-weight: 700; letter-spacing: -.4px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .post .facts .v.date { font-size: 17px; white-space: normal; line-height: 1.25; padding-top: 3px; }
  .post .facts .v small { font-size: 13px; color: var(--muted); font-weight: 500; letter-spacing: 0; }
  .post .ptools { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin-top: 14px; }
  .post .ptools .label { font-size: 13px; color: var(--dim); margin-right: 2px; }
  .post .pbtn { display: inline-flex; align-items: center; gap: 6px; height: 36px; padding: 0 13px; border-radius: 10px; border: 1px solid var(--line); background: var(--panel); color: var(--ink); font: 500 13.5px var(--body); cursor: pointer; text-decoration: none; }
  .post .pbtn:hover { border-color: var(--signal); text-decoration: none; }
  .post .pbtn.primary { background: linear-gradient(135deg, var(--signal), var(--signal-2)); border-color: transparent; color: #fff; box-shadow: 0 8px 20px -10px var(--signal); }
  .post .pbtn svg { width: 15px; height: 15px; stroke: currentColor; fill: none; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
  .post .prose h2 { font-family: var(--body); font-weight: 700; letter-spacing: -.6px; position: relative; padding-left: 16px; }
  .post .prose h2::before { content: ""; position: absolute; left: 0; top: .22em; bottom: .22em; width: 4px; border-radius: 4px; background: linear-gradient(180deg, var(--signal), var(--signal-2)); }
  .post .prose > h2:first-child + ul { border-radius: 18px; border-color: var(--line); background: linear-gradient(180deg, var(--signal-soft), transparent 140px), var(--panel); box-shadow: 0 1px 2px rgba(15,27,43,.05), 0 8px 24px -12px rgba(15,27,43,.18); }
  .post .toc { background: var(--panel); border: 1px solid var(--line); border-radius: 18px; padding: 16px 16px 6px; box-shadow: 0 1px 2px rgba(15,27,43,.05), 0 8px 24px -12px rgba(15,27,43,.18); }
  .post .toc .k { font-family: var(--body); text-transform: uppercase; letter-spacing: .06em; font-size: 11.5px; font-weight: 600; color: var(--dim); }
  .post .srcs { background: var(--panel); border: 1px solid var(--line); border-radius: 18px; padding: 20px 22px 12px; }
  .post .cta-end { background: linear-gradient(135deg, var(--signal-soft), transparent), var(--panel); border: 1px solid var(--line); border-radius: 18px; padding: 18px 20px; justify-content: space-between; }
  .post .cta-end .btn.primary { background: linear-gradient(135deg, var(--signal), var(--signal-2)); border-color: transparent; color: #fff; }
  .ptoast { position: fixed; left: 50%; bottom: 24px; transform: translate(-50%, 20px); opacity: 0; background: var(--ink); color: var(--bg); padding: 9px 16px; border-radius: 10px; font-size: 14px; transition: all .2s; z-index: 2000; pointer-events: none; }
  .ptoast.on { opacity: 1; transform: translate(-50%, 0); }
  @media (max-width: 860px) { .post .facts { grid-template-columns: 1fr 1fr; } .post .facts > div:first-child { grid-column: 1 / -1; } .post .facts > div:nth-child(n+2) { border-top: 1px solid var(--line); } .post .facts > div:nth-child(even) { border-left: 0; } }
  @media print { body:has(article.post) { background: #fff; } .post .ptools, .ptoast { display: none !important; } .post .facts, .post .toc, .post .srcs, .post .cta-end { box-shadow: none; } }
"""

POST_JS = """
(function () {
  var t = document.getElementById('ptoast');
  function toast(m) { t.textContent = m; t.classList.add('on'); clearTimeout(toast.h); toast.h = setTimeout(function () { t.classList.remove('on'); }, 1600); }
  function copy(text, msg) {
    function ok() { toast(msg); }
    function fb() { var a = document.createElement('textarea'); a.value = text; a.style.position = 'fixed'; a.style.opacity = '0'; document.body.appendChild(a); a.select(); try { document.execCommand('copy'); ok(); } catch (e) {} a.remove(); }
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(ok, fb); else fb();
  }
  var url = location.href.split('#')[0], title = document.querySelector('.post-head h1').textContent.trim();
  document.querySelectorAll('[data-pact]').forEach(function (b) {
    b.addEventListener('click', function () {
      var a = b.getAttribute('data-pact');
      if (a === 'link') copy(url, PT.link);
      if (a === 'summary') {
        var h = document.querySelector('.prose > h2'), ul = h && h.nextElementSibling, lines = [title, ''];
        if (ul && ul.tagName === 'UL') [].forEach.call(ul.children, function (li) { lines.push('- ' + li.textContent.replace(/\\s+/g, ' ').trim()); });
        lines.push('', url); copy(lines.join('\\n'), PT.summary);
      }
    });
  });
})();
"""

PAGE_JS = """
(function () {
  var nv = document.querySelector('.bar .nav');
  function fit() { if (nv) nv.classList.toggle('fits', nv.scrollWidth <= nv.clientWidth + 1); }
  fit(); addEventListener('resize', fit); if (document.fonts) document.fonts.ready.then(fit);
})();
(function () {
  var root = document.documentElement, btn = document.getElementById('theme'), lab = btn && btn.querySelector('.tlabel');
  function cur() { return root.getAttribute('data-theme') || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light'); }
  function sync() { var c = cur(); if (lab) lab.textContent = c === 'dark' ? DAY : NIGHT; btn.setAttribute('aria-pressed', c === 'dark' ? 'true' : 'false');
    document.querySelectorAll('meta[name="theme-color"]').forEach(function (m) { m.setAttribute('content', c === 'dark' ? '#08111f' : '#f6f9fe'); }); }
  if (btn) { btn.addEventListener('click', function () { var n = cur() === 'dark' ? 'light' : 'dark'; root.setAttribute('data-theme', n); try { localStorage.setItem('theme', n); } catch (e) {} sync(); }); sync(); }
  document.addEventListener('click', function (e) {
    document.querySelectorAll('details.lang[open]').forEach(function (d) { if (!d.contains(e.target)) d.removeAttribute('open'); });
    var a = e.target.closest && e.target.closest('a[hreflang]'); if (a) { try { localStorage.setItem('langpref', a.getAttribute('data-l') || ''); } catch (err) {} }
  });
  var cp = document.getElementById('copylink');
  if (cp) cp.addEventListener('click', function () { try { navigator.clipboard.writeText(location.href.split('#')[0]).then(function () { cp.textContent = COPIED; }); } catch (e) {} });
  var prog = document.getElementById('prog');
  var links = [].slice.call(document.querySelectorAll('.toc a'));
  function onScroll() {
    var d = document.documentElement, max = d.scrollHeight - innerHeight; if (prog) prog.style.width = (max > 0 ? Math.min(100, scrollY / max * 100) : 0) + '%';
    var on = null; links.forEach(function (a) { var t = document.getElementById(a.getAttribute('href').slice(1)); if (t && t.getBoundingClientRect().top < 140) on = a; });
    links.forEach(function (a) { a.classList.toggle('on', a === on); });
  }
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
})();
"""

TITLE_MAX = 65
DESC_MAX = 160
SUFFIX = " | Mehmet Akcin"

def search_title(title):
    """Search results cut long titles; drop the name suffix before the subject gets cut. og:title keeps the full text."""
    if len(title) > TITLE_MAX and title.endswith(SUFFIX):
        return title[:-len(SUFFIX)]
    return title

def search_desc(desc):
    """Keep the meta description inside what search results show; cut at a word, never mid-word."""
    if len(desc) <= DESC_MAX:
        return desc
    cut = desc[:DESC_MAX - 1].rsplit(" ", 1)[0].rstrip(" ,;:—–-")
    return cut + "…"

def head(l, title, desc, canonical_path, paths, og_type, image, image_alt, extra_ld, extra_meta="", noindex=False, page_css=""):
    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large, max-snippet:-1"
    return f"""<!doctype html>
<html lang="{LANGS[l]['html']}" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(search_title(title))}</title>
<meta name="description" content="{esc(search_desc(desc))}">
<meta name="author" content="Mehmet Akcin">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url(canonical_path)}">
{alternates(paths)}
<link rel="alternate" type="application/rss+xml" title="Mehmet Akcin — {UI[l]['blog']}" href="{url(LANGS[l]['prefix'] + 'feed.xml')}">
<link rel="describedby" type="text/plain" title="Mehmet Akcin — machine-readable site summary" href="{SITE}/llms.txt">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Mehmet Akcin">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url(canonical_path)}">
<meta property="og:locale" content="{LANGS[l]['og']}">
{og_alts(l)}
<meta property="og:image" content="{image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(image_alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@mhmdatx">
<meta name="twitter:creator" content="@mhmdatx">
<meta name="twitter:image" content="{image}">
{extra_meta}<link rel="me" href="https://x.com/mhmdatx">
<link rel="me" href="https://www.linkedin.com/in/mehmet">
<meta name="theme-color" content="#eef2f9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#070c1b" media="(prefers-color-scheme: dark)">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<script>try{{var t=localStorage.getItem('theme');if(t==='light'||t==='dark')document.documentElement.setAttribute('data-theme',t);}}catch(e){{}}</script>
<link rel="preload" href="/assets/fonts/instrument-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
<script type="application/ld+json">
{json.dumps(extra_ld, ensure_ascii=False, indent=2)}
</script>
<link rel="stylesheet" href="{STYLE_HREF}">
<style>{ARTICLE_CSS}{POST_CSS}{page_css}</style>
</head>"""

def bar(l, paths, active="blog"):
    u = UI[l]
    skip = {"en": "Skip to content", "tr": "İçeriğe geç", "es": "Saltar al contenido", "pt": "Pular para o conteúdo"}[l]
    return f"""<body>
<a class="skip" href="#main">{skip}</a>
<header class="bar">
  <div class="wrap">
    <a class="brand" href="{LANGS[l]['prefix']}">mehmet.akcin.net<span>:~$</span></a>
    {navigation.menu(l, LANGS[l]['prefix'], u, paths[l] if active is not False else None)}
    {lang_switch(l, paths)}
    <button class="theme" id="theme" type="button" title="{u['theme_aria']}">
      <svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/></svg>
      <svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20.2 14.6A8.3 8.3 0 0 1 9.4 3.8a8.3 8.3 0 1 0 10.8 10.8z"/></svg>
      <span class="tlabel">{u['night']}</span><span class="vh"> ({u['theme_aria']})</span>
    </button>
    <div class="prog" id="prog" aria-hidden="true"></div>
  </div>
</header>
<main class="wrap" id="main">"""

def reader_links(l):
    prefix = LANGS[l]["prefix"]
    names = profile.local(l, ("Invite me to speak", "Konuşmaya davet edin", "Invítame a hablar", "Convide-me para uma palestra"))
    return (f'<span><a href="{prefix}blog/">{UI[l]["blog"]}</a> · '
            f'<a href="{prefix}tools/">{UI[l]["tools"]}</a> · '
            f'<a href="{prefix}speaker/">{names}</a> · '
            f'<a href="{prefix}feed.xml">RSS</a></span>')


def foot(l, paths, analytics=True):
    u = UI[l]
    return f"""</main>
<footer>
  <div class="wrap">
    <span>© {BUILD_DATE.year} Mehmet Akcin</span>
    {reader_links(l)}
    <span><a href="{PRIVACY[l]['path']}">{PRIVACY[l]['link']}</a></span>
    {build_info(l)}
  </div>
</footer>
<script>var DAY={json.dumps(u['day'])},NIGHT={json.dumps(u['night'])},COPIED={json.dumps(u['copied'])};{PAGE_JS}</script>
{ANALYTICS_SCRIPT if analytics else ''}
</body>
</html>
"""

PERSON = {"@type": "Person", "@id": SITE + "/#person", "name": "Mehmet Akcin", "url": SITE + "/", "image": SITE + "/mehmet-akcin.jpg",
          "jobTitle": "Founder & CEO", "worksFor": {"@type": "Organization", "name": "EdgeUno", "url": "https://edgeuno.com/"},
          "sameAs": ["https://edgeuno.com/our_team/mehmet-akcin/", "https://www.linkedin.com/in/mehmet", "https://x.com/mhmdatx",
                     "https://github.com/mhmtkcn", "https://patents.justia.com/inventor/mehmet-akcin", "https://icannwiki.org/Mehmet_Akcin",
                     "https://www.wikidata.org/wiki/Q142825919"]}

def add_ids(body, l):
    """Give each h2 an id for the table of contents. Returns (body, [(id, text)])."""
    toc, seen = [], set()
    def rep(m):
        text = re.sub(r"<[^>]+>", "", m.group(1))
        base = re.sub(r"[^a-z0-9]+", "-", text.lower().encode("ascii", "ignore").decode()).strip("-") or "s"
        i, k = base, 2
        while i in seen: i = f"{base}-{k}"; k += 1
        seen.add(i); toc.append((i, text))
        return f'<h2 id="{i}">{m.group(1)}</h2>'
    return re.sub(r"<h2>(.*?)</h2>", rep, body), toc

# Lightweight, server-rendered graphics: all labels and values are real HTML.
# Native details controls work without JavaScript and are keyboard accessible.
VISUAL_CSS = """
.post-visual{margin:24px 0 30px;padding:clamp(14px,3vw,24px);border:1px solid var(--line);border-radius:16px;background:var(--panel);box-shadow:var(--shadow);font-size:15px;line-height:1.5}
.post-visual figcaption{font-size:19px;font-weight:700;margin-bottom:14px;color:var(--ink)}
.visual-steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,150px),1fr));gap:10px}
.visual-step{border:1px solid var(--line);background:var(--panel-2);border-radius:10px;min-width:0;padding:12px}
.visual-step summary,.visual-choice summary{cursor:pointer;font-weight:650;color:var(--ink);overflow-wrap:anywhere}
.visual-step summary:focus-visible,.visual-choice summary:focus-visible{outline:2px solid var(--signal);outline-offset:4px}
.visual-step .step-number{font-family:var(--mono);color:var(--signal);display:block;font-size:13px;margin-bottom:6px}
.visual-step p{margin:8px 0 0;font-size:14px;color:var(--muted)}
.visual-group{margin:0 0 18px}
.visual-group h3{font-size:15px;font-weight:700;margin:0 0 8px;line-height:1.4}
.visual-row{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 12px;margin:8px 0}
.visual-row .bar-name{overflow-wrap:anywhere}
.visual-row .bar-value{font-family:var(--mono);font-weight:600;white-space:nowrap}
.visual-track{grid-column:1/-1;height:10px;border-radius:10px;background:var(--panel-2);overflow:hidden}
.visual-track span{display:block;height:100%;background:var(--signal);border-radius:10px}
.visual-track.alt span{background:var(--ready)}
.visual-choice{border-top:1px solid var(--line);padding:10px 0}
.visual-choice .visual-group{margin:12px 0}
.visual-note{font-size:13px;color:var(--muted);margin:12px 0 0!important}
"""
def visual_panel(p, l):
    path = os.path.join(ROOT, "content", "post_visuals.json")
    if not os.path.isfile(path):
        return ""
    with open(path, encoding="utf-8") as f:
        visual = json.load(f).get(p["id"], {}).get(l)
    if not visual:
        return ""
    def groups(items):
        out = []
        for g in items:
            rows = []
            for i,(label,value) in enumerate(g["rows"]):
                width = max(0, min(100, 100 * value / g["max"]))
                alt = " alt" if i % 2 else ""
                shown = f'{value:g}' + (" " + g["unit"] if g["unit"] else "")
                rows.append(f'<div class="visual-row"><span class="bar-name">{esc(label)}</span><span class="bar-value">{esc(shown)}</span><div class="visual-track{alt}" aria-hidden="true"><span style="width:{width:.2f}%"></span></div></div>')
            out.append(f'<div class="visual-group"><h3>{esc(g["title"])}</h3>{"".join(rows)}</div>')
        return "".join(out)
    out = [f'<figure class="post-visual"><figcaption>{esc(visual["title"])}</figcaption>']
    if visual["type"] == "steps":
        out.append('<div class="visual-steps">')
        for i,(label,note) in enumerate(visual["items"],1):
            number = f'<span class="step-number" aria-hidden="true">{i:02d}</span>' if visual["sequence"] else ""
            out.append(f'<details class="visual-step" open><summary>{number}{esc(label)}</summary><p>{esc(note)}</p></details>')
        out.append('</div>')
    else:
        out.append(groups(visual["groups"]))
        if visual["type"] == "benchmark":
            out.append(f'<b>{esc(visual["interactive_title"])}</b>')
            for i,option in enumerate(visual["options"]):
                opened = " open" if i == 1 else ""
                out.append(f'<details class="visual-choice"{opened}><summary>{esc(option["label"])}</summary>{groups(option["groups"])}</details>')
        out.append(f'<p class="visual-note">{esc(visual["note"])}</p>')
    out.append('</figure>')
    return "".join(out)

RELATED = {
    "claude-skills": ("ai-skills", "ai-internet"),
    "ai-internet": ("latam-data-centers", "ai-desktop"),
    "ai-desktop": ("ai-skills", "latam-data-centers"),
    "ai-skills": ("ai-desktop", "deha"),
    "deha": ("ai-skills", "bekchi"),
    "bekchi": ("hekim", "kalkan"),
    "hekim": ("nabiz", "kalkan"),
    "kalkan": ("hekim", "nsa-post-quantum"),
    "nabiz": ("hekim", "kalkan"),
    "derbent": ("nsa-post-quantum", "kalkan"),
    "ceremony": ("nsa-post-quantum", "latam-data-centers"),
    "latam-data-centers": ("ceremony", "ai-desktop"),
    "nsa-post-quantum": ("ceremony", "kalkan"),
    "piri": ("derbent", "latam-data-centers"),
}

def related_links(p, l, posts):
    pool = {a["id"][11:]: a["langs"][l] for a in posts}
    heading = {"en":"Related articles", "tr":"İlgili yazılar", "es":"Artículos relacionados", "pt":"Artigos relacionados"}[l]
    links = [f'<li><a href="{pool[k]["path"]}">{esc(pool[k]["title"])}</a></li>'
             for k in RELATED.get(p["id"][11:], ()) if k in pool]
    return f'<nav aria-label="{heading}" class="srcs"><h2>{heading}</h2><ul>{"".join(links)}</ul></nav>' if links else ""

def build_post(p, l, posts):
    P, u = p["langs"][l], UI[l]
    paths = {o: p["langs"][o]["path"] for o in ORDER}
    img = url(f"/og/{p['id']}-{l}.png")
    visible, sep, archive = P["body"].partition("<details><summary>")
    body, toc = add_ids(visible, l)
    if sep:
        body += sep + archive
    visual = visual_panel(p, l)
    if visual and "<!--benchmark-->" in body:
        body = body.replace("<!--benchmark-->", visual, 1)
    elif visual:
        # Place after the first summary list or opening paragraph, before the remaining article.
        tag = "</ul>" if body.startswith("<h2") and "</ul>" in body else "</p>"
        before, sep, after = body.partition(tag)
        body = before + sep + visual + after if sep else visual + body
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "@id": url(P["path"]) + "#post", "headline": P["title"], "alternativeHeadline": P["seo_title"],
         "description": P["description"], "inLanguage": LANGS[l]["html"], "datePublished": p["date"].isoformat(), "dateModified": p["updated"].isoformat(),
         "author": PERSON, "publisher": {"@id": SITE + "/#person"}, "mainEntityOfPage": url(P["path"]), "url": url(P["path"]),
         "image": img, "keywords": ", ".join(P["keywords"]), "wordCount": len(re.sub(r"<[^>]+>", " ", P["body"]).split()),
         "isPartOf": {"@type": "Blog", "@id": url(LANGS[l]["prefix"] + "blog/") + "#blog", "name": u["blog_title"], "url": url(LANGS[l]["prefix"] + "blog/")},
         "workTranslation" if l == "en" else "translationOfWork": ([{"@id": url(p["langs"][o]["path"]) + "#post"} for o in ORDER if o != "en"] if l == "en" else {"@id": url(p["langs"]["en"]["path"]) + "#post"}),
         "citation": [s[1] for s in p["sources"]]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Mehmet Akcin", "item": url(LANGS[l]["prefix"])},
            {"@type": "ListItem", "position": 2, "name": u["blog"], "item": url(LANGS[l]["prefix"] + "blog/")},
            {"@type": "ListItem", "position": 3, "name": P["title"], "item": url(P["path"])}]}]}
    meta_extra = (f'<meta property="article:published_time" content="{p["date"].isoformat()}">\n'
                  f'<meta property="article:modified_time" content="{p["updated"].isoformat()}">\n'
                  f'<meta property="article:author" content="{SITE}/">\n'
                  + "".join(f'<meta property="article:tag" content="{esc(k)}">\n' for k in P["keywords"][:6])
                  + f'<link rel="alternate" type="text/markdown" title="Markdown" href="{url(P["path"] + "index.md")}">\n')
    title = P["seo_title"] if P["seo_title"].endswith("| Mehmet Akcin") else f'{P["seo_title"]} | Mehmet Akcin'
    share_u = url(P["path"])
    from urllib.parse import quote
    others = "".join(f'<a href="{p["langs"][o]["path"]}" hreflang="{LANGS[o]["html"]}" lang="{LANGS[o]["html"]}" data-l="{o}"><span class="fl">{flag(LANGS[o]["flag"])}</span>{LANGS[o]["name"]}</a>' for o in ORDER if o != l)
    srcs = "".join(f'<li><a href="{esc(s[1])}" rel="noopener">{esc(s[0])}</a></li>' for s in p["sources"])
    tocl = "".join(f'<li><a href="#{i}">{esc(t)}</a></li>' for i, t in toc)
    updated = f' · {u["updated"]} <time datetime="{p["updated"].isoformat()}">{fdate(p["updated"], l)}</time>' if p["updated"] != p["date"] else ""
    first, dot, rest = P["title"].partition(". ")
    h1 = f'{esc(first)}. <span class="grad">{esc(rest)}</span>' if rest else esc(P["title"])
    follow = profile.local(l, ("More articles", "Diğer yazılar", "Más artículos", "Mais artigos"))
    css = VISUAL_CSS
    if 'class="picks"' in body:
        css += """
.picks{width:100%;table-layout:fixed;border-collapse:collapse;margin:1.4em 0;font-size:clamp(14px,2vw,16px);line-height:1.45}
.picks th,.picks td{padding:12px 5px;border-bottom:1px solid var(--line);text-align:center;overflow-wrap:anywhere}
.picks th:first-child{text-align:left;width:57%}
.picks small{display:block;font-weight:400;color:var(--muted);font-size:14px;margin-top:4px}
.picks td{font:600 18px var(--mono);color:var(--ink)}
.picks tr:first-child td:nth-child(2),.picks tr:nth-child(3) td:last-child{color:var(--signal);background:var(--panel-2);font-size:23px}
"""
    page = head(l, title, P["description"], P["path"], paths, "article", img, P["title"], ld, meta_extra, page_css=css) + bar(l, paths) + f"""
  <article class="post">
    <div class="crumbs"><a href="{LANGS[l]['prefix']}">mehmet.akcin.net</a> / <a href="{LANGS[l]['prefix']}blog/">blog</a></div>
    <header class="post-head">
      <span class="eyebrow"><i></i>{u['blog']} · {esc(P['keywords'][0]) if P['keywords'] else ''}</span>
      <h1>{h1}</h1>
      <p class="dek">{esc(P['subtitle'])}</p>
      <div class="byline"><img src="/mehmet-akcin-104.webp" alt="Mehmet Akcin" width="40" height="40"><span><a rel="author" href="{LANGS[l]['prefix']}"><b>Mehmet Akcin</b></a><br>
        <time datetime="{p['date'].isoformat()}">{fdate(p['date'], l)}</time>{updated} · {u['minread'].format(n=P['minutes'])}</span></div>
    </header>
    <div class="facts">
      <div><div class="k">{u['published']}</div><div class="v date">{fdate(p['date'], l)}</div></div>
      <div><div class="k">{u['reading']}</div><div class="v">{P['minutes']} <small>min</small></div></div>
      <div><div class="k">{u['sections']}</div><div class="v">{len(toc)}</div></div>
      <div><div class="k">{u['sources']}</div><div class="v">{len(p['sources'])}</div></div>
      <div><div class="k">{u['languages']}</div><div class="v">{len(ORDER)} <small>EN · TR · ES · PT</small></div></div>
    </div>
    <div class="ptools">
      <span class="label">{u['share']}:</span>
      <button class="pbtn primary" type="button" data-pact="link"><svg viewBox="0 0 24 24"><path d="M10 14a5 5 0 0 0 7 0l3-3a5 5 0 0 0-7-7l-1 1"/><path d="M14 10a5 5 0 0 0-7 0l-3 3a5 5 0 0 0 7 7l1-1"/></svg>{u['copy']}</button>
      <button class="pbtn" type="button" data-pact="summary"><svg viewBox="0 0 24 24"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 0 1 2-2h10"/></svg>{u['copy_summary']}</button>
      <a class="pbtn" href="https://x.com/intent/post?url={quote(share_u)}&text={quote(P['title'])}" rel="noopener">X ↗</a>
      <a class="pbtn" href="https://www.linkedin.com/sharing/share-offsite/?url={quote(share_u)}" rel="noopener">LinkedIn ↗</a>
    </div>
    <div class="post-wrap">
      <div class="prose">
{body}
        <section class="srcs"><h2 id="sources">{u['sources']}</h2><ol>{srcs}</ol></section>
        {related_links(p, l, posts)}
        <div class="alsoin"><span>{u['alsoin']}:</span>{others}</div>
        <div class="cta-end"><a class="btn primary" href="{LANGS[l]['prefix']}blog/">{follow} →</a>
          <div class="sharebar"><a href="https://x.com/intent/post?url={quote(share_u)}&text={quote(P['title'])}" rel="noopener">X ↗</a><a href="https://www.linkedin.com/sharing/share-offsite/?url={quote(share_u)}" rel="noopener">LinkedIn ↗</a><button type="button" id="copylink">{u['copy']}</button></div>
        </div>
      </div>
      <aside class="toc" aria-label="{u['toc']}"><div class="k">// {u['toc'].lower()}</div><ol>{tocl}</ol>
        <div class="k">// {u['share'].lower()}</div><div class="sharebar"><a href="https://x.com/intent/post?url={quote(share_u)}&text={quote(P['title'])}" rel="noopener">X</a><a href="https://www.linkedin.com/sharing/share-offsite/?url={quote(share_u)}" rel="noopener">LinkedIn</a></div></aside>
    </div>
  </article>
  <div class="ptoast" id="ptoast" role="status" aria-live="polite"></div>
  <script>var PT={{link: {json.dumps(u['link_copied'])}, summary: {json.dumps(u['summary_copied'])}}};{POST_JS}</script>
""" + foot(l, paths)
    write(P["path"] + "index.html", page)

def build_blog_index(posts, l):
    u = UI[l]
    paths = {o: LANGS[o]["prefix"] + "blog/" for o in ORDER}
    ld = {"@context": "https://schema.org", "@type": "Blog", "isPartOf": {"@id": SITE + "/#website"}, "@id": url(paths[l]) + "#blog", "name": u["blog_title"], "url": url(paths[l]),
          "inLanguage": LANGS[l]["html"], "author": PERSON, "description": u["blog_intro"],
          "blogPost": [{"@type": "BlogPosting", "@id": url(p["langs"][l]["path"]) + "#post", "headline": p["langs"][l]["title"], "url": url(p["langs"][l]["path"]), "datePublished": p["date"].isoformat()} for p in posts]}
    page = head(l, u["blog_title"], u["blog_intro"], paths[l], paths, "website",
                url("/og/default.png"), "Mehmet Akcin", ld, noindex=not posts, page_css=journal.CSS)
    body = journal.render(posts, l, u, LANGS[l]["prefix"], lambda day: fdate(day, l))
    write(paths[l] + "index.html", page + bar(l, paths) + body + foot(l, paths))


TALKS = {l: lang["prefix"] + "talks/" for l, lang in LANGS.items()}


def build_talks(posts, l):
    story = next(p for p in posts if p["id"] == journal.FEATURE)
    title, intro, body = talks.render(l, MONTHS[l], lambda iso: fdate(dt.date.fromisoformat(iso), l),
                                      story["langs"][l], story["sources"])
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "isPartOf": {"@id": SITE + "/#website"},
          "name": title, "url": url(TALKS[l]), "inLanguage": LANGS[l]["html"], "about": PERSON}
    page = head(l, {"en":"Mehmet Akcin: Talks on Internet Infrastructure and DNS","tr":"Mehmet Akcin: İnternet Altyapısı ve DNS Konuşmaları","es":"Mehmet Akcin: charlas sobre infraestructura de internet y DNS","pt":"Mehmet Akcin: palestras sobre infraestrutura da internet e DNS"}[l], intro, TALKS[l], TALKS, "website",
                url("/og/default.png"), "Mehmet Akcin", ld, page_css=talks.CSS)
    kit = profile.link(LANGS[l]["prefix"], l, "speaker")
    body = body.replace('<a href="#history">', kit + ' · <a href="#history">', 1)
    write(TALKS[l] + "index.html", page + bar(l, TALKS, "press") + body + foot(l, TALKS))


PRESS = {l: lang["prefix"] + "press/" for l, lang in LANGS.items()}
TOOLS = {l: lang["prefix"] + "tools/" for l, lang in LANGS.items()}


PROFILE_PATHS = {slug: {l: LANGS[l]["prefix"] + slug + "/" for l in ORDER}
                 for slug in profile.LABELS}


def build_profile(l, home, posts):
    prefix = LANGS[l]["prefix"]
    for slug, (description, body, actions) in profile.render(l, prefix, home, posts, ROOT).items():
        paths = PROFILE_PATHS[slug]
        title = profile.local(l, profile.LABELS[slug])
        ld = {"@context": "https://schema.org", "@type": "WebPage", "about": PERSON,
              "url": url(paths[l]), "name": title, "inLanguage": LANGS[l]["html"]}
        search_name = profile.local(l, profile.SEARCH_TITLES[slug])
        summary = profile.local(l, profile.SEARCH_DESCRIPTIONS[slug]) if slug in profile.SEARCH_DESCRIPTIONS else description
        ld["description"] = summary
        ld["breadcrumb"] = {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": UI[l]["home"], "item": url(prefix)},
            {"@type": "ListItem", "position": 2, "name": title, "item": url(paths[l])}]}
        start = head(l, search_name + SUFFIX, summary, paths[l], paths, "website",
                     url("/og/default.png"), "Mehmet Akcin", ld, page_css=profile.CSS)
        related = "".join(profile.link(prefix, l, other) for other in profile.LABELS if other != slug)
        content = f"""<div class="profile">
        <div class="eyebrow">Mehmet Akcin / {slug}</div>
        <h1>{title}</h1><p class="deck">{description}</p>{body}
        <div class="cta">{actions}</div>
        <nav aria-label="Mehmet Akcin">{related}</nav></div>"""
        write(paths[l] + "index.html", start + bar(l, paths, "") + content + foot(l, paths))


def build_tools(l):
    prefix = LANGS[l]["prefix"]
    css = talks.CSS + projects.CSS
    title = projects.LABELS["meta_title"][projects.LANG_INDEX.index(l)]
    intro = re.sub(r"<[^>]+>", "", PROJ["section"]["intro"][l])
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "isPartOf": {"@id": SITE + "/#website"},
          "name": title, "url": url(TOOLS[l]), "inLanguage": LANGS[l]["html"], "about": PERSON,
          "hasPart": [{"@type": "SoftwareApplication", "name": t["name"], "url": url(projects.tool_path(prefix, t["slug"]))}
                      for t in PROJ["tools"]]}
    body = project_dates(projects.index_body(PROJ, l, prefix), l)
    page = head(l, title, intro, TOOLS[l], TOOLS, "website", url("/og/default.png"), "Mehmet Akcin", ld, page_css=css)
    write(TOOLS[l] + "index.html", page + bar(l, TOOLS, "tools") + body + foot(l, TOOLS))
    for t in PROJ["tools"]:
        paths = {o: projects.tool_path(LANGS[o]["prefix"], t["slug"]) for o in ORDER}
        dates, updated = project_date_tags(t["slug"], l)
        desc = re.sub(r"<[^>]+>", "", t["about"][l][0])
        if len(desc) > 160:
            desc = desc[:157].rsplit(" ", 1)[0].rstrip(",;:") + "…"
        repo = next((a["href"]["en"] for a in t["links"] if "github.com" in a["href"]["en"]), None)
        app = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": t["name"],
               "description": t["tagline"][l], "url": url(paths[l]), "inLanguage": LANGS[l]["html"],
               "applicationCategory": "UtilitiesApplication" if t["slug"] == "deha" else "DeveloperApplication",
               "operatingSystem": {"bekchi": "macOS", "pq": "Web", "menzil": "Web", "derbent": "Web", "piri": "Web", "deha": "Web"}.get(t["slug"], "Linux"),
               "isAccessibleForFree": True, "dateModified": updated, "author": PERSON,
               "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}
        if t["slug"] == "bekchi":
            app.pop("offers")
            app.pop("isAccessibleForFree")
            app["alternateName"] = "Bekchi"
            app["applicationCategory"] = "SecurityApplication"
        if repo:
            app["codeRepository"] = repo
            app["sameAs"] = repo
        faq_ld = projects.faq_graph(t, l, url(paths[l]))
        ld_out = {"@context": "https://schema.org", "@graph": [app, faq_ld]} if faq_ld else app
        page = head(l, f"{t['name']}: {t['tagline'][l]} | Mehmet Akcin", desc, paths[l], paths, "website",
                    url("/og/default.png"), "Mehmet Akcin", ld_out, page_css=css)
        write(paths[l] + "index.html", page + bar(l, paths, "tools") + projects.tool_body(PROJ, t, l, prefix, dates) + foot(l, paths))


def build_press(l):
    title, intro, body, entries = press.render(l, lambda iso: fdate(dt.date.fromisoformat(iso), l),
                                               TALKS[l], LANGS[l]["prefix"] + "#contact")
    parts = []
    for e in entries:
        art = {"@type": "Article" if e["type"] != "release" else "NewsArticle", "headline": e["title"],
               "url": e["url"], "datePublished": e["date"], "inLanguage": "en",
               "publisher": {"@type": "Organization", "name": e["outlet"]}}
        if e["type"] == "byline":
            art["author"] = PERSON
        elif e["type"] == "interview":
            art["about"] = PERSON
        parts.append(art)
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "isPartOf": {"@id": SITE + "/#website"},
          "name": title, "url": url(PRESS[l]), "inLanguage": LANGS[l]["html"], "about": PERSON, "hasPart": parts}
    page = head(l, {"en": "Mehmet Akcin and EdgeUno in the press", "tr": "Basında Mehmet Akcin ve EdgeUno",
                    "es": "Mehmet Akcin y EdgeUno en la prensa", "pt": "Mehmet Akcin e a EdgeUno na imprensa"}[l],
                intro, PRESS[l], PRESS, "website", url("/og/default.png"), "Mehmet Akcin", ld,
                page_css=talks.CSS + press.CSS)
    write(PRESS[l] + "index.html", page + bar(l, PRESS, "press") + body + foot(l, PRESS))


def rfc822(d): return format_datetime(dt.datetime(d.year, d.month, d.day, 12, 0, tzinfo=dt.timezone.utc))

def build_feed(posts, l):
    u = UI[l]
    items = []
    for p in posts:
        P = p["langs"][l]
        items.append(f"""  <item>
    <title>{esc(P['title'])}</title>
    <link>{url(P['path'])}</link>
    <guid isPermaLink="true">{url(P['path'])}</guid>
    <pubDate>{rfc822(p['date'])}</pubDate>
    <dc:creator>Mehmet Akcin</dc:creator>
    <description>{esc(P['description'])}</description>
    <content:encoded><![CDATA[<p><i>{esc(P['subtitle'])}</i></p>{P['body']}]]></content:encoded>
  </item>""")
    last = rfc822(max(p["updated"] for p in posts)) if posts else rfc822(BUILD_DATE)
    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:dc="http://purl.org/dc/elements/1.1/">
<channel>
  <title>Mehmet Akcin — {u['blog']}</title>
  <link>{url(LANGS[l]['prefix'] + 'blog/')}</link>
  <atom:link href="{url(LANGS[l]['prefix'] + 'feed.xml')}" rel="self" type="application/rss+xml"/>
  <description>{esc(u['blog_intro'])}</description>
  <language>{LANGS[l]['html'].lower()}</language>
  <lastBuildDate>{last}</lastBuildDate>
{chr(10).join(items)}
</channel>
</rss>
"""
    write(LANGS[l]["prefix"] + "feed.xml", xml)

def build_sitemap(posts):
    def entry(paths, lastmod):
        alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{h}" href="{url(paths[o])}"/>' for o in ORDER for h in LANGS[o]["hreflang"])
        alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{url(paths["en"])}"/>'
        return "".join(f"""  <url>
    <loc>{url(paths[l])}</loc>
    <lastmod>{lastmod}</lastmod>{alts}
  </url>
""" for l in ORDER)
    today = max([PROFILE_REVISED] + [p["updated"].isoformat() for p in posts[:3]])
    out = entry({l: LANGS[l]["prefix"] for l in ORDER}, today)
    for paths in PROFILE_PATHS.values():
        out += entry(paths, PROFILE_REVISED)
    out += entry(TALKS, TALKS_REVISED)
    out += entry(PRESS, PRESS_REVISED)
    pdates = PROJECT_DATES
    out += entry(TOOLS, max(r["updated"] for r in pdates.values()))
    for t in PROJ["tools"]:
        out += entry({o: projects.tool_path(LANGS[o]["prefix"], t["slug"]) for o in ORDER}, pdates[t["slug"]]["updated"])
    out += entry({l: PRIVACY[l]["path"] for l in ORDER}, PRIVACY_UPDATED)
    if posts:
        out += entry({l: LANGS[l]["prefix"] + "blog/" for l in ORDER}, max(p["updated"] for p in posts).isoformat())
        for p in posts:
            out += entry({l: p["langs"][l]["path"] for l in ORDER}, p["updated"].isoformat())
    out += "  <url>\n    <loc>https://mehmet.akcin.net/games/deha/</loc>\n    <lastmod>2026-12-12</lastmod>\n  </url>\n"
    write("/sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n{out}</urlset>\n')

def build_robots():
    bots = ["Googlebot", "Bingbot", "DuckDuckBot", "Applebot", "Applebot-Extended", "Google-Extended", "PerplexityBot", "Perplexity-User", "OAI-SearchBot", "ChatGPT-User", "Claude-SearchBot", "Claude-User", "CCBot", "Meta-ExternalAgent", "Amazonbot", "YandexBot"]
    txt = "# mehmet.akcin.net: search engines and AI assistants are welcome.\n# Optional plain-text site summary: https://mehmet.akcin.net/llms.txt\n\n"
    txt += "".join(f"User-agent: {b}\n" for b in bots) + "Allow: /\n\nUser-agent: *\nAllow: /\n\nSitemap: https://mehmet.akcin.net/sitemap.xml\n"
    write("/robots.txt", txt)

def strip_html(h):
    # Decorative styles, code in scripts and huge SVG coordinate lists are not article prose.
    h = re.sub(r"<(style|script|svg)\b[^>]*>.*?</\1\s*>", "", h, flags=re.I | re.S)
    h = re.sub(r'(<span class="bar-name">[^<]*)</span>', r"\1: </span>", h)
    h = re.sub(r'(<span class="step-number"[^>]*>[^<]*)</span>', r"\1. </span>", h)
    h = re.sub(r"</b>(?=<details)", "</b>\n", h)
    h = h.replace("</tr>", "\n").replace("</td>", " | ").replace("</th>", " | ").replace("<small>", " — ").replace(" | \n", "\n")
    h = re.sub(r"<li\b[^>]*>", "- ", h)
    h = re.sub(r"<h2[^>]*>", "\n## ", h)
    h = re.sub(r"</(p|li|h2|h3|ul|ol|div|figure|figcaption|summary|details)>", "\n", h)
    h = re.sub(r"<[^>]+>", "", h)
    return html.unescape(re.sub(r"\n{3,}", "\n\n", h)).strip()

def to_markdown(h):
    """Article HTML to plain Markdown that keeps headings, lists, links, emphasis, code and tables."""
    h = re.sub(r"<(style|script|svg|button)\b[^>]*>.*?</\1\s*>", "", h, flags=re.I | re.S)
    h = re.sub(r"<pre[^>]*>\s*(?:<code[^>]*>)?(.*?)(?:</code>)?\s*</pre>", lambda m: "\n```\n" + re.sub(r"<[^>]+>", "", m.group(1)).strip() + "\n```\n", h, flags=re.S)
    h = re.sub(r"<code[^>]*>(.*?)</code>", lambda m: "`" + re.sub(r"<[^>]+>", "", m.group(1)) + "`", h, flags=re.S)
    def link(m):
        href, text = m.group(1), re.sub(r"<[^>]+>", "", m.group(2)).strip()
        if href.startswith("/"): href = SITE + href
        return f"[{text}]({href})" if text else ""
    h = re.sub(r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>', link, h, flags=re.S)
    h = re.sub(r"<(b|strong)\b[^>]*>(.*?)</\1>", r"**\2**", h, flags=re.S)
    h = re.sub(r"<(i|em)\b[^>]*>(.*?)</\1>", r"*\2*", h, flags=re.S)
    for n in (2, 3, 4):
        h = re.sub(rf"<h{n}\b[^>]*>(.*?)</h{n}>", lambda m, n=n: "\n\n" + "#" * n + " " + re.sub(r"<[^>]+>", "", m.group(1)).strip() + "\n\n", h, flags=re.S)
    h = re.sub(r"<blockquote\b[^>]*>(.*?)</blockquote>", lambda m: "\n> " + re.sub(r"<[^>]+>", "", m.group(1)).strip() + "\n", h, flags=re.S)
    h = re.sub(r"<li\b[^>]*>", "\n- ", h)
    h = h.replace("</tr>", " |\n").replace("</td>", " | ").replace("</th>", " | ")
    h = re.sub(r"<tr\b[^>]*>", "| ", h)
    h = re.sub(r"</(p|ul|ol|div|figure|figcaption|summary|details|table)>", "\n\n", h)
    h = re.sub(r"<br\s*/?>", "\n", h)
    h = re.sub(r"<[^>]+>", "", h)
    h = html.unescape(h)
    h = re.sub(r"[ \t]+\n", "\n", h)
    return re.sub(r"\n{3,}", "\n\n", h).strip()

def build_post_markdown(p, l):
    P = p["langs"][l]
    srcs = "".join(f"{i}. [{s[0]}]({s[1]})\n" for i, s in enumerate(p["sources"], 1))
    text = (f"---\ntitle: {json.dumps(P['title'], ensure_ascii=False)}\nauthor: Mehmet Akcin\nlanguage: {LANGS[l]['html']}\n"
            f"published: {p['date'].isoformat()}\nupdated: {p['updated'].isoformat()}\ncanonical: {url(P['path'])}\n---\n\n"
            f"# {P['title']}\n\n{P['subtitle']}\n\nBy [Mehmet Akcin]({SITE}/), {p['date'].isoformat()}\n\n"
            f"{to_markdown(P['body'])}\n\n## {UI[l]['sources']}\n\n{srcs}")
    write(P["path"] + "index.md", text)

def build_llms(posts):
    facts = """# Mehmet Akcin

> Official personal site of Mehmet Akcin: the open-source internet tools he builds (PQ Ready, Menzil, Derbent, piri, Ferman DNS, Peyk DNS, Zamantp, Sancak, Hekim, Kalkan, Nabız) and his work as founder and CEO of EdgeUno. Canonical URL: https://mehmet.akcin.net/

The site is published in four languages with the same content:
- English: https://mehmet.akcin.net/
- Turkish (Türkçe): https://mehmet.akcin.net/tr/
- Spanish, Colombia (Español): https://mehmet.akcin.net/es/
- Portuguese, Brazil (Português): https://mehmet.akcin.net/pt/

## Summary

Mehmet Akcin is the founder and CEO of EdgeUno, a technology company that sells connectivity, edge compute and security in eight countries in the Americas: the United States, Mexico, Brazil, Colombia, Chile, Peru, Argentina and Ecuador. He founded EdgeUno in 2018. He also advises Jerry Tang, CEO of AIB Data Centers, Inc. (NYSE American: AIB). He is based in Miami, Florida, was born in Istanbul, and speaks English, Turkish and Spanish. He is a husband and a father of two.

## Open-source projects (what he is building now)

All free and open source, built in his own time. Each states whether it is post-quantum ready.

- PQ Ready: checks whether a domain's website, every server behind it, subdomains, email, third-party scripts and DNS are ready for post-quantum cryptography, with a 0 to 100 score and fixes. Live at https://pq.akcin.net/ . Source: https://github.com/mhmtkcn/pq (Apache-2.0). Post-quantum ready (TLS 1.3 with X25519 + ML-KEM-768); certificate signature not yet.
- Menzil: a visual traceroute that places every hop on a map using exchange records, router names, RIPE measurements and a speed-of-light check. Live at https://miami.akcin.net/mtr/ . Source: https://github.com/mhmtkcn/menzil (BSD-3-Clause). Does no cryptography itself.
- Derbent: BGP diagnostics for an ASN, IP address or prefix: who announces it, its neighbors, observed AS paths, routing-registry consistency and RPKI origin validation, from RIPE NCC RIS data. Live at https://bgp.akcin.net/ (version 0.4.0; summary for LLMs at https://bgp.akcin.net/llms.txt). Source: https://github.com/mhmtkcn/derbent (BSD-3-Clause). Data: RIPE NCC RIPEstat and RIS, under the RIPEstat terms and conditions.
- piri: an open map of the internet's physical layer: 715 subsea cables, 144 African terrestrial fibre networks, 5,305 data centers and 1,167 internet exchanges, with cable ownership evidence, globe, terrain and 3D city views, and optional earthquake, storm, satellite and population density layers, plus network (ASN) and country lookups. Live at https://piri.akcin.net/ (version 1.1.2; machine-readable summary at https://piri.akcin.net/llms.txt). Source: https://github.com/mhmtkcn/piri (MIT; changelog at https://github.com/mhmtkcn/piri/blob/main/CHANGELOG.md). Post-quantum ready. Data: PeeringDB (AUP), TeleGeography (CC BY-NC-SA 3.0, so non-commercial), AfTerFibre contributors (CC BY 4.0), OpenFreeMap/OpenMapTiles/OpenStreetMap contributors (ODbL), NASA GIBS, Mapterhorn, USGS, NASA EONET, Wikidata (CC0), CelesTrak, GCAT (CC BY 4.0) and GHSL population data from the European Commission JRC (CC BY 4.0); full credits at https://piri.akcin.net/web/credits.html
- Ferman DNS: a small authoritative-only DNS server for Linux. https://github.com/mhmtkcn/ferman-dns (BSD-3-Clause). An optional offline tool checks signatures, parent DS records and rollover timing. It does not sign or retire keys.
- Peyk DNS: a small recursive-only DNS resolver for Linux with DNSSEC validation. https://github.com/mhmtkcn/peyk-dns (BSD-3-Clause). Post-quantum ready for DNS over TLS and HTTPS; plain DNS on port 53 is not.
- Zamantp: a small NTP server for Linux with Network Time Security. https://github.com/mhmtkcn/zamantp (BSD-3-Clause). Post-quantum ready for NTS; plain NTP is not.
- Sancak: a small announce-only BGP speaker for anycast services on Linux, with health checks, BFD and TCP-AO. https://github.com/mhmtkcn/sancak (BSD-3-Clause). Post-quantum ready with TCP-AO; TCP-MD5 sessions and RPKI signatures are not.
- Hekim: keeps Linux servers patched against critical CVEs. Twice a day it reads cve.now and the CISA KEV catalogue, installs the distribution's security updates (apt, dnf, yum, zypper, apk, pacman) or, in notify-only mode, just reports what is waiting; either way it reports what needs a person by login notice (MOTD), email and SNMP trap. https://github.com/mhmtkcn/hekim (BSD-3-Clause). Post-quantum ready: feeds and email accept only TLS 1.3 with X25519 + ML-KEM-768, and SNMP traps use SNMPv3 with SHA-512 and AES-256; certificate signatures and distribution package signatures are not post-quantum yet.
- Kalkan: a careful hardening tool for Linux and BSD servers (Ubuntu, Debian, RHEL, Rocky Linux, AlmaLinux, FreeBSD, OpenBSD). It audits effective SSH settings and the native firewall (nftables, PF), writes a reviewable JSON plan, and applies changes only as root from an out-of-band console with explicit approval: staged sshd_config with backup and validation, one-command rollback, and an optional Linux nftables rule limiting SSH to trusted management networks. Version 0.1, experimental. https://github.com/mhmtkcn/kalkan (Apache-2.0). Does no cryptography and makes no network connections; it does not yet check SSH post-quantum key exchange.
- Nabız: an independent health watchdog for Linux servers, standard library only, no telemetry. It watches CPU, memory, swap, disk space and inodes on chosen paths, RX/TX bandwidth against configured capacity, interface state and named systemd units; `nabiz check` takes two samples and changes nothing, `nabiz watch` reports transitions and sends alerts and recoveries to Slack or a JSON webhook. Version 0.1, experimental. https://github.com/mhmtkcn/nabiz (Apache-2.0). Post-quantum: webhook delivery uses TLS 1.3 offering hybrid ML-KEM key exchange (X25519MLKEM768, SecP256r1MLKEM768, SecP384r1MLKEM1024); strict mode refuses non-hybrid handshakes, the default mode falls back to classical TLS 1.3 with a warning; certificate signatures are not post-quantum yet.
- Ferman, Peyk, Zamantp and Sancak install with Homebrew: brew install mhmtkcn/tap/<name>
- Every tool has its own page in four languages, listed at https://mehmet.akcin.net/tools/ (for example https://mehmet.akcin.net/tools/pq/ and https://mehmet.akcin.net/tr/tools/pq/)

## Home network software for Mac

- DeviceHawk (formerly Bekchi) is in private testing for Mac. It helps people identify devices and check software versions. The old Bekchi build is retired. https://mehmet.akcin.net/tools/bekchi/

## Key facts

- Role: Founder and CEO, EdgeUno (founded 2018, headquartered in Miami). EdgeUno is a technology company, not a telecom carrier: connectivity, edge compute and security.
- Advisor to the CEO of AIB Data Centers, Inc. (NYSE American: AIB)
- EdgeUno's network is AS7195. As of December 2026 it ranks #19 worldwide in CAIDA's AS Rank, the highest of any Latin American network: https://asrank.caida.org/asns/7195
- Named inventor on 10 granted US patents in DNS security, network attack mitigation and content delivery (assigned to Microsoft Technology Licensing): https://patents.justia.com/inventor/mehmet-akcin
- Career before EdgeUno, in order: founded IX.PR (first internet exchange point in the Caribbean), ICANN (Chief Engineer, 2006-2013), Microsoft (Director, Network Planning, 2013-2016), Yahoo (Senior Director, Global Network Infrastructure, 2016-2018), then advisory work for network operators, CDNs, SpaceX and the United Nations (2018-2020) alongside founding EdgeUno in 2018
- At ICANN (2006–2013), Mehmet helped deploy anycast for L-root, served on the original Root DNSSEC Design Team and ran the first production root KSK ceremony on June 16, 2010. https://www.iana.org/dnssec/ceremonies/1
- Talks, panels, interviews and technical acknowledgments: https://mehmet.akcin.net/talks/
- Press coverage, his Forbes column and EdgeUno press releases: https://mehmet.akcin.net/press/
- Created Infrapedia, a map of internet infrastructure. He is no longer affiliated with it.
- Education: Harvard Business School (Owner/President Management Program, OPM 65, 2024-2026), Stanford Graduate School of Business (Stanford Executive Program, 2025-2026), Columbia University (M.S., Technology Management, 2016-2018), Inter American University of Puerto Rico (B.S., Computer Science, San Juan, completed 2006)
- Member of YPO (Miami)
- Interests: data centers, GPU compute, cybersecurity, space communications, content delivery, subsea cables, DNS
- Former national soccer referee for college soccer; Beşiktaş fan

## Why he started EdgeUno

He has keratoconus and travelled to Colombia looking for treatment. While there he noticed how slow the internet was, looked into why, and built EdgeUno through four acquisitions and partnerships.

## Giving back

Since 2023 EdgeUno has partnered with SEE International and sponsored eye surgeries for more than 200 people in South America. He has volunteered at the largest homeless shelter in Silicon Valley and with Special Olympics.

## Teaching, talks and technical work

- [Guest lectures](https://mehmet.akcin.net/teaching/)
- [Speaker kit](https://mehmet.akcin.net/speaker/)
- [Public impact records](https://mehmet.akcin.net/impact/)
- [Research notes](https://mehmet.akcin.net/research/)
- [Patents](https://mehmet.akcin.net/patents/)
- [Behind the Internet](https://mehmet.akcin.net/behind-the-internet/)

## Contact

- Book time: https://mehmet.edgeuno.com
- LinkedIn: https://www.linkedin.com/in/mehmet
- X: https://x.com/mhmdatx
- GitHub: https://github.com/mhmtkcn
- Company: https://edgeuno.com/

## Not the same person

He is not the actor or cinematographer with a similar name listed on film databases.
"""
    # Extract the accepted upstream fixes from the maintained homepage section.
    # Keep pending proposals separate so the summary never calls them merged.
    with open(os.path.join(HOME_DIR, "05-upstream.html"), encoding="utf-8") as f:
        contributions = f.read()
    facts += "\n## Verified upstream open-source contributions\n\n"
    facts += "Only pull requests already merged by upstream maintainers are listed here. See https://mehmet.akcin.net/#contributions for context.\n\n"
    for link, label, desc in re.findall(r'<li><a href="(https://github\.com/[^"]+/pull/\d+)" aria-label="([^"]+)"><b>[^<]+</b></a>\s*(.*?)</li>', contributions, re.S):
        facts += f"- [{html.unescape(label)}]({link}): {strip_html(desc)}\n"
    for record in upstream.extra_records(UPSTREAM, contributions):
        label = upstream.repo(record["url"]) + " #" + record["url"].rsplit("/", 1)[1]
        title = record["title"].replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]").replace("\n", " ")
        facts += f"- [{label}]({record['url']}): {title}\n"
    summary, pending = upstream.summaries(UPSTREAM, "en")
    facts += f"\n{summary}\n\n{pending}\n"
    facts += "\nOpen proposals (not accepted fixes): https://github.com/search?q=is%3Apr+is%3Aopen+is%3Apublic+author%3Amhmtkcn+-user%3Amhmtkcn&type=pullrequests\n"
    facts += "\n## Public profiles\n\n- [EdgeUno](https://edgeuno.com/our_team/mehmet-akcin/)\n- [GitHub](https://github.com/mhmtkcn)\n- [LinkedIn](https://www.linkedin.com/in/mehmet)\n- [X](https://x.com/mhmdatx)\n- [Granted patents](https://patents.justia.com/inventor/mehmet-akcin)\n"
    facts += "\n## Writing and speaking\n\n- [Blog](https://mehmet.akcin.net/blog/)\n- [Talks and interviews](https://mehmet.akcin.net/talks/)\n- [In the press](https://mehmet.akcin.net/press/)\n- [RSS](https://mehmet.akcin.net/feed.xml)\n"
    facts += "\n## In the press\n\nHeadlines as published. Type in brackets; sponsored pieces are marked.\n\n" + "".join(
        f"- {e['date']} · {e['outlet']} [{press.LABELS[e['type']][0]}]: [{e['title']}]({e['url']})\n" for e in press.items())
    blog = "\n## Blog posts\n\nEach post is published in English, Turkish, Spanish and Portuguese. Full English text: https://mehmet.akcin.net/llms-full.txt . Every post also has a Markdown copy at the same address plus index.md, in every language.\n\n"
    for p in posts:
        P = p["langs"]["en"]
        blog += f"- [{P['title']}]({url(P['path'])}) ({p['date'].isoformat()}; Markdown: {url(P['path'] + 'index.md')}): {P['description']}\n"
        blog += "  Translations: " + ", ".join(f"{LANGS[o]['name']} {url(p['langs'][o]['path'])}" for o in ORDER if o != "en") + "\n"
    write("/llms.txt", facts + (blog if posts else ""))
    full = facts
    for p in posts:
        P = p["langs"]["en"]
        full += f"\n\n---\n\n# {P['title']}\n\n{P['subtitle']}\n\nBy Mehmet Akcin, {fdate(p['date'], 'en')}. URL: {url(P['path'])}\n\n{strip_html(P['body'])}\n\n{strip_html(visual_panel(p, 'en'))}\n\n## Sources\n\n" + "\n".join(f"- {s[0]}: {s[1]}" for s in p["sources"]) + "\n"
    write("/llms-full.txt", full)

def build_privacy(l):
    P = PRIVACY[l]
    paths = {o: PRIVACY[o]["path"] for o in ORDER}
    contact = os.environ.get("SITE_CONTACT_EMAIL", "").strip()
    if not contact:
        # Contact address is supplied by the site owner at build time; keep the published privacy pages as they are.
        if l == ORDER[0]: print("privacy pages kept as published (set SITE_CONTACT_EMAIL to regenerate them)")
        return
    em = "".join(f"&#{ord(c)};" for c in contact)
    mailto = "".join(f"&#{ord(c)};" for c in "mailto:")
    body = P["body"].replace("%%EMAIL%%", f'<a href="{mailto}{em}">{em}</a>')
    d = dt.date.fromisoformat(PRIVACY_UPDATED)
    ld = {"@context": "https://schema.org", "@type": "WebPage", "@id": url(P["path"]) + "#page", "name": P["title"], "url": url(P["path"]),
          "inLanguage": LANGS[l]["html"], "dateModified": PRIVACY_UPDATED, "about": {"@id": SITE + "/#person"}}
    page = head(l, P["meta_title"], P["desc"], P["path"], paths, "website", url("/og/default.png"), "Mehmet Akcin", ld) + bar(l, paths, active=None) + f"""
  <div class="crumbs"><a href="{LANGS[l]['prefix']}">mehmet.akcin.net</a> / {P['link'].lower()}</div>
  <header class="post-head"><h1>{P['title']}</h1><p class="dek">{esc(P['dek'])}</p></header>
  <div class="prose">
{body}
    <p class="byline"><span>{PRIVACY_UPDATED_LABEL[l]}: <time datetime="{PRIVACY_UPDATED}">{fdate(d, l)}</time></span></p>
  </div>
""" + foot(l, paths, analytics=False)
    write(P["path"] + "index.html", page)

def build_404():
    paths = {l: LANGS[l]["prefix"] for l in ORDER}
    links = "".join(f'<a href="{LANGS[l]["prefix"]}" hreflang="{LANGS[l]["html"]}" lang="{LANGS[l]["html"]}" data-l="{l}"><span class="fl">{flag(LANGS[l]["flag"])}</span>{LANGS[l]["name"]}</a>' for l in ORDER)
    body = "".join(f'<p lang="{LANGS[l]["html"]}"><b>{UI[l]["nf_title"]}.</b> {UI[l]["nf_body"]}</p>' for l in ORDER)
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": "404"}
    page = head("en", "404 | Mehmet Akcin", UI["en"]["nf_body"], "/404.html", paths, "website", url("/og/default.png"), "Mehmet Akcin", ld, noindex=True) + bar("en", paths, False) + f"""
  <header class="post-head" style="margin-top:60px"><h1>404</h1>{body}</header>
  <div class="alsoin">{links}</div>
""" + foot("en", paths, analytics=False)
    write("/404.html", page)

# ---------------------------------------------------------------- images
def build_images(posts):
    from PIL import Image, ImageDraw, ImageFont
    os.makedirs(os.path.join(ROOT, "og"), exist_ok=True)
    F = "/usr/share/fonts/opentype/inter/"
    def font(name, size):
        for n in [name, "Inter-Bold.otf", "Inter-Regular.otf"]:
            try: return ImageFont.truetype(F + n, size)
            except Exception: pass
        return ImageFont.load_default()
    with Image.open(os.path.join(ROOT, "mehmet-akcin.jpg")) as portrait:
        head_img = portrait.convert("RGB").resize((132, 132))
    mask = Image.new("L", (132, 132), 0); ImageDraw.Draw(mask).ellipse((0, 0, 131, 131), fill=255)
    def card(title, kicker, out):
        W, H = 1200, 630
        im = Image.new("RGB", (W, H), "#f6f9fe")
        g = Image.new("RGB", (W, H)); gd = ImageDraw.Draw(g)
        for x in range(W):
            t = x / W; gd.line([(x, 0), (x, H)], fill=(int(31 + (14 - 31) * t), int(95 + (165 - 95) * t), int(224 + (233 - 224) * t)))
        im.paste(g, (0, 0), Image.new("L", (W, H), 255).point(lambda v: 255))
        d = ImageDraw.Draw(im)
        for x in range(0, W, 48): d.line([(x, 0), (x, H)], fill=(255, 255, 255, 20), width=1)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        for x in range(0, W, 48): od.line([(x, 0), (x, H)], fill=(255, 255, 255, 18))
        for y in range(0, H, 48): od.line([(0, y), (W, y)], fill=(255, 255, 255, 18))
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB"); d = ImageDraw.Draw(im)
        d.text((72, 70), kicker, font=font("Inter-Medium.otf", 30), fill=(220, 236, 255))
        f = font("Inter-Bold.otf", 64); words, lines, line = title.split(), [], ""
        for w_ in words:
            test = (line + " " + w_).strip()
            if d.textlength(test, font=f) > W - 144: lines.append(line); line = w_
            else: line = test
        lines.append(line)
        if len(lines) > 4:
            f = font("Inter-Bold.otf", 52); lines, line = [], ""
            for w_ in words:
                test = (line + " " + w_).strip()
                if d.textlength(test, font=f) > W - 144: lines.append(line); line = w_
                else: line = test
            lines.append(line)
        y = 140
        for ln in lines[:5]:
            d.text((72, y), ln, font=f, fill="white"); y += int(f.size * 1.15)
        im.paste(head_img, (72, H - 190), mask)
        d.text((228, H - 160), "Mehmet Akcin", font=font("Inter-Bold.otf", 34), fill="white")
        d.text((228, H - 115), "mehmet.akcin.net", font=font("Inter-Medium.otf", 26), fill=(220, 236, 255))
        im.save(os.path.join(ROOT, out.lstrip("/")), optimize=True)
    card("Mehmet Akcin — Founder & CEO, EdgeUno", "mehmet.akcin.net", "/og/default.png")
    for p in posts:
        for l in ORDER:
            card(p["langs"][l]["card"], UI[l]["blog"].upper() + " · " + fdate(p["date"], l), f"/og/{p['id']}-{l}.png")
    # icons
    ic = Image.new("RGB", (180, 180), "#1f5fe0"); d = ImageDraw.Draw(ic)
    d.line([(52, 62), (90, 92), (52, 122)], fill="white", width=16, joint="curve"); d.line([(100, 128), (138, 128)], fill="white", width=16)
    ic.save(os.path.join(ROOT, "apple-touch-icon.png"))
    ic.save(os.path.join(ROOT, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)])
    write("/favicon.svg", "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='14' fill='#1f5fe0'/><path d='M16 22l12 10-12 10' fill='none' stroke='#fff' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/><path d='M34 44h14' stroke='#fff' stroke-width='6' stroke-linecap='round'/></svg>")

# ---------------------------------------------------------------- io
def write(path, text):
    full = os.path.join(ROOT, path.lstrip("/"))
    if full.endswith("/"): full += "index.html"
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f: f.write(text)

STYLE = ""
STYLE_HREF = ""


def publish_shared_style(pages):
    """Write the shared stylesheet once, under a content hash, so every page after the first loads it from cache."""
    global STYLE, STYLE_HREF
    import hashlib, glob
    STYLE = extract_style(pages["en"])
    digest = hashlib.sha256(STYLE.encode("utf-8")).hexdigest()[:10]
    STYLE_HREF = f"/assets/site.{digest}.css"
    for old in glob.glob(os.path.join(ROOT, "assets", "site.*.css")):
        if not old.endswith(f"site.{digest}.css"):
            os.remove(old)
    write(STYLE_HREF, STYLE.strip() + "\n")
    for l in ORDER:
        path = os.path.join(ROOT, LANGS[l]["prefix"].lstrip("/"), "index.html")
        with open(path, encoding="utf-8") as f:
            html_text = f.read()
        inline = "<style>" + STYLE + "</style>"
        if inline not in html_text:
            raise SystemExit(f"[{l}] shared style block not found in homepage")
        with open(path, "w", encoding="utf-8") as f:
            f.write(html_text.replace(inline, f'<link rel="stylesheet" href="{STYLE_HREF}">', 1))


CSP_MARK = "<!--csp-->"
SECURITY_SKIP = ("games/", "src/", "content/", "node_modules/", "google")

def csp_for(page):
    """A strict per-page policy. Inline scripts are allowed only by their exact SHA-256 hash."""
    hashes = []
    for attrs, body in re.findall(r"<script\b([^>]*)>(.*?)</script>", page, flags=re.S):
        if "src=" in attrs or "application/ld+json" in attrs:
            continue
        digest = base64.b64encode(hashlib.sha256(body.encode("utf-8")).digest()).decode()
        hashes.append(f"'sha256-{digest}'")
    scripts = " ".join(["'self'"] + sorted(set(hashes)))
    return ("default-src 'self'; "
            f"script-src {scripts}; "
            "style-src 'self' 'unsafe-inline'; "
            "img-src 'self' data: https://mhmtkcn.goatcounter.com; "
            "font-src 'self'; "
            "connect-src 'self'; "
            "frame-src 'none'; "
            "form-action 'self' https://pq.akcin.net https://miami.akcin.net; "
            "base-uri 'self'; object-src 'none'; upgrade-insecure-requests")

def secure_pages():
    for folder, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for name in files:
            if not name.endswith(".html"):
                continue
            full = os.path.join(folder, name)
            rel = os.path.relpath(full, ROOT).replace(os.sep, "/")
            if rel.startswith(SECURITY_SKIP):
                continue
            with open(full, encoding="utf-8") as f:
                page = f.read()
            clean = re.sub(re.escape(CSP_MARK) + r".*?" + re.escape(CSP_MARK) + "\n", "", page, flags=re.S)
            if 'http-equiv="Content-Security-Policy"' in clean or '<meta charset="utf-8">' not in clean:
                continue
            block = (f'{CSP_MARK}<meta http-equiv="Content-Security-Policy" content="{csp_for(clean)}">\n'
                     f'<meta name="referrer" content="strict-origin-when-cross-origin">{CSP_MARK}\n')
            new = clean.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n' + block, 1)
            if new != page:
                with open(full, "w", encoding="utf-8") as f:
                    f.write(new)

def main():
    posts = load_posts()
    pages = build_home(posts)
    publish_shared_style(pages)
    for l in ORDER:
        build_profile(l, pages[l], posts)
        build_blog_index(posts, l)
        build_talks(posts, l)
        build_press(l)
        build_tools(l)
        build_feed(posts, l)
        for p in posts:
            build_post(p, l, posts)
            build_post_markdown(p, l)
        build_privacy(l)
    build_sitemap(posts); build_robots(); build_llms(posts); build_404(); build_images(posts)
    # Pages kept from an earlier build (privacy, without SITE_CONTACT_EMAIL) must point at the current stylesheet.
    for l in ORDER:
        kept = os.path.join(ROOT, PRIVACY[l]["path"].lstrip("/"), "index.html")
        if os.path.exists(kept):
            with open(kept, encoding="utf-8") as f:
                old = f.read()
            new = re.sub(r"/assets/site\.[0-9a-f]{10}\.css", STYLE_HREF, old)
            # Keep the contact address and policy text verbatim while refreshing the shared header.
            paths = {o: PRIVACY[o]["path"] for o in ORDER}
            header = bar(l, paths, "").split('<header class="bar">')[1].split('</header>')[0]
            new = re.sub(r'(<header class="bar">).*?(</header>)',
                         lambda match: match[1] + header + match[2], new, count=1, flags=re.S)
            if new != old:
                with open(kept, "w", encoding="utf-8") as f:
                    f.write(new)
    secure_pages()
    open(os.path.join(ROOT, ".nojekyll"), "w").close()
    print(f"built {len(ORDER)} languages, {len(posts)} post(s)")

if __name__ == "__main__":
    main()
