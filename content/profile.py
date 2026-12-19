"""Public profile pages. Reuse the translated homepage records and reviewed article metadata."""
import html
import re
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

BOOK = "https://mehmet.edgeuno.com"
LABELS = {
    "teaching": ("Teaching", "Dersler", "Clases", "Aulas"),
    "speaker": ("Speaker kit", "Konuşmacı dosyası", "Kit para eventos", "Kit para eventos"),
    "impact": ("Open source impact", "Açık kaynak katkıları", "Impacto del código abierto", "Impacto do código aberto"),
    "patents": ("Patents", "Patentler", "Patentes", "Patentes"),
    "research": ("Research notes", "Araştırma notları", "Notas de investigación", "Notas de pesquisa"),
    "behind-the-internet": ("Behind the Internet",) * 4,
}
CSS = """
.profile{margin:auto;max-width:850px;padding-block:clamp(32px,6vw,78px);overflow-wrap:anywhere}
.profile h1{font-size:clamp(2rem,5vw,3.8rem);letter-spacing:-.04em;line-height:1.08;margin:.35em 0}
.profile h2{font-size:1.45rem;line-height:1.22;margin:.2em 0 .5em}
.profile .eyebrow{font:14px var(--mono);color:var(--cyan)}
.profile .deck{font-size:1.2rem;max-width:64ch;margin:0 0 2rem;color:var(--muted)}
.profile .entry{border-top:1px solid var(--line);padding:1.4rem 0}
.profile .entry p{max-width:68ch;margin:.6em 0}
.profile .entry a,.profile nav a{text-decoration:underline;text-underline-offset:4px}
.profile .cta,.profile nav{margin-top:1.8rem;display:flex;flex-wrap:wrap;gap:16px}
.profile nav{border-top:1px solid var(--line);padding-top:1.5rem;font-size:.94rem}
.profile img{border-radius:50%;width:104px;height:104px;float:right;margin:0 0 16px 16px}
.profile .btn{white-space:normal;text-align:center}
.profile .job{grid-template-columns:1fr}
.profile .pat-group{font-size:1.3rem;font-weight:600;margin-top:2rem}
.profile .pat{padding:0;list-style:none}
.profile .pat li{display:flex;flex-wrap:wrap;gap:6px 16px;padding:12px 0;border-top:1px solid var(--line)}
.profile .pat .yr{margin-left:auto}
.profile details{padding:1em 0;border-top:1px solid var(--line)}
.profile summary{cursor:pointer;font-weight:700}
@media(max-width:540px){.profile img{float:none;margin:0 0 16px}}
"""


def local(l, values):
    return values[("en", "tr", "es", "pt").index(l)]


def link(prefix, l, slug):
    return f'<a href="{prefix}{slug}/">{local(l, LABELS[slug])}</a>'


