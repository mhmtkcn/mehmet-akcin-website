"""Curated knowledge hubs. Link to existing, substantive writing and tools."""
from html import escape
from .profile import local

REVISED = "2026-12-29"
TITLE = ("Technical topics", "Teknik konular", "Temas técnicos", "Tópicos técnicos")
INTRO = (
    "Explore my technical writing and practical tools by subject, from routing and DNS to data centers and AI infrastructure.",
    "Yönlendirme ve DNS’ten veri merkezleri ve yapay zekâ altyapısına, teknik yazılarımı ve araçlarımı konuya göre keşfedin.",
    "Explora mis artículos técnicos y herramientas por tema: desde enrutamiento y DNS hasta centros de datos e infraestructura de IA.",
    "Explore meus artigos técnicos e ferramentas por tema: do roteamento e DNS aos data centers e à infraestrutura de IA.",
)
ARTICLES = ("Articles", "Yazılar", "Artículos", "Artigos")
TOOLS = ("Tools", "Araçlar", "Herramientas", "Ferramentas")
BROWSE = ("Browse topics", "Konuları keşfedin", "Explora los temas", "Explore os temas")
MX480 = ("Interactive Juniper MX480 chassis (English)", "Etkileşimli Juniper MX480 kasası (İngilizce)",
         "Chasis interactivo del Juniper MX480 (en inglés)", "Chassi interativo do Juniper MX480 (em inglês)")
MX480_DESC = ("Inspect line cards, power supplies and routing engines in an interactive chassis visualization.",
              "Etkileşimli kasa görselleştirmesinde ağ kartlarını, güç kaynaklarını ve yönlendirme motorlarını inceleyin.",
              "Explora las tarjetas de línea, fuentes de alimentación y motores de enrutamiento en una visualización interactiva.",
              "Explore placas de linha, fontes de alimentação e motores de roteamento em uma visualização interativa.")
