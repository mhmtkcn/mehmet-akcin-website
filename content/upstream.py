"""Offline, public upstream contribution snapshot and localized, GitHub-style presentation.

Everything here renders to static HTML at build time: no third-party requests, no client
scripts, and every pull request stays a plain link that search engines and AI crawlers read.
"""
import html
import json
import re
from datetime import date, timedelta
from pathlib import Path

SNAPSHOT = Path(__file__).with_name("upstream.json")
PR_URL = re.compile(r"https://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)/pull/([1-9]\d*)\Z")
OWNER = "mhmtkcn"
LANGS = ("en", "tr", "es", "pt")
STATES = ("merged", "open", "closed")
# Owners whose repositories are counted but not named in the "in review" list.
UNLISTED_OWNERS = {"cloudflare", "anthropics"}

# Friendly names and one-line descriptions for projects without a curated card.
REPO_INFO = {
    "frrouting/frr": ("FRRouting", ("Internet routing suite (BGP, OSPF, IS-IS)", "İnternet yönlendirme yazılımı (BGP, OSPF, IS-IS)",
                                     "Suite de enrutamiento de internet (BGP, OSPF, IS-IS)", "Suíte de roteamento da internet (BGP, OSPF, IS-IS)")),
    "atoonk/teraplane": ("Teraplane", ("Programmable data plane in Go", "Go ile yazılmış programlanabilir veri düzlemi",
                                        "Plano de datos programable escrito en Go", "Plano de dados programável escrito em Go")),
    "hyperglass-community/hyperglass": ("hyperglass", ("Network looking glass", "Ağ looking glass aracı",
                                                        "Looking glass para redes", "Looking glass para redes")),
    "m3047/shodohflo": ("ShoDoHFlo", ("Netflow and DNS correlation", "Netflow ve DNS eşleştirme",
                                       "Correlación de netflow y DNS", "Correlação de netflow e DNS")),
    "apache/trafficserver": ("Apache Traffic Server", None),
    "golang/go": ("Go", None),
    "osrg/gobgp": ("GoBGP", None),
    "prometheus/blackbox_exporter": ("Prometheus Blackbox Exporter", None),
    "ripe-ncc/ripe-atlas-tools": ("RIPE Atlas Tools", None),
    "hickory-dns/hickory-dns": ("Hickory DNS", None),
    "bgp/bgpq4": ("bgpq4", None),
    "h2o/quicly": ("quicly", None),
    "osquery/osquery": ("osquery", None),
    "rsyslog/rsyslog": ("rsyslog", None),
    "librenms/librenms": ("LibreNMS", None),
    "openprovider/openprovider-whmcs-domains": ("Openprovider for WHMCS", None),
    "paghiper/whmcs": ("PagHiper for WHMCS", None),
}
CONVENTIONAL = re.compile(r"^[a-z][\w./-]*(?:,\s*[a-z][\w./-]*)*(?:\([^)]*\))?!?:\s+")

def clean_title(title):
    """Drop commit-style prefixes such as "feat(api): " so the change reads as a sentence."""
    text = CONVENTIONAL.sub("", title.strip()) or title.strip()
    return text[:1].upper() + text[1:]

def repo(url):
    match = PR_URL.fullmatch(url)
    if not match or match[1].lower() == OWNER:
        raise ValueError("Expected a public, external GitHub pull request URL")
    return "/".join(match.groups()[:2])

def number(url):
    return int(url.rsplit("/", 1)[1])

def load(path=SNAPSHOT):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    date.fromisoformat(data["as_of"])
    data.setdefault("closed", [])
    seen = set()
    for state in STATES:
        for record in data[state]:
            url = record["url"]
            repo(url)
            if url.lower() in seen:
                raise ValueError("Duplicate contribution URL")
            seen.add(url.lower())
            for key in ("opened", "merged"):
                if key in record:
                    date.fromisoformat(record[key])
            if state == "merged" and not record["title"].strip():
                raise ValueError("Missing merged PR title")
    return data

def counts(data, state):
    records = data[state]
    return len(records), len({repo(r["url"]).lower() for r in records})