def render(l, prefix, home, posts, root):
    def t(*values):
        return local(l, values)

    def take(pattern):
        return re.search(pattern, home, re.S)[1].strip()

    def row(title, text):
        return f'<div class="entry"><h2>{title}</h2><p>{text}</p></div>'

    def button(label, target=BOOK):
        return f'<a class="btn primary" href="{target}">{label} →</a>'

    def article(key):
        item = next(p for p in posts if p["id"].endswith("-" + key))["langs"][l]
        return row(f'<a href="{item["path"]}">{html.escape(item["title"])}</a>', html.escape(item["subtitle"]))

    pages = {}
    invite = t("Invite me to speak", "Konuşmaya davet et", "Invítame a hablar", "Convide-me para falar")
    topics = [
        (t("Where did that packet go?", "Paket nereye gitti?", "¿Adónde fue ese paquete?", "Para onde foi o pacote?"),
         t("Trace a route from Miami. Compare the map with the raw hops and decide which locations you can defend.",
           "Miami’den bir rotayı izleyelim. Haritayı ham verilerle karşılaştırıp hangi konumları doğrulayabildiğimizi tartışalım.",
           "Rastreamos una ruta desde Miami y comparamos el mapa con los saltos para decidir qué ubicaciones podemos confirmar.",
           "Traçamos uma rota a partir de Miami e comparamos o mapa com os saltos para decidir quais locais podemos confirmar.")),
        (t("Who holds the keys to DNS?", "DNS anahtarları kimde?", "¿Quién guarda las claves del DNS?", "Quem guarda as chaves do DNS?"),
         t("Walk through the first DNS root key ceremony with me. Use the public record to see how responsibility was divided.",
           "İlk DNS kök anahtarı törenini birlikte inceleyelim. Açık kayıtlardan sorumluluğun nasıl paylaşıldığını görelim.",
           "Revisemos la primera ceremonia de la clave raíz del DNS para entender cómo se repartieron las responsabilidades.",
           "Vamos rever a primeira cerimônia da chave raiz do DNS para entender como as responsabilidades foram divididas.")),
        (t("Where would you build next?", "Sıradaki yatırım nerede olmalı?", "¿Dónde invertirías ahora?", "Onde você investiria agora?"),
         t("Choose a site for a Latin American network. Make the case for it using latency, power and the needs of a first customer.",
           "Latin Amerika’da bir ağ için yer seçelim. Gecikme, enerji ve ilk müşterinin ihtiyaçlarına göre seçimi savunalım.",
           "Elige dónde instalar una red en América Latina. Justifica la decisión con la latencia, la energía y las necesidades del primer cliente.",
           "Escolha onde instalar uma rede na América Latina. Defenda a decisão com base na latência, na energia e nas necessidades do primeiro cliente.")),
        (t("From engineer to founder", "Mühendislikten girişimciliğe", "De ingeniero a fundador", "De engenheiro a fundador"),
         t("What did a trip to Colombia teach me about starting EdgeUno? Bring a problem you think is worth building a company around.",
           "Kolombiya yolculuğum EdgeUno’yu kurmamı nasıl etkiledi? Siz de şirket kurmaya değer bir sorunla gelin.",
           "¿Cómo influyó un viaje a Colombia en la creación de EdgeUno? Trae un problema que justifique fundar una empresa.",
           "Como uma viagem à Colômbia influenciou a criação da EdgeUno? Traga um problema que justifique abrir uma empresa.")),
        (t("Reading a BGP path", "BGP yolunu okumak", "Cómo leer una ruta BGP", "Como ler um caminho BGP"),
         t("Compare two views of the same prefix. Decide what each observer can tell you and what evidence is missing.",
           "Aynı ağ önekini iki noktadan inceleyip hangi kanıtların eksik olduğunu bulalım.",
           "Compara dos vistas del mismo prefijo e identifica qué pruebas faltan.",
           "Compare duas visões do mesmo prefixo e identifique quais evidências faltam.")),
    ]
    instructions = t("Include the audience, date, language and one question you want us to tackle.",
                     "Dinleyici grubunu, tarihi, dili ve ele almamı istediğiniz bir soruyu belirtin.",
                     "Indica el público, la fecha, el idioma y una pregunta para discutir.",
                     "Indique o público, a data, o idioma e uma pergunta para discutirmos.")
    pages["teaching"] = (
        t("I offer guest lectures for universities without a speaking fee. Pick a question and we’ll work through it together.",
          "Üniversitelerde konuk eğitmen olarak ücret almadan ders veriyorum. Bir soru seçin, birlikte yanıtlayalım.",
          "Ofrezco clases invitadas en universidades sin cobrar honorarios. Elijan una pregunta y la resolvemos juntos.",
          "Dou aulas como convidado em universidades sem cobrar cachê. Escolham uma pergunta e vamos resolvê-la juntos."),
        "".join(row(*x) for x in topics) + f"<p>{instructions}</p>",
        button(t("Invite me to teach", "Derse davet et", "Invítame a clase", "Convide-me para uma aula")))
    bio = take(r'<div id="biotext">(.*?)</div>')
    short = t("Mehmet Akcin is the founder and CEO of EdgeUno. He helped deploy anycast for L-root at ICANN, worked on DNS at Microsoft and still builds open-source tools to help people understand the internet.",
              "EdgeUno’nun kurucusu ve CEO’su Mehmet Akcin, ICANN’de L-root için anycast kurulumunda görev aldı ve Microsoft’ta DNS üzerine çalıştı. Bugün internetin nasıl işlediğini anlatan açık kaynak araçlar geliştiriyor.",
              "Mehmet Akcin es fundador y CEO de EdgeUno. Ayudó a implementar anycast para L-root en ICANN, trabajó en DNS en Microsoft y desarrolla herramientas de código abierto para entender internet.",
              "Mehmet Akcin é fundador e CEO da EdgeUno. Ajudou a implantar anycast para L-root na ICANN, trabalhou com DNS na Microsoft e cria ferramentas de código aberto para entender a internet.")
    kit = prefix + "speaker/mehmet-akcin.zip"
    folder = Path(root, kit.lstrip("/"))
    folder.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(folder, "w") as z:
        files = {"portrait.jpg": Path(root, "mehmet-akcin.jpg").read_bytes(),
                 "bio.txt": html.unescape(short + "\n\n" + re.sub("<[^>]+>", "", bio)),
                 "topics.txt": "\n\n".join(a + "\n" + b for a, b in topics) + "\n\n" + BOOK}
        for name, data in files.items():
            z.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED)
    pages["speaker"] = (
        t("For conference organizers, podcast hosts and university faculty.", "Etkinlik düzenleyenler, podcast sunucuları ve öğretim üyeleri için.",
          "Para organizadores de eventos, presentadores de podcasts y docentes.", "Para organizadores de eventos, apresentadores de podcasts e professores."),
        '<img src="/mehmet-akcin.jpg" alt="Mehmet Akcin">' + row("Mehmet Akcin", short) +
        f'<details><summary>{t("Full bio","Biyografi","Biografía","Biografia")}</summary>{bio}</details>' +
        ''.join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a,b in topics) +
        f'<p><a href="{prefix}talks/">{t("Past talks","Geçmiş konuşmalar","Charlas anteriores","Palestras anteriores")} →</a></p><p>{instructions}</p>',
        button(t("Bio, photo and topics","Biyografi, fotoğraf ve konular","Biografía, foto y temas","Biografia, foto e temas") + " (.zip)", kit) + button(invite))
    patents = take(r'id="patents">.*?<details>.*?</summary>(.*?)</details>')
    pages["patents"] = (take(r'id="patents">.*?<p class="meta">(.*?)</p>'), patents, "")
    upstream = take(r'<section id="contributions">(.*?)</section>')
    pulls = re.findall(r'https://github.com/[^"]+/pull/\d+', upstream)
    stats = [
        (len(set(pulls)), "contributions", t("Merged contributions","Kabul edilen katkılar","Aportes integrados","Contribuições incorporadas")),
        (len({p.split("/pull/")[0] for p in pulls}), "contributions", t("Upstream projects","Katkı verdiğim projeler","Proyectos externos","Projetos externos")),
        (len(posts), "blog/", t("Published articles","Yazılar","Artículos publicados","Artigos publicados")),
        (len(re.findall("patents.google.com/", patents)), "patents/", t("Granted US patents","ABD patentleri","Patentes de EE. UU.","Patentes dos EUA"))]
    pages["impact"] = (
        t("These counts come from the public records linked below. Each contribution links to a maintainer’s decision.",
          "Sayılar aşağıdaki açık kayıtlardan geliyor. Her katkı için proje sorumlusunun kararını görebilirsiniz.",
          "Las cifras provienen de los registros públicos enlazados. Cada aporte muestra la decisión del proyecto.",
          "Os números vêm dos registros públicos abaixo. Cada contribuição mostra a decisão do projeto."),
        ''.join(row(f'<a href="{prefix}{path if path.endswith("/") else "#" + path}">{n} · {label} ↗</a>', '') for n,path,label in stats)
        + take(r'<section id="contributions">.*?(<div class="job">.*?)</section>'), "")
    pages["research"] = (
        t("Notes from experiments with routing, infrastructure and hardware. Each starts with something you can check for yourself.",
          "Yönlendirme, altyapı ve donanım üzerine deneyler. Her yazı kendi başınıza doğrulayabileceğiniz bir soruyla başlıyor.",
          "Experimentos sobre rutas, infraestructura y equipos que puedes comprobar por tu cuenta.",
          "Experimentos com rotas, infraestrutura e equipamentos que você pode verificar por conta própria."),
        ''.join(article(k) for k in ("derbent","ai-desktop","latam-data-centers","piri")), button("RSS",prefix+"feed.xml"))
    pages["behind-the-internet"] = (
        t("A reading letter about the people behind internet infrastructure. Follow the full blog via RSS.",
          "İnternet altyapısını kuran insanlara dair bir okuma bülteni. Tüm blogu RSS ile takip edebilirsiniz.",
          "Una carta sobre las personas detrás de internet. Sigue el blog completo por RSS.",
          "Uma carta sobre as pessoas por trás da internet. Acompanhe o blog completo por RSS."),
        row(t("01 / Who gets to turn the key?", "01 / Anahtarı kim çevirir?", "01 / ¿Quién gira la llave?", "01 / Quem gira a chave?"),
            t("In June 2010 I ran the first production DNS root key ceremony. When you watch the recording, pay attention to the pauses. Who checks the next step? Who can stop the room? Those are useful questions for anyone leading a team. Before your next production change, ask the newest person in the room how they would call a halt.",
              "Haziran 2010’da ilk DNS kök anahtarı törenini yönettim. Kaydı izlerken duraklamalara dikkat edin. Sonraki adımı kim kontrol ediyor? Süreci kim durdurabilir? Bir sonraki canlı sistem değişikliğinde ekibin en yeni üyesine işlemi nasıl durduracağını sorun.",
              "En junio de 2010 dirigí la primera ceremonia de la clave raíz del DNS en producción. Al ver la grabación, fíjate en las pausas. ¿Quién verifica el paso siguiente? ¿Quién puede detener el proceso? Antes del próximo cambio en producción, pregúntale a la persona más nueva del equipo cómo lo detendría.",
              "Em junho de 2010 conduzi a primeira cerimônia da chave raiz do DNS em produção. Ao ver a gravação, repare nas pausas. Quem confere o próximo passo? Quem pode interromper o processo? Antes da próxima mudança em produção, pergunte à pessoa mais nova da equipe como ela faria para interrompê-la.")) + article("ceremony") + take(r'(<details class="card lead">.*?</details>)'),
        button("RSS",prefix+"feed.xml") + button("Blog",prefix+"blog/"))
    return pages

