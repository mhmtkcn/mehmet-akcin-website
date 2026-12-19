"""Offline, public upstream contribution snapshot and localized presentation."""
import html
import json
import re
from datetime import date
from pathlib import Path

SNAPSHOT = Path(__file__).with_name("upstream.json")
PR_URL = re.compile(r"https://github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)/pull/([1-9]\d*)\Z")
OWNER = "mhmtkcn"
LANGS = ("en", "tr", "es", "pt")

def repo(url):
    match = PR_URL.fullmatch(url)
    if not match or match[1].lower() == OWNER:
        raise ValueError("Expected a public, external GitHub pull request URL")
    return "/".join(match.groups()[:2])

def load(path=SNAPSHOT):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    date.fromisoformat(data["as_of"])
    seen = set()
    for state in ("merged", "open"):
        for record in data[state]:
            url = record["url"]
            repo(url)
            if url.lower() in seen:
                raise ValueError("Duplicate contribution URL")
            seen.add(url.lower())
            if state == "merged" and not record["title"].strip():
                raise ValueError("Missing merged PR title")
    return data

def counts(data, state):
    records = data[state]
    return len(records), len({repo(r["url"]).lower() for r in records})

def summaries(data, lang):
    m, mr = counts(data, "merged")
    o, ore = counts(data, "open")
    stamp = data["as_of"]
    idx = LANGS.index(lang)
    summary = (
        f"Public GitHub snapshot ({stamp}): {m} merged contributions across {mr} upstream projects. Each record links to the original pull request.",
        f"Açık GitHub kayıtları ({stamp}): {mr} bağımsız projeye kabul edilen {m} katkı. Her kayıt ilgili pull request’e bağlantı veriyor.",
        f"Registro público de GitHub ({stamp}): {m} aportes integrados en {mr} proyectos externos. Cada entrada enlaza al pull request original.",
        f"Registro público do GitHub ({stamp}): {m} contribuições incorporadas em {mr} projetos externos. Cada item leva ao pull request original.",
    )[idx]
    pending = (
        f"As of {stamp}: {o} open pull requests across {ore} upstream repositories, including drafts. These are proposals, not merged contributions.",
        f"{stamp} itibarıyla {ore} bağımsız depoda taslaklar dahil {o} açık pull request. Bunlar önerilen değişiklikler; henüz ana koda dahil edilmedi.",
        f"Al {stamp}: {o} pull requests abiertos en {ore} repositorios externos, incluidos borradores. Son propuestas, no aportes integrados.",
        f"Em {stamp}: {o} pull requests abertos em {ore} repositórios externos, incluindo rascunhos. São propostas, não contribuições incorporadas.",
    )[idx]
    return summary, pending

def extra_records(data, curated):
    """Keep reviewed, localized explanations; new merges use their public PR titles."""
    known = {u.lower() for u in re.findall(r'https://github\.com/[^"]+/pull/\d+', curated)}
    merged = {r["url"].lower() for r in data["merged"]}
    if known - merged:
        raise ValueError("Public merged snapshot omits reviewed contributions; refresh aborted")
    return [r for r in data["merged"] if r["url"].lower() not in known]

def extra_cards(data, curated, lang):
    grouped = {}
    for record in extra_records(data, curated):
        grouped.setdefault(repo(record["url"]), []).append(record)
    title_label = ("GitHub pull request title", "GitHub pull request başlığı", "Título del pull request en GitHub", "Título do pull request no GitHub")[LANGS.index(lang)]
    result = []
    for name, records in grouped.items():
        label = html.escape(name)
        rows = []
        for r in records:
            url = r["url"]
            number = url.rsplit("/", 1)[1]
            rows.append(f'<li><a href="{html.escape(url, quote=True)}" aria-label="{label} #{number}"><b>#{number}</b></a> <span lang="en">{html.escape(r["title"])}</span></li>')
        result.append(f'<article class="card"><div class="project-info"><h3>{label}</h3><p class="meta">{title_label}</p></div><ul class="lines">{"".join(rows)}</ul></article>')
    return "\n".join(result)

def apply(page, data, lang):
    summary, pending = summaries(data, lang)
    curated = page.split('<section id="contributions">', 1)[1].split("</section>", 1)[0]
    return (page.replace("%%UPSTREAM_SUMMARY%%", html.escape(summary))
                .replace("%%UPSTREAM_OPEN%%", html.escape(pending))
                .replace("%%UPSTREAM_EXTRA%%", extra_cards(data, curated, lang)))
