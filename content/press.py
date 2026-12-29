"""Press archive: articles about Mehmet Akcin and EdgeUno, his bylines, and press releases.
Headlines stay in the language they were published in. Mark sponsored pieces as "partner"."""
import json
from html import escape as esc
from pathlib import Path

LANG_INDEX = ("en", "tr", "es", "pt")

LABELS = {
    "title": ("In the press", "Basında", "En la prensa", "Na imprensa"),
    "intro": (
        "Articles about EdgeUno and me, the column I wrote for Forbes, and the press releases we’ve put out with partners since 2019. Podcasts and spoken interviews are on the talks page.",
        "2019’dan bu yana EdgeUno ve benim hakkımda çıkan yazılar, Forbes için yazdığım makale ve iş ortaklarımızla yayımladığımız basın bültenleri. Podcast’ler ve sözlü röportajlar konuşmalar sayfasında.",
        "Artículos sobre EdgeUno y sobre mí, la columna que escribí para Forbes y los comunicados que hemos publicado con nuestros socios desde 2019. Los pódcast y las entrevistas están en la página de charlas.",
        "Matérias sobre a EdgeUno e sobre mim, o artigo que escrevi para a Forbes e os comunicados que publicamos com parceiros desde 2019. Podcasts e entrevistas em áudio ou vídeo ficam na página de palestras."),
    "search_description": (
        "Explore press coverage of Mehmet Akcin and EdgeUno, his Forbes column, and partner press releases since 2019.",
        "2019’dan bu yana Mehmet Akcin ve EdgeUno hakkında çıkan haberleri, Forbes makalesini ve iş ortaklarıyla yayımlanan basın bültenlerini inceleyin.",
        "Consulta la cobertura de Mehmet Akcin y EdgeUno, su columna de Forbes y los comunicados publicados con socios desde 2019.",
        "Veja a cobertura de Mehmet Akcin e EdgeUno, seu artigo na Forbes e os comunicados publicados com parceiros desde 2019."),
    "talks": ("Talks and interviews", "Konuşmalar ve röportajlar", "Charlas y entrevistas", "Palestras e entrevistas"),
    "search": ("Search outlet, partner or topic", "Yayın, iş ortağı veya konu ara", "Buscar medio, socio o tema", "Buscar veículo, parceiro ou tema"),
    "type": ("All types", "Tüm türler", "Todos los tipos", "Todos os tipos"),
    "reset": ("Reset", "Temizle", "Limpiar", "Limpar"),
    "byline": ("My column", "Benim yazım", "Columna mía", "Artigo meu"),
    "interview": ("Interview", "Röportaj", "Entrevista", "Entrevista"),
    "profile": ("Company profile", "Şirket profili", "Perfil de la empresa", "Perfil da empresa"),
    "news": ("News", "Haber", "Noticia", "Notícia"),
    "release": ("Press release", "Basın bülteni", "Comunicado de prensa", "Comunicado à imprensa"),
    "company": ("EdgeUno announcement", "EdgeUno duyurusu", "Anuncio de EdgeUno", "Anúncio da EdgeUno"),
    "partner": ("Sponsored", "Sponsorlu içerik", "Contenido patrocinado", "Conteúdo patrocinado"),
    "quoted": ("quotes me", "benden alıntı var", "me citan", "com citação minha"),
    "read": ("Read", "Oku", "Leer", "Ler"),
    "media": ("Media requests", "Basın talepleri", "Solicitudes de prensa", "Pedidos de imprensa"),
    "mediatext": (
        "Writing about internet infrastructure in Latin America? Get in touch.",
        "Latin Amerika’daki internet altyapısı hakkında mı yazıyorsunuz? Bana yazın.",
        "¿Escribe sobre infraestructura de internet en América Latina? Escríbame.",
        "Está escrevendo sobre infraestrutura de internet na América Latina? Fale comigo."),
}

TYPES = ("byline", "interview", "profile", "news", "release", "company", "partner")

SCRIPT = r"""
(function () {
  const form = document.getElementById('filters');
  const rows = Array.from(document.querySelectorAll('.ledger li'));
  const count = document.getElementById('matches');
  const fold = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/ı/g, 'i');
  const index = rows.map(row => fold(row.textContent + ' ' + row.dataset.date));
  function update() {
    const terms = fold(form.elements.query.value.trim()).split(/\s+/);
    const type = form.elements.type.value;
    let visible = 0;
    rows.forEach((row, i) => {
      row.hidden = (type && row.dataset.type !== type) || !terms.every(term => index[i].includes(term));
      if (!row.hidden) visible++;
    });
    count.textContent = visible + ' / ' + rows.length;
  }
  form.addEventListener('input', update);
  form.addEventListener('submit', event => event.preventDefault());
  form.addEventListener('reset', () => requestAnimationFrame(update));
  form.hidden = false;
  update();
})();
"""

CSS = """
.ledger .tag {display:inline;font:13px var(--mono);color:var(--muted)}
.ledger .tag.partner {color:var(--cyan)}
.archive .media {border-top:1px solid var(--line);padding-top:18px}
"""


def items():
    data = json.loads(Path(__file__).with_suffix(".json").read_text(encoding="utf-8"))
    for e in data:
        if e["type"] not in TYPES or not e["url"].startswith("https://"):
            raise ValueError(e)
    return sorted(data, key=lambda e: e["date"], reverse=True)


def render(lang, date_label, talks_path, contact_path):
    i = LANG_INDEX.index(lang)
    t = {key: labels[i] for key, labels in LABELS.items()}
    rows = []
    entries = items()
    for e in entries:
        details = [esc(e["outlet"]), f'<span class="tag {e["type"]}">{esc(t[e["type"]])}</span>']
        if e["quoted"] and e["type"] not in ("byline", "interview"):
            details.append(esc(t["quoted"]))
        rows.append(f"""<li data-type="{e['type']}" data-date="{e['date']}">
  <time datetime="{e['date']}">{esc(date_label(e['date']))}</time>
  <div><strong lang="en">{esc(e['title'])}</strong><small>{' · '.join(details)}</small></div>
  <div><a href="{esc(e['url'])}" rel="noopener">{esc(t['read'])} ↗</a></div>
</li>""")
    present = [k for k in TYPES if any(e["type"] == k for e in entries)]
    options = "".join(f'<option value="{k}">{esc(t[k])}</option>' for k in present)
    body = f"""<div class="archive">
<header class="post-head">
  <div class="eyebrow">Mehmet Akcin · EdgeUno · {entries[-1]['date'][:4]}–{entries[0]['date'][:4]}</div>
  <h1>{esc(t['title'])}</h1>
  <p class="dek">{esc(t['intro'])}</p>
  <a href="{talks_path}">{esc(t['talks'])} →</a>
</header>
<form id="filters" hidden>
  <input type="search" name="query" aria-label="{t['search']}" placeholder="{t['search']}">
  <select name="type" aria-label="{t['type']}"><option value="">{t['type']}</option>{options}</select>
  <button type="reset">{t['reset']}</button>
</form>
<output id="matches" aria-live="polite">{len(rows)}</output>
<ol class="ledger">
{chr(10).join(rows)}
</ol>
<section class="media">
  <h2>{esc(t['media'])}</h2>
  <p>{esc(t['mediatext'])} <a href="{contact_path}">{esc(t['media'])} →</a></p>
</section>
</div>
<script>{SCRIPT}</script>"""
    return t["title"], t["intro"], body, entries
