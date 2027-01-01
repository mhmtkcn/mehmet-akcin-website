"""Localized public speaking archive. Use the speaker’s topic when the program title is unavailable."""
import json
from html import escape as esc
from pathlib import Path

LABELS = {
    "title": ("Talks & panels", "Konuşmalar ve paneller", "Charlas y paneles", "Palestras e painéis"),
    "intro": (
        "I started out talking about peering in Puerto Rico. Here are the talks, panels and interviews I’ve been able to trace back to a public record.",
        "İlk konularımdan biri Porto Riko’daki ağlar arası trafik alışverişiydi. Burada kayıtlarına ulaşabildiğim konuşmalarım, panellerim ve röportajlarım var.",
        "Uno de mis primeros temas fue el peering en Puerto Rico. Aquí reúno las charlas, los paneles y las entrevistas de los que he encontrado un registro público.",
        "Um dos meus primeiros temas foi o peering em Porto Rico. Reuni aqui as palestras, os painéis e as entrevistas para os quais encontrei um registro público."),
    "search": ("Search topic, event or city", "Konu, etkinlik veya şehir ara", "Buscar tema, evento o ciudad", "Buscar tema, evento ou cidade"),
    "org": ("All organizations", "Tüm kurumlar", "Todas las organizaciones", "Todas as organizações"),
    "role": ("All formats", "Tüm türler", "Todos los formatos", "Todos os formatos"),
    "talk": ("Talk", "Konuşma", "Charla", "Palestra"),
    "panel": ("Panel", "Panel", "Panel", "Painel"),
    "keynote": ("Keynote", "Ana konuşma", "Conferencia magistral", "Palestra principal"),
    "chair": ("Moderator", "Moderatör", "Moderador", "Moderador"),
    "interview": ("Interview", "Röportaj", "Entrevista", "Entrevista"),
    "slides": ("Slides", "Slaytlar", "Diapositivas", "Slides"),
    "report": ("Report", "Rapor", "Reseña", "Relato"),
    "notice": ("Announcement", "Duyuru", "Anuncio", "Anúncio"),
    "transcript": ("Transcript", "Konuşma metni", "Transcripción", "Transcrição"),
    "audio": ("Listen", "Dinle", "Escuchar", "Ouvir"),
    "program": ("Program", "Program", "Programa", "Programa"),
    "listed": ("Title unconfirmed", "Başlık doğrulanmadı", "Título sin confirmar", "Título a confirmar"),
    "reset": ("Reset", "Temizle", "Limpiar", "Limpar"),
    "history": ("DNS history & credits", "DNS tarihi ve katkılar", "Historia del DNS y reconocimientos", "História do DNS e créditos"),
    "thanks": ("Acknowledgments", "Teşekkürler", "Agradecimientos", "Agradecimentos"),
    "design": ("Root DNSSEC Design Team", "Kök DNSSEC tasarım ekibi", "Equipo de diseño de DNSSEC para la raíz", "Equipe de projeto do DNSSEC da raiz"),
    "videos": ("Ceremony recordings", "Tören kayıtları", "Videos de la ceremonia", "Vídeos da cerimônia"),
}

CSS = """
.archive {max-width:980px;margin:52px auto 84px}
.archive .post-head {margin:0 0 26px}
.archive .post-head a {text-decoration:underline;text-underline-offset:4px}
.archive form:not([hidden]) {display:flex;gap:10px;flex-wrap:wrap;margin:18px 0}
.archive :is(input,select,button) {padding:10px 14px;border-radius:var(--r);background:var(--panel);color:var(--ink);border:1px solid var(--line);font:inherit;font-size:16px;min-height:44px;max-width:100%}
.archive input {flex:1 1 260px;min-width:0}
.archive button {color:var(--cyan);cursor:pointer}
.archive .ledger {padding:0;margin:6px 0 40px;list-style:none}
.ledger li:not([hidden]) {display:grid;grid-template-columns:120px 1fr auto;gap:8px 22px;align-items:center;padding:19px 0;border-top:1px solid var(--line)}
.ledger time,.archive output {font:14px var(--mono);color:var(--muted)}
.ledger small {display:block;font-size:15px;color:var(--muted);line-height:1.55}
.ledger strong {font-size:21px;line-height:1.28;display:block;margin-bottom:4px}
.ledger a {font-size:15px;display:inline-block;padding:8px 0}
.ledger a + a {margin-left:12px}
.archive #history {scroll-margin-top:82px;border-top:1px solid var(--line);padding-top:18px}
.archive #history p {margin:12px 0}
@media(max-width:720px){
 .archive {margin:28px auto 56px}
 .ledger li:not([hidden]) {grid-template-columns:1fr;gap:6px}
 .archive select {flex:1 1 145px;min-width:0}
 .archive form input {flex-basis:100%}
}
"""