def acceptance(data):
    decided = len(data["merged"]) + len(data["closed"])
    return (round(100 * len(data["merged"]) / decided) if decided else None), decided

def t(lang, *variants):
    return variants[LANGS.index(lang)]

MONTHS = {
    "en": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(),
    "tr": "Oca Şub Mar Nis May Haz Tem Ağu Eyl Eki Kas Ara".split(),
    "es": "ene feb mar abr may jun jul ago sept oct nov dic".split(),
    "pt": "jan fev mar abr mai jun jul ago set out nov dez".split(),
}

def short_date(d, lang):
    m = MONTHS[lang][d.month - 1]
    return f"{m} {d.day}" if lang == "en" else f"{d.day} {m}"

def long_date(d, lang):
    return f"{short_date(d, lang)}, {d.year}" if lang == "en" else f"{short_date(d, lang)} {d.year}"

def summaries(data, lang):
    m, mr = counts(data, "merged")
    o, ore = counts(data, "open")
    stamp = long_date(date.fromisoformat(data["as_of"]), lang)
    summary = t(lang,
        f"Fixes I sent to other people’s projects, merged by their maintainers: {m} pull requests across {mr} projects. Updated daily from public GitHub records, last on {stamp}.",
        f"Başka ekiplerin projelerine gönderdiğim ve proje sorumlularının kabul ettiği düzeltmeler: {mr} projede {m} pull request. Açık GitHub kayıtlarından her gün güncelleniyor, son güncelleme {stamp}.",
        f"Arreglos que envié a proyectos de otros equipos y que sus mantenedores integraron: {m} pull requests en {mr} proyectos. Se actualiza a diario con datos públicos de GitHub, la última vez el {stamp}.",
        f"Correções que enviei para projetos de outras equipes e que os mantenedores incorporaram: {m} pull requests em {mr} projetos. Atualizado todos os dias com dados públicos do GitHub, a última vez em {stamp}.")
    pending = t(lang,
        f"{o} more pull requests are waiting for review in {ore} repositories, drafts included. They count only once a maintainer merges them.",
        f"{ore} depoda taslaklar dahil {o} pull request daha inceleme bekliyor. Bunlar ancak proje sorumlusu kabul ettiğinde sayılıyor.",
        f"Otros {o} pull requests, incluidos borradores, esperan revisión en {ore} repositorios. Solo cuentan cuando un mantenedor los integra.",
        f"Outros {o} pull requests, incluindo rascunhos, aguardam revisão em {ore} repositórios. Só contam quando um mantenedor os incorpora.")
    return summary, pending

def intro(data, lang):
    """Homepage lead-in. The totals sit right below it, so it doesn't repeat them."""
    stamp = long_date(date.fromisoformat(data["as_of"]), lang)
    return t(lang,
        f"Fixes I sent to other people’s projects, merged by their maintainers. Updated daily from public GitHub records, last on {stamp}.",
        f"Başka ekiplerin projelerine gönderdiğim ve proje sorumlularının kabul ettiği düzeltmeler. Açık GitHub kayıtlarından her gün güncelleniyor, son güncelleme {stamp}.",
        f"Arreglos que envié a proyectos de otros equipos y que sus mantenedores integraron. Se actualiza a diario con datos públicos de GitHub, la última vez el {stamp}.",
        f"Correções que enviei para projetos de outras equipes e que os mantenedores incorporaram. Atualizado todos os dias com dados públicos do GitHub, a última vez em {stamp}.")

# ---------------------------------------------------------------- curated records
def curated_cards(section):
    """Read the reviewed, translated cards (name, description, per-PR text) from the page."""
    cards = {}
    for body in re.findall(r'<article class="card">(.*?)</article>', section, re.S):
        name = re.search(r"<h3>(.*?)</h3>", body, re.S)
        meta = re.search(r'<p class="meta">(.*?)</p>', body, re.S)
        rows = dict(re.findall(r'<li><a href="(https://github\.com/[^"]+/pull/\d+)"[^>]*>.*?</a>\s*(.*?)</li>', body, re.S))
        if not rows:
            continue
        key = repo(next(iter(rows))).lower()
        cards[key] = {"name": name[1].strip() if name else key, "meta": meta[1].strip() if meta else "", "rows": rows}
    return cards