SEARCH_TITLES = {
    'teaching': ('Guest Lectures on DNS, BGP and Internet Infrastructure', 'DNS, BGP ve internet altyapısı dersleri', 'Clases sobre DNS, BGP e infraestructura de internet', 'Aulas sobre DNS, BGP e infraestrutura da internet'),
    'speaker': ('Internet Infrastructure Speaker Kit', 'Konuşmacı dosyası, biyografi ve sunum konuları', 'Kit de conferencista y temas de charlas', 'Kit do palestrante e temas de palestras'),
    'impact': ('Open Source Contributions and Impact', 'Açık kaynak projelerine katkılar', 'Contribuciones a proyectos de código abierto', 'Contribuições para projetos de código aberto'),
    'patents': ('10 US Patents in DNS, Security and Content Delivery', 'DNS ve ağ güvenliği alanında 10 ABD patenti', '10 patentes de EE. UU. sobre DNS y redes', '10 patentes dos EUA sobre DNS e redes'),
    'research': ('Research Notes on BGP, Data Centers and AI', 'BGP, veri merkezleri ve yapay zekâ araştırmaları', 'Investigación sobre BGP, centros de datos e IA', 'Pesquisa sobre BGP, data centers e IA'),
    'behind-the-internet': ('Behind the Internet | Engineering and Leadership', 'Behind the Internet | Mühendislik ve liderlik', 'Behind the Internet | Ingeniería y liderazgo', 'Behind the Internet | Engenharia e liderança'),
}

