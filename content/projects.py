"""Tools: one data file (projects.json) renders the homepage tool list, the /tools/ index
and one page per tool, in English, Turkish, Spanish and Portuguese."""
import json
from html import escape as esc
from pathlib import Path

LANG_INDEX = ("en", "tr", "es", "pt")

LABELS = {
    "all": ("See all {n} tools", "{n} aracın hepsini gör", "Ver las {n} herramientas", "Ver as {n} ferramentas"),
    "index_title": ("Tools", "Araçlar", "Herramientas", "Ferramentas"),
    "meta_title": ("Free internet tools by Mehmet Akcin", "Mehmet Akcin’in ücretsiz internet araçları",
                   "Herramientas gratuitas de internet de Mehmet Akcin", "Ferramentas gratuitas de internet de Mehmet Akcin"),
    "details": ("Details", "Ayrıntılar", "Detalles", "Detalhes"),
    "install": ("Install", "Kurulum", "Instalación", "Instalação"),
    "copy": ("Copy", "Kopyala", "Copiar", "Copiar"),
    "copied": ("Copied", "Kopyalandı", "Copiado", "Copiado"),
    "pq": ("Post-quantum status", "Kuantum sonrası durum", "Estado poscuántico", "Status pós-quântico"),
    "related": ("Related tools", "İlgili araçlar", "Herramientas relacionadas", "Ferramentas relacionadas"),
    "home": ("Home", "Ana sayfa", "Inicio", "Início"),
    "name_origin": ("The name", "Adın anlamı", "El nombre", "O nome"),
}


def _t(key, lang):
    return LABELS[key][LANG_INDEX.index(lang)]


def load():
    data = json.loads(Path(__file__).with_suffix(".json").read_text(encoding="utf-8"))
    groups = {g["id"] for g in data["groups"]}
    slugs = [t["slug"] for t in data["tools"]]
    if len(slugs) != len(set(slugs)):
        raise ValueError("duplicate tool slug")
    for f in data["featured"]:
        if f not in slugs:
            raise ValueError(f"featured tool not found: {f}")
    for t in data["tools"]:
        if t["group"] not in groups:
            raise ValueError(f"{t['slug']}: unknown group {t['group']}")
        if t["pq"]["state"] not in ("ready", "none"):
            raise ValueError(f"{t['slug']}: pq.state must be ready or none")
        for lang in LANG_INDEX:
            for field in (t["tagline"], t["origin"], t["about"], t["pq"]["label"], t["pq"]["detail"]):
                if lang not in field or not field[lang]:
                    raise ValueError(f"{t['slug']}: missing {lang} text")
            for link in t["links"]:
                if lang not in link["href"] or lang not in link["label"]:
                    raise ValueError(f"{t['slug']}: link missing {lang}")
    return data


def tool_path(prefix, slug):
    return f"{prefix}tools/{slug}/"


def led(t, lang):
    cls = "ready" if t["pq"]["state"] == "ready" else "na"
    label = esc(t["pq"]["label"][lang])
    return f'<b class="led {cls}" title="{label}"><span class="vh">{label}</span></b>'


def _named(label, name):
    """Give generic link text ("Read more") the tool's name for screen readers and search engines."""
    if name.lower() in label.lower():
        return esc(label)
    return f'{esc(label)}<span class="vh"> ({esc(name)})</span>'


def links_html(t, lang):
    return "".join(
        f'<a class="btn{" primary" if a["primary"] else ""}" href="{esc(a["href"][lang])}">{_named(a["label"][lang], t["name"])}</a>'
        for a in t["links"])


def card(t, lang):
    """The full card, as on the /tools/ index (the date line is added by build.project_dates)."""
    paras = "".join(f"<p>{p}</p>" for p in t["about"][lang])
    install = ""
    if t.get("install"):
        install = (f'<div class="install"><code tabindex="0">{esc(t["install"])}</code>'
                   f'<button type="button" class="copy" data-done="{_t("copied", lang)}">{_t("copy", lang)}</button></div>')
    na = ' class="na"' if t["pq"]["state"] == "none" else ""
    return f"""        <article class="proj" id="p-{t['slug']}">
          <div class="pname"><code>{esc(t['name'])}</code><small>{esc(t['origin'][lang])}</small></div>
          <div class="pbody">
            {paras}
            <p class="pq"><b{na}>{esc(t['pq']['label'][lang])}</b><span>{t['pq']['detail'][lang]}</span></p>
            {install}
          </div>
          <div class="plinks">{links_html(t, lang)}</div>
        </article>"""


def row(t, lang, prefix):
    return (f'          <li class="trow" id="p-{t["slug"]}"><a href="{tool_path(prefix, t["slug"])}">'
            f'<code>{esc(t["name"])}</code><span>{esc(t["tagline"][lang])}</span></a>{led(t, lang)}</li>')


def feature(t, lang, prefix):
    primary = next((a for a in t["links"] if a["primary"]), None)
    first = (f'<a class="btn primary" href="{esc(primary["href"][lang])}">{_named(primary["label"][lang], t["name"])}</a>'
             if primary else "")
    return f"""        <article class="feat card" id="p-{t['slug']}">
          <div class="fhead"><code>{esc(t['name'])}</code>{led(t, lang)}</div>
          <p>{esc(t['tagline'][lang])}</p>
          <div class="plinks">{first}<a class="btn" href="{tool_path(prefix, t['slug'])}">{_named(_t('details', lang), t['name'])}</a></div>
        </article>"""