def extra_records(data, curated):
    """Keep reviewed, localized explanations; new merges use their public PR titles."""
    known = {u.lower() for u in re.findall(r'https://github\.com/[^"]+/pull/\d+', curated)}
    merged = {r["url"].lower() for r in data["merged"]}
    if known - merged:
        raise ValueError("Public merged snapshot omits reviewed contributions; refresh aborted")
    return [r for r in data["merged"] if r["url"].lower() not in known]

# ---------------------------------------------------------------- pieces
MERGE_ICON = ('<svg class="gh-ico" viewBox="0 0 16 16" width="16" height="16" aria-hidden="true" focusable="false">'
              '<circle cx="4" cy="3.5" r="1.9"/><circle cx="4" cy="12.5" r="1.9"/><circle cx="12" cy="8" r="1.9"/>'
              '<path d="M4 5.4v5.2M4 5.6c0 2.2 2.2 2.4 6.1 2.4" fill="none"/></svg>')

def level(n):
    return 0 if n == 0 else 1 if n <= 2 else 2 if n <= 5 else 3 if n <= 10 else 4

def activity(data):
    days = {}
    for state in STATES:
        for r in data[state]:
            if "opened" in r:
                days.setdefault(r["opened"], [0, 0])[0] += 1
            if state == "merged" and "merged" in r:
                days.setdefault(r["merged"], [0, 0])[1] += 1
    return days