SEARCH_DESCRIPTIONS = {
    'teaching': ('Invite Mehmet Akcin to teach a university class on DNS, BGP, network design or founding EdgeUno. Explore five sessions built around real decisions.',
                 'Mehmet Akcin’i DNS, BGP, ağ tasarımı veya EdgeUno’nun kuruluşu üzerine konuk ders vermeye davet edin. Beş ders konusunu inceleyin.',
                 'Invita a Mehmet Akcin a tu universidad. Elige entre cinco clases sobre DNS, BGP, diseño de redes y la creación de EdgeUno.',
                 'Convide Mehmet Akcin para uma aula na sua universidade. Escolha entre cinco temas sobre DNS, BGP, redes e a criação da EdgeUno.'),
    'speaker': ('Download Mehmet Akcin’s biography, headshot and five talk topics for conferences, university events and podcasts. Browse past talks and request a date.',
                'Mehmet Akcin’in biyografisini, fotoğrafını ve beş konuşma konusunu indirin. Geçmiş konuşmaları inceleyin ve etkinliğiniz için tarih önerin.',
                'Descarga la biografía, la foto y cinco temas de Mehmet Akcin para conferencias y podcasts. Consulta sus charlas anteriores y propón una fecha.',
                'Baixe a biografia, a foto e cinco temas de Mehmet Akcin para eventos e podcasts. Veja palestras anteriores e proponha uma data.'),
    'impact': ('Explore Mehmet Akcin’s merged contributions to Smokestack, BGPKIT Parser and LibreNMS, with original pull requests, articles and patents.',
               'Mehmet Akcin’in Smokestack, BGPKIT Parser ve LibreNMS projelerine kabul edilen katkılarını, yazılarını ve patentlerini inceleyin.',
               'Consulta los aportes de Mehmet Akcin a Smokestack, BGPKIT Parser y LibreNMS con enlaces a los cambios aceptados, artículos y patentes.',
               'Confira as contribuições de Mehmet Akcin para Smokestack, BGPKIT Parser e LibreNMS, com links para alterações aceitas, artigos e patentes.'),
    'patents': ('Browse ten US patents naming Mehmet Akcin as an inventor, covering DNS security, cache management, network attack mitigation and content delivery.',
                'Mehmet Akcin’in buluş sahibi olduğu DNS güvenliği, önbellek yönetimi, ağ saldırılarını önleme ve içerik dağıtımı konulu on ABD patentini inceleyin.',
                'Explora diez patentes estadounidenses de Mehmet Akcin sobre seguridad DNS, gestión de caché, mitigación de ataques y distribución de contenido.',
                'Conheça dez patentes dos EUA de Mehmet Akcin sobre segurança do DNS, cache, mitigação de ataques e distribuição de conteúdo.'),
}


def home_highlights(page, prefix, lang):
    """Show one merged change per project and link to the complete localized records."""
    start = page.index('<section id="contributions">')
    end = page.index('</section>', start)
    section = page[start:end]
    cards = section[:section.index('<p class="inreview">')].rstrip()

    def first_change(match):
        return '<ul class="lines">' + match[1].split('</li>', 1)[0] + '</li></ul>'

    cards = re.sub(r'<ul class="lines">(.*?)</ul>', first_change, cards, flags=re.S)
    seen = [0]
    def limit_card(match):
        seen[0] += 1
        return match[0] if seen[0] <= 3 else ""
    cards = re.sub(r'<article class="card">.*?</article>', limit_card, cards, flags=re.S)
    label = local(lang, ('View all contributions', 'Tüm katkıları gör', 'Ver todos los aportes', 'Ver todas as contribuições'))
    page = page[:start] + cards + f'<p><a href="{prefix}impact/">{label} →</a></p>' + page[end:]
    start = page.index('<details>', page.index('id="patents"'))
    end = page.index('</details>', start) + len('</details>')
    label = page[start:end].split('<summary>')[1].split('</summary>')[0]
    return page[:start] + f'<p><a href="{prefix}patents/">{label} →</a></p>' + page[end:]