def home_section(data, lang, prefix):
    by_slug = {t["slug"]: t for t in data["tools"]}
    feats = "\n".join(feature(by_slug[s], lang, prefix) for s in data["featured"])
    groups = []
    for g in data["groups"]:
        rows = [row(t, lang, prefix) for t in data["tools"] if t["group"] == g["id"] and t["slug"] not in data["featured"]]
        if rows:
            groups.append(f"""      <div class="tgroup">
        <h3>{esc(g['title'][lang])}</h3>
        <ul class="tlist">
{chr(10).join(rows)}
        </ul>
      </div>""")
    n = len(data["tools"])
    return f"""<div class="sh"><span class="num">01</span><h2>{esc(data['section']['title'][lang])}</h2><p>{data['section']['intro'][lang]}</p></div>
      <div class="feats">
{feats}
      </div>
      <div class="tgroups">
{chr(10).join(groups)}
      </div>
      <p class="alltools"><a href="{prefix}tools/">{_t('all', lang).format(n=n)} →</a></p>"""


def index_body(data, lang, prefix):
    parts = []
    for g in data["groups"]:
        cards = "\n".join(card(t, lang) for t in data["tools"] if t["group"] == g["id"])
        note = f'\n        <p class="kitnote">{g["note"][lang]}</p>' if g.get("note") else ""
        parts.append(f"""      <div class="group">
        <div class="group-h"><h2>{esc(g['title'][lang])}</h2><p>{g['intro'][lang]}</p></div>
        <div class="pgrid">
{cards}
        </div>{note}
      </div>""")
    return f"""<div class="tools-page" id="projects">
<header class="post-head">
  <h1>{_t('index_title', lang)}</h1>
  <p class="dek">{data['section']['intro'][lang]}</p>
</header>
{chr(10).join(parts)}
</div>"""


def tool_body(data, t, lang, prefix, dates_html):
    g = next(x for x in data["groups"] if x["id"] == t["group"])
    paras = "".join(f"<p>{p}</p>" for p in t["about"][lang])
    install = ""
    if t.get("install"):
        install = f"""<section class="tsec"><h2>{_t('install', lang)}</h2>
  <div class="install"><code tabindex="0">{esc(t['install'])}</code><button type="button" class="copy" data-done="{_t('copied', lang)}">{_t('copy', lang)}</button></div>
</section>"""
    note = f'<p class="kitnote">{g["note"][lang]}</p>' if g.get("note") else ""
    related = [row(x, lang, prefix) for x in data["tools"] if x["group"] == t["group"] and x["slug"] != t["slug"]]
    related_html = (f'<section class="tsec"><h2>{_t("related", lang)}</h2><ul class="tlist">\n'
                    + "\n".join(related) + "\n</ul></section>") if related else ""
    na = " na" if t["pq"]["state"] == "none" else ""
    return f"""<div class="tool-page">
<nav class="crumbs" aria-label="breadcrumb"><a href="{prefix}">mehmet.akcin.net</a> / <a href="{prefix}tools/">{_t('index_title', lang).lower()}</a> / {esc(t['name'].lower())}</nav>
<header class="post-head">
  <h1><code>{esc(t['name'])}</code></h1>
  <p class="dek">{esc(t['tagline'][lang])}</p>
  <p class="origin"><span>{_t('name_origin', lang)}:</span> {esc(t['origin'][lang])}</p>
  <div class="plinks">{links_html(t, lang)}</div>
</header>
<section class="tsec about">{paras}</section>
{install}
<section class="tsec"><h2>{_t('pq', lang)}</h2>
  <p class="pqbox{na}"><b>{esc(t['pq']['label'][lang])}</b><span>{t['pq']['detail'][lang]}</span></p>
  {note}
</section>
<p class="tdates">{dates_html}</p>
{related_html}
</div>
<script>
document.querySelectorAll('.copy').forEach(function (b) {{
  b.addEventListener('click', function () {{
    var c = b.parentNode.querySelector('code').textContent, label = b.textContent;
    (navigator.clipboard ? navigator.clipboard.writeText(c) : Promise.reject()).then(function () {{
      b.textContent = b.dataset.done; setTimeout(function () {{ b.textContent = label; }}, 1600);
    }}).catch(function () {{}});
  }});
}});
</script>"""


CSS = """
.tool-page, .tools-page {max-width:880px;margin:24px auto 84px}
.tools-page {max-width:1100px}
.tool-page h1 code {font-family:var(--mono);font-size:clamp(34px,5vw,52px);color:var(--ink);background:none;padding:0}
.tool-page .origin {color:var(--muted);font-size:15px;margin:0 0 18px}
.tool-page .origin span {font-family:var(--mono);font-size:12.5px;color:var(--dim)}
.tool-page .plinks {display:flex;flex-wrap:wrap;gap:10px}
.tool-page .tsec {margin:34px 0 0;padding:0;border:0}
.tsec h2 {font-size:20px;margin:0 0 12px}
.tsec.about p {font-size:17.5px;line-height:1.65;max-width:68ch}
.pqbox {display:flex;flex-direction:column;gap:6px;padding:16px 18px;border:1px solid var(--line);border-radius:12px;background:var(--panel);max-width:68ch}
.pqbox b {color:var(--ready);font-weight:600}
.pqbox.na b {color:var(--muted)}
.tdates {margin-top:28px;display:flex;gap:16px;flex-wrap:wrap}
.tools-page .group {margin-top:40px}
.tools-page .group-h h2 {font-size:24px;margin:0}
"""