SCRIPT = r"""
(function () {
  const form = document.getElementById('filters');
  const rows = Array.from(document.querySelectorAll('.ledger li'));
  const count = document.getElementById('matches');
  const fold = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/ı/g, 'i');
  const index = rows.map(row => fold(row.textContent + ' ' + row.dataset.date));
  function update() {
    const terms = fold(form.elements.query.value.trim()).split(/\s+/);
    const org = form.elements.org.value, role = form.elements.role.value;
    let visible = 0;
    rows.forEach((row, i) => {
      row.hidden = (org && row.dataset.org !== org) || (role && row.dataset.role !== role)
        || !terms.every(term => index[i].includes(term));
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


def render(lang, months, date_label, story, sources):
    t = {key: labels[("en", "tr", "es", "pt").index(lang)] for key, labels in LABELS.items()}
    events = json.loads(Path(__file__).with_suffix(".json").read_text(encoding="utf-8"))

    def link(href, label):
        if not href.startswith(("https://", "/")):
            raise ValueError(href)
        return f'<a href="{esc(href)}">{esc(label)} ↗</a>'

    def select(key):
        choices = sorted({e[key] for e in events})
        options = "".join(f'<option value="{esc(v)}">{esc(t[v] if key == "role" else v)}</option>'
                          for v in choices)
        return f'<select name="{key}" aria-label="{t[key]}"><option value="">{t[key]}</option>{options}</select>'

    rows = []
    for event in events:
        date = event["date"]
        label = date
        if len(date) == 10:
            label = date_label(date)
        elif len(date) == 7:
            label = months[int(date[5:]) - 1] + " " + date[:4]
        org, role = esc(event["org"]), event["role"]
        details = " · ".join(esc(x) for x in (event["event"], event["place"], org, t[role]) if x)
        links = link(event["url"], t[event["label"]])
        if event.get("slides"):
            links += link(event["slides"], t["slides"])
        rows.append(f"""<li data-org="{org}" data-role="{role}" data-date="{date}">
  <time datetime="{date}">{esc(label)}</time>
  <div><strong>{esc(event.get("title") or event.get("topic") or t["listed"])}</strong><small>{details}</small></div>
  <div>{links}</div>
</li>""")

    rfcs = " · ".join(link(f"https://datatracker.ietf.org/doc/html/rfc{n}", f"RFC {n}")
                      for n in (6304, 7534, 8509))
    body = f"""<div class="archive">
<header class="post-head">
  <div class="eyebrow">Mehmet Akcin · 2006–{events[0]['date'][:4]}</div>
  <h1>{esc(t['title'])}</h1>
  <p class="dek">{esc(t['intro'])}</p>
  <a href="#history">{esc(t['history'])} ↓</a>
</header>
<form id="filters" hidden>
  <input type="search" name="query" aria-label="{t['search']}" placeholder="{t['search']}">
  {select("org")}{select("role")}
  <button type="reset">{t['reset']}</button>
</form>
<output id="matches" aria-live="polite">{len(rows)}</output>
<ol class="ledger">
{chr(10).join(rows)}
</ol>
<section id="history">
  <h2>{esc(t["history"])}</h2>
  <p>{link(story['path'], story['title'])}</p>
  <p>ICANN · {link(sources[10][1], t['design'])} · {link(sources[0][1], t['videos'])}</p>
  <p>IETF · {esc(t['thanks'])} · {link('https://www.ietf.org/proceedings/78/slides/plenaryw-11.pdf', 'IETF 78')} · {rfcs}</p>
</section>
</div>
<script>{SCRIPT}</script>"""
    return t["title"], t["intro"], body