HUBS = {
    "dns": {
        "title": ("DNS and DNSSEC", "DNS ve DNSSEC", "DNS y DNSSEC", "DNS e DNSSEC"),
        "description": (
            "How DNS works, how its root key is managed, and how to run authoritative and recursive services with DNSSEC.",
            "DNS’in nasıl çalıştığı, kök anahtarının nasıl yönetildiği ve DNSSEC ile yetkili ve özyinelemeli servislerin nasıl çalıştırıldığı.",
            "Cómo funciona DNS, cómo se gestiona su clave raíz y cómo operar servicios autoritativos y recursivos con DNSSEC.",
            "Como o DNS funciona, como sua chave raiz é gerenciada e como operar serviços autoritativos e recursivos com DNSSEC."),
        "articles": ("ceremony", "port-numbers", "nsa-post-quantum"),
        "tools": ("ferman", "peyk", "pq"),
    },
    "bgp": {
        "title": ("BGP, routing and interconnection", "BGP, yönlendirme ve bağlantı",
                  "BGP, enrutamiento e interconexión", "BGP, roteamento e interconexão"),
        "description": (
            "Investigate BGP routes, RPKI validation, traceroute evidence and anycast. Read engineering notes and try the diagnostic tools.",
            "BGP yollarını, RPKI doğrulamasını, traceroute kanıtlarını ve anycast’i inceleyin. Mühendislik notlarını okuyun, araçları deneyin.",
            "Investiga rutas BGP, validación RPKI, evidencia de traceroute y anycast. Lee notas de ingeniería y prueba las herramientas.",
            "Investigue rotas BGP, validação RPKI, evidências de traceroute e anycast. Leia notas de engenharia e teste as ferramentas."),
        "articles": ("derbent", "ai-engineering-accountability", "port-numbers", "piri"),
        "tools": ("derbent", "menzil", "sancak", "piri"),
        "mx480": True,
    },
    "post-quantum": {
        "title": ("Post-quantum cryptography and security", "Kuantum sonrası kriptografi ve güvenlik",
                  "Criptografía poscuántica y seguridad", "Criptografia pós-quântica e segurança"),
        "description": (
            "Understand post-quantum readiness, the limits of hybrid key exchange and practical steps for protecting internet infrastructure.",
            "Kuantum sonrası hazırlığı, hibrit anahtar değişiminin sınırlarını ve internet altyapısını korumaya yönelik pratik adımları öğrenin.",
            "Comprende la preparación poscuántica, los límites del intercambio híbrido de claves y los pasos para proteger la infraestructura de internet.",
            "Entenda a preparação pós-quântica, os limites da troca híbrida de chaves e as medidas para proteger a infraestrutura da internet."),
        "articles": ("nsa-post-quantum", "kalkan", "hekim", "nabiz"),
        "tools": ("pq", "kalkan", "hekim", "nabiz", "peyk", "zamantp"),
    },
    "latin-america": {
        "title": ("Latin American internet infrastructure", "Latin Amerika internet altyapısı",
                  "Infraestructura de internet en Latinoamérica", "Infraestrutura da internet na América Latina"),
        "description": (
            "Explore subsea cables, data centers, internet exchanges and the geography of demand across Latin America.",
            "Latin Amerika’daki denizaltı kablolarını, veri merkezlerini, internet değişim noktalarını ve talebin coğrafyasını keşfedin.",
            "Explora los cables submarinos, centros de datos, puntos de intercambio y la geografía de la demanda en Latinoamérica.",
            "Explore cabos submarinos, data centers, pontos de troca de tráfego e a geografia da demanda na América Latina."),
        "articles": ("latam-data-centers", "piri", "ai-internet"),
        "tools": ("piri", "menzil", "derbent"),
    },
    "ai-infrastructure": {
        "title": ("AI infrastructure and engineering", "Yapay zekâ altyapısı ve mühendislik",
                  "Infraestructura de IA e ingeniería", "Infraestrutura de IA e engenharia"),
        "description": (
            "Explore local AI hardware, how inference changes networks and data centers, and engineering accountability when using AI.",
            "Yerel yapay zekâ donanımını, çıkarımın ağları ve veri merkezlerini nasıl değiştirdiğini ve mühendislik sorumluluğunu inceleyin.",
            "Explora hardware de IA local, cómo la inferencia cambia redes y centros de datos y la responsabilidad de ingeniería al usar IA.",
            "Explore hardware de IA local, como a inferência muda redes e data centers e a responsabilidade de engenharia ao usar IA."),
        "articles": ("ai-desktop", "ai-internet", "latam-data-centers", "ai-engineering-accountability", "ai-skills", "claude-skills"),
        "tools": ("piri",),
    },
}


def path(prefix, key=None):
    return prefix + "topics/" + (key + "/" if key else "")


def intro(lang, key=None):
    return local(lang, HUBS[key]["description"] if key else INTRO)


def title(lang, key=None):
    return local(lang, HUBS[key]["title"] if key else TITLE)


def link_list(lang, prefix, keys=None):
    keys = list(HUBS) if keys is None else keys
    return "".join(f'<li><a href="{path(prefix, key)}">{escape(title(lang, key))}</a></li>' for key in keys)


def backlinks(lang, prefix, *, article=None, tool=None):
    keys = [key for key, data in HUBS.items()
            if (article is not None and article in data["articles"]) or (tool is not None and tool in data["tools"])]
    if not keys:
        return ""
    heading = local(lang, BROWSE)
    return f'<nav class="topic-links" aria-label="{escape(heading)}"><h2>{escape(heading)}</h2><ul>{link_list(lang, prefix, keys)}</ul></nav>'


def listings(lang, key, posts, projects, prefix):
    """Validate curated references instead of silently dropping missing articles or tools."""
    articles = {p["id"][11:]: p["langs"][lang] for p in posts}
    tools = {t["slug"]: t for t in projects["tools"]}
    hub = HUBS[key]
    return (
        [(articles[k]["path"], articles[k]["title"], articles[k]["description"]) for k in hub["articles"]],
        [(prefix + "tools/" + k + "/", tools[k]["name"], tools[k]["search_description"][lang]) for k in hub["tools"]]
    )
