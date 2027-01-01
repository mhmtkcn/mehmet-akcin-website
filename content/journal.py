"""Article index, with a permanent feature and an archive of other posts."""
from html import escape as esc

FEATURE = "2026-12-12-ceremony"
LABELS = {
    "en": ("Writing", "How packets travel, where data centers belong and what I learn building tools for both.", "Featured", "More writing", "Talks"),
    "tr": ("Yazılar", "Paketlerin yolculuğu, veri merkezlerinin yer seçimi ve bu konularda araç geliştirirken öğrendiklerim.", "Öne çıkan", "Diğer yazılar", "Konuşmalar"),
    "es": ("Artículos", "Cómo viajan los paquetes, dónde ubicar centros de datos y qué aprendo al crear herramientas para entenderlos.", "Destacado", "Más artículos", "Charlas"),
    "pt": ("Artigos", "Como os pacotes viajam, onde instalar data centers e o que aprendo criando ferramentas para entender os dois.", "Em destaque", "Mais artigos", "Palestras"),
}

CSS = """
.journal {padding:46px 0 70px}
.journal h1,.journal h2,.journal h3 {text-wrap:balance;margin:0;font-family:var(--body);line-height:1.1}
.journal h1 {font-size:clamp(40px,5vw,60px);letter-spacing:-.045em}
.journal .mast {display:flex;align-items:center;gap:14px;flex-wrap:wrap}
.mast h1 {margin-right:auto}
.journal .intro {color:var(--muted);font-size:17px;margin:10px 0 28px}
.mast a {font-size:15px;font-weight:550;padding:8px 0}
.journal a:hover {text-decoration:none}
.journal a:hover :is(h2,h3),.mast a:hover {text-decoration:underline;text-underline-offset:5px;text-decoration-thickness:1px}
.feature {background:radial-gradient(ellipse at 84% 40%,#143969,transparent 48%),#0a1836;
  color:white;border-radius:20px;display:grid;grid-template-columns:56% 44%;align-items:center;overflow:hidden}
.feature .copytext {padding:clamp(24px,3.4vw,46px) 0 clamp(24px,3.4vw,46px) clamp(24px,3.6vw,50px)}
.feature h2 {font-size:clamp(32px,3.5vw,48px);letter-spacing:-.038em;max-width:21ch;color:white}
.feature p {font-size:17px;color:#d1ddf5;margin:17px 0 25px;max-width:53ch}
.feature .stamp,.journal time,.journal .duration {font:13px/1.5 var(--mono)}
.feature .stamp {display:inline-flex;gap:10px;align-items:center;text-transform:uppercase;letter-spacing:.11em;color:#85e7d9;margin-bottom:18px}
.feature .stamp:before {content:'';height:2px;width:26px;background:currentColor}
.feature .reading {display:flex;align-items:center;gap:12px 20px;flex-wrap:wrap;color:#bbc9e7}
.feature .read {display:inline-block;background:#fff;color:#0B2C4F;border-radius:var(--r);font-weight:600;padding:9px 18px;font-size:17px}
.feature svg {display:block;width:100%;height:auto}
.journal .more-head {font-size:28px;letter-spacing:-.03em;margin:44px 0 18px}
.journal .shelf {display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
.entry {background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:24px;display:flex;flex-direction:column;color:var(--ink)}
.entry:hover {border-color:var(--signal)}
.entry h3 {font-size:clamp(22px,2.1vw,27px);letter-spacing:-.027em;line-height:1.19}
.entry p {font-size:17px;margin:12px 0 22px;color:var(--muted)}
.entry .entry-top {display:flex;align-items:center;gap:14px;margin-bottom:18px;color:var(--muted)}
.entry svg {width:46px;height:46px;flex:none;background:var(--signal-soft);border-radius:12px;color:var(--cyan);padding:10px}
.entry .more {font-size:15px;font-weight:600;color:var(--cyan);margin-top:auto}
@media(max-width:750px){
 .journal {padding:28px 0 40px}
 .journal .shelf,.feature {grid-template-columns:1fr}
 .journal .intro {margin:12px 0 20px;font-size:17px}
 .feature svg {grid-row:1;margin:0 auto -10px;max-height:185px}
 .feature .copytext {padding:12px 22px 26px}
 .feature p {font-size:17px;margin:12px 0 20px}
 .feature .stamp {margin-bottom:10px;font-size:11px}
 .feature .reading {gap:12px}
 .journal time,.journal .duration {font-size:12px}
 .entry {padding:20px}
 .journal .more-head {margin-top:30px}
}
"""