def calendar(data, lang):
    days = activity(data)
    end = date.fromisoformat(data["as_of"])
    first = min((date.fromisoformat(d) for d in days), default=end)
    weeks = max(13, min(53, (end - first).days // 7 + 2))
    start = end - timedelta(days=(end.weekday() + 1) % 7) - timedelta(weeks=weeks - 1)  # a Sunday
    months, cells, d, col = [], [], start, 0
    last_month = None
    while d <= end:
        if d.weekday() == 6:
            col += 1
            if d.month != last_month and (end - d).days >= 14 or last_month is None:
                months.append(f'<span style="grid-column:{col}">{MONTHS[lang][d.month - 1]}</span>')
                last_month = d.month
        opened, merged = days.get(d.isoformat(), (0, 0))
        n = opened + merged
        if n:
            tip = t(lang, f"{long_date(d, lang)}: {opened} opened, {merged} merged",
                    f"{long_date(d, lang)}: {opened} açıldı, {merged} kabul edildi",
                    f"{long_date(d, lang)}: {opened} abiertos, {merged} integrados",
                    f"{long_date(d, lang)}: {opened} abertos, {merged} incorporados")
            cells.append(f'<i class="l{level(n)}" title="{html.escape(tip)}"></i>')
        else:
            cells.append("<i></i>")
        d += timedelta(days=1)
    opened = sum(v[0] for v in days.values())
    merged = sum(v[1] for v in days.values())
    busiest = max(days.items(), key=lambda kv: sum(kv[1]), default=None)
    span = f"{long_date(start, lang)} – {long_date(end, lang)}"
    caption = t(lang,
        f"Pull request activity, {span}: {opened} opened and {merged} merged.",
        f"Pull request hareketleri, {span}: {opened} açıldı, {merged} kabul edildi.",
        f"Actividad de pull requests, {span}: {opened} abiertos y {merged} integrados.",
        f"Atividade de pull requests, {span}: {opened} abertos e {merged} incorporados.")
    if busiest:
        bd = date.fromisoformat(busiest[0])
        caption += " " + t(lang, f"Busiest day: {long_date(bd, lang)}.", f"En yoğun gün: {long_date(bd, lang)}.",
                           f"Día con más actividad: {long_date(bd, lang)}.", f"Dia mais movimentado: {long_date(bd, lang)}.")
    wd = t(lang, ("Mon", "Wed", "Fri"), ("Pzt", "Çar", "Cum"), ("lun", "mié", "vie"), ("seg", "qua", "sex"))
    less, more = t(lang, ("Less", "More"), ("Az", "Çok"), ("Menos", "Más"), ("Menos", "Mais"))
    legend = "".join(f'<i class="l{k}"></i>' for k in range(5))
    facts = cal_facts(data, days, lang)
    return (f'<figure class="gh-cal" style="--weeks:{col}">'
            f'<div class="gh-cal-scroll" tabindex="0" role="group" aria-label="{html.escape(caption)}">'
            f'<div class="gh-months" aria-hidden="true">{"".join(months)}</div>'
            f'<div class="gh-cal-body"><div class="gh-days" aria-hidden="true"><span></span><span>{wd[0]}</span><span></span>'
            f'<span>{wd[1]}</span><span></span><span>{wd[2]}</span><span></span></div>'
            f'<div class="gh-grid" aria-hidden="true">{"".join(cells)}</div></div></div>{facts}'
            f'<figcaption><span>{html.escape(caption)}</span>'
            f'<span class="gh-legend" aria-hidden="true">{less} {legend} {more}</span></figcaption></figure>')

def cal_facts(data, days, lang):
    waits = sorted((date.fromisoformat(r["merged"]) - date.fromisoformat(r["opened"])).days
                   for r in data["merged"] if r.get("merged") and r.get("opened"))
    rows = []
    if waits:
        mid = len(waits) // 2
        median = waits[mid] if len(waits) % 2 else (waits[mid - 1] + waits[mid]) / 2
        median = f"{median:g}"
        rows.append((t(lang, "Median time to merge", "Kabul için ortanca süre", "Mediana hasta integrarse", "Mediana até a incorporação"),
                     t(lang, f"{median} days", f"{median} gün", f"{median} días", f"{median} dias")))
    merges = sorted(r["merged"] for r in data["merged"] if r.get("merged"))
    if merges:
        rows.append((t(lang, "Latest merge", "Son kabul", "Última integración", "Última incorporação"),
                     long_date(date.fromisoformat(merges[-1]), lang)))
    opened = sorted(r["opened"] for st in STATES for r in data[st] if r.get("opened"))
    if opened:
        rows.append((t(lang, "First pull request", "İlk pull request", "Primer pull request", "Primeiro pull request"),
                     long_date(date.fromisoformat(opened[0]), lang)))
    if days:
        top = max(days.values(), key=lambda v: v[1])[1]
        if top:
            rows.append((t(lang, "Most merges in a day", "Bir günde en çok kabul", "Más integraciones en un día", "Mais incorporações em um dia"), str(top)))
    if not rows:
        return ""
    return '<dl class="gh-facts">' + "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in rows) + "</dl>"

def stats(data, lang):
    m, mr = counts(data, "merged")
    o, _ = counts(data, "open")
    rate, decided = acceptance(data)
    items = [
        (str(m), t(lang, "merged pull requests", "kabul edilen pull request", "pull requests integrados", "pull requests incorporados"), ""),
        (str(mr), t(lang, "projects", "proje", "proyectos", "projetos"), ""),
    ]
    if rate is not None:
        items.append((f"{rate}%", t(lang, "accepted", "kabul oranı", "aceptados", "aceitos"),
                      t(lang, f"of {decided} decided by maintainers", f"karar verilen {decided} PR içinde",
                        f"de {decided} ya decididos", f"de {decided} já decididos")))
    items.append((str(o), t(lang, "in review now", "incelemede", "en revisión", "em revisão"), ""))
    return '<ul class="gh-stats">' + "".join(
        f'<li><b>{n}</b><span>{label}</span>' + (f'<small>{note}</small>' if note else "") + "</li>"
        for n, label, note in items) + "</ul>"

def repo_cards(data, curated, lang):
    groups = {}
    for r in data["merged"]:
        groups.setdefault(repo(r["url"]), []).append(r)
    order = list(curated)
    def rank(item):
        key, records = item[0].lower(), item[1]
        latest = max(r.get("merged", "") for r in records)
        return (order.index(key) if key in order else len(order), -len(records), "".join(chr(255 - ord(c)) for c in latest))
    merged_label = t(lang, "merged", "kabul edildi", "integrados", "incorporados")
    out = []
    for full, records in sorted(groups.items(), key=rank):
        key = full.lower()
        card = curated.get(key)
        info = REPO_INFO.get(key)
        name = card["name"] if card else html.escape(info[0] if info else full.split("/")[1])
        meta = card["meta"] if card else (html.escape(t(lang, *info[1])) if info and info[1] else "")
        records = sorted(records, key=lambda r: (r.get("merged", ""), number(r["url"])), reverse=True)
        rows = []
        for r in records:
            url = r["url"]
            n = number(url)
            text = card["rows"].get(url) if card else None
            if text is None:
                text = f'<span lang="en">{html.escape(clean_title(r["title"]))}</span>'
            when = ""
            if r.get("merged"):
                md = date.fromisoformat(r["merged"])
                when = f'<time datetime="{md.isoformat()}">{short_date(md, lang)}</time>'
            rows.append(f'<li>{MERGE_ICON}<a href="{html.escape(url, quote=True)}" aria-label="{html.escape(info[0] if info and not card else re.sub("<[^>]+>", "", name))} #{n}">#{n}</a>'
                        f'<span class="gh-t">{text}</span>{when}</li>')
        shown, rest = rows[:2], rows[2:]
        more = ""
        if rest:
            label = t(lang, f"{len(rest)} more", f"{len(rest)} tane daha", f"{len(rest)} más", f"Mais {len(rest)}")
            more = f'<details class="gh-more"><summary>{label}</summary><ul class="gh-prs">{"".join(rest)}</ul></details>'
        out.append(
            f'<article class="gh-repo"><header><h3>{name}</h3>'
            f'<a class="gh-slug" href="https://github.com/{html.escape(full, quote=True)}">{html.escape(full)}</a>'
            + (f'<p class="gh-meta">{meta}</p>' if meta else "")
            + f'<p class="gh-n">{MERGE_ICON}<b>{len(records)}</b> {merged_label}</p></header>'
            f'<ul class="gh-prs">{"".join(shown)}</ul>{more}</article>')
    return out

def review_list(data, lang, curated=None):
    names = []
    for r in data["open"]:
        full = repo(r["url"])
        if full.split("/")[0].lower() in UNLISTED_OWNERS:
            continue
        info = REPO_INFO.get(full.lower())
        card = (curated or {}).get(full.lower())
        name = html.unescape(card["name"]) if card else info[0] if info else full.split("/")[1]
        if name not in names:
            names.append(name)
    if not names:
        return ""
    o, ore = counts(data, "open")
    label = t(lang, "Waiting on review", "İnceleme bekleyenler", "Esperando revisión", "Aguardando revisão")
    note = t(lang, f"{o} open pull requests in {ore} repositories, including:", f"{ore} depoda {o} açık pull request, bunların arasında:",
             f"{o} pull requests abiertos en {ore} repositorios, entre ellos:", f"{o} pull requests abertos em {ore} repositórios, entre eles:")
    return (f'<aside class="gh-repo gh-review"><header><h3>{label}</h3><p class="gh-meta">{note}</p></header><ul>'
            + "".join(f"<li>{html.escape(n)}</li>" for n in names) + "</ul></aside>")

def apply(page, data, lang):
    _, pending = summaries(data, lang)
    start = page.index('<section id="contributions">')
    end = page.index("</section>", start)
    section = page[start:end]
    curated = curated_cards(section)
    extra_records(data, section)  # fail closed if a reviewed record vanished
    body_start = section.index('<div class="job">')
    links = section[section.index('<p class="inreview">'):]
    links = re.sub(r'<p class="inreview">%%UPSTREAM_OPEN%%\s*(<a [^>]+>[^<]+</a>)</p>',
                   lambda m: f'<p class="inreview">{html.escape(pending)} {m[1]}</p>', links)
    cards = repo_cards(data, curated, lang)
    review = review_list(data, lang, curated)
    if review and len(cards) % 2 == 0:
        review = review.replace('class="gh-repo gh-review"', 'class="gh-repo gh-review gh-wide"', 1)
    visual = ('<div class="gh">' + stats(data, lang) + calendar(data, lang)
              + '<div class="gh-repos">' + "".join(cards) + review + "</div></div>")
    section = section[:body_start].replace("%%UPSTREAM_SUMMARY%%", html.escape(intro(data, lang))) + visual + links
    return page[:start] + section + page[end:]