# Dial markings use the UTC timestamps and key tag from the ceremony log.
def key_art():
    ticks = "".join(f'<path transform="rotate({i * 6})" d="M0 -151v{10 if i % 5 == 0 else 4}"/>'
                    for i in range(60))
    return f"""<svg viewBox="0 0 440 370" aria-hidden="true" fill="none">
<defs>
  <linearGradient id="metal" x2=".85" y2=".9"><stop stop-color="#fff8d1"/><stop offset=".5" stop-color="#ffcd78"/><stop offset="1" stop-color="#ef9142"/></linearGradient>
  <pattern id="points" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#84a9ef" opacity=".24"/></pattern>
</defs>
<rect x="18" y="16" width="408" height="338" fill="url(#points)"/>
<g transform="translate(220 180)" stroke="#6b9ae8">
<circle r="135" opacity=".45"/><circle r="98" stroke-dasharray="2 7"/><circle r="156" opacity=".3"/>
<g opacity=".9">{ticks}</g>
<path d="M-196 0h392M0-164v328" opacity=".28"/>
<g stroke="#86e9df" stroke-width="2"><path d="M-133-72A151 151 0 0 1-72-133"/><circle cx="-133" cy="-72" r="3" fill="#86e9df"/><circle cx="135" r="3" fill="#86e9df"/></g>
<g transform="rotate(-42)">
<path d="M-32-12a52 52 0 1 0 0 24H42V34H61V12H78V42H100V12H116V-12Z M-60 0a23 23 0 1 1-46 0a23 23 0 1 1 46 0" fill-rule="evenodd" fill="url(#metal)" stroke="#ffe0a1" stroke-width="2"/>
<path d="M-25-4H107" stroke="#fff6c9" stroke-width="3"/>
</g>
<path d="M-63-26l-12-58h-97" stroke="#8ad9f8"/><circle cx="-63" cy="-26" r="3" fill="#8ad9f8"/>
<path d="M66 51l26 34h94" stroke="#8ad9f8"/>
</g>
<g font-family="monospace" font-size="13" letter-spacing="1" fill="#bdefff">
<text x="22" y="86">KSK-2010</text><text x="315" y="255">19036</text>
<text x="220" y="359" text-anchor="middle">21:19:16 — 21:19:24 UTC</text></g></svg>"""


ICONS = {
    "ai-internet": "M2 18h20M4 18V6m16 12V6M2 7q10 12 20 0M8 12v6m8-6v6",
    "deha": "M2 3h20v18H2z M6 8l4 4-4 4 M13 16h5",
    "kalkan": "M12 2l9 4v5q0 7-9 11Q3 18 3 11V6z M8 12l3 3 5-6",
    "bekchi": "M2 11L12 3l10 8 M5 10v11h14V10 M8 13q4-4 8 0 M10 16q2-2 4 0 M12 19h.01",
    "latam-data-centers": "M2 7q5-4 10 0t10 0 M2 12q5-4 10 0t10 0 M2 17q5-4 10 0t10 0",
    "hekim": "M2 12h5l3-8 4 16 3-8h5",
    "nsa-post-quantum": "M5 10h14v11H5z M8 10V7a4 4 0 1 1 8 0v3 M12 14v3",
}


def render(posts, lang, ui, prefix, date_label):
    title, intro, featured, more, talks = LABELS[lang]
    cards = []
    lead = ""
    for post in posts:
        p = post["langs"][lang]
        heading = esc(p["title"])
        date = post["date"]
        meta = (f'<time datetime="{date}">{date_label(date)}</time> · '
                f'<span class="duration">{ui["minread"].format(n=p["minutes"])}</span>')
        if post["id"] == FEATURE:
            lead = f"""<a class="feature" href="{p['path']}">
  <div class="copytext"><span class="stamp">{featured} · DNSSEC</span>
    <h2>{heading}</h2><p>{esc(p['subtitle'])}</p>
    <div class="reading"><span class="read">{ui['read']}</span><span>{meta}</span></div>
  </div>{key_art()}</a>"""
            continue
        icon = ICONS.get(post["id"][11:], "M5 3h14v18H5z M9 8h6M9 12h6M9 16h4")
        cards.append(f"""<a class="entry" href="{p['path']}">
  <div class="entry-top"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor"
  stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="{icon}"/></svg><span>{meta}</span></div>
  <h3>{heading}</h3><p>{esc(p['description'])}</p><span class="more">{ui["read"]}</span>
</a>""")
    return f"""<div class="journal">
  <header><div class="mast"><h1>{title}</h1><a href="{prefix}talks/">{talks}</a>
    <a href="{prefix}feed.xml">{ui['rss']} ↗</a></div><p class="intro">{intro}</p></header>
  {lead}
  <h2 class="more-head">{more}</h2>
  <div class="shelf">{chr(10).join(cards)}</div>
</div>"""
