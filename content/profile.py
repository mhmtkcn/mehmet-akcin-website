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
    "story": ("Why I built EdgeUno", "EdgeUno’yu neden kurdum", "Por qué fundé EdgeUno", "Por que fundei a EdgeUno"),
}
CSS = """
.profile{margin:auto;max-width:850px;padding-block:clamp(32px,6vw,78px);overflow-wrap:anywhere}
.profile h1{font-size:clamp(2rem,5vw,3.8rem);letter-spacing:-.04em;line-height:1.08;margin:0 0 .35em}
.profile h2{font-size:1.45rem;line-height:1.22;margin:.2em 0 .5em}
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
.profile .pat .note{flex-basis:100%;max-width:68ch;color:var(--muted)}
.profile details{padding:1em 0;border-top:1px solid var(--line)}
.profile summary{cursor:pointer;font-weight:700}
.profile blockquote{margin:0 0 2.4rem;padding:0;font-size:clamp(1.9rem,4.4vw,3rem);font-weight:600;line-height:1.12;letter-spacing:-.03em;color:var(--ink);max-width:22ch;text-wrap:balance}
.profile blockquote::before{content:"“";display:block;height:.55em;color:var(--signal);font-size:1.6em;line-height:1}
@media(max-width:540px){.profile img{float:none;margin:0 0 16px}}
"""


def local(l, values):
    return values[("en", "tr", "es", "pt").index(l)]


def link(prefix, l, slug):
    return f'<a href="{prefix}{slug}/">{local(l, LABELS[slug])}</a>'


def downstream_adoption(lang):
    """Verified dependency adoption, kept separate from authored contributions."""
    heading = local(lang, ("Downstream adoption", "Diğer projelerde kullanım", "Adopción en otros proyectos", "Adoção em outros projetos"))
    message = local(lang, (
        "On December 21, 2026, <a href=\"https://github.com/opengeoip/geoip-builder/pull/117\">OpenGeoIP #117</a> merged a dependency upgrade to <a href=\"https://github.com/bgpkit/bgpkit-parser/releases/tag/v0.25.2\">BGPKIT Parser v0.25.2</a>. The release notes include all three of my BGP/MRT encoding fixes (#393, #394 and #395).",
        "21 Aralık 2026 tarihinde <a href=\"https://github.com/opengeoip/geoip-builder/pull/117\">OpenGeoIP #117</a>, bağımlılığını <a href=\"https://github.com/bgpkit/bgpkit-parser/releases/tag/v0.25.2\">BGPKIT Parser v0.25.2</a> sürümüne yükselten değişikliği birleştirdi. Sürüm notlarında üç BGP/MRT kodlama düzeltmemin tamamı (#393, #394 ve #395) yer alıyor.",
        "El 21 de diciembre de 2026, <a href=\"https://github.com/opengeoip/geoip-builder/pull/117\">OpenGeoIP #117</a> integró una actualización de su dependencia a <a href=\"https://github.com/bgpkit/bgpkit-parser/releases/tag/v0.25.2\">BGPKIT Parser v0.25.2</a>. Las notas de la versión incluyen mis tres correcciones de codificación BGP/MRT (#393, #394 y #395).",
        "Em 21 de dezembro de 2026, <a href=\"https://github.com/opengeoip/geoip-builder/pull/117\">OpenGeoIP #117</a> integrou uma atualização de sua dependência para <a href=\"https://github.com/bgpkit/bgpkit-parser/releases/tag/v0.25.2\">BGPKIT Parser v0.25.2</a>. As notas da versão incluem minhas três correções de codificação BGP/MRT (#393, #394 e #395).",
    ))
    return f'<section id="downstream-adoption" class="entry"><h2>{heading}</h2><p>{message}</p></section>'


# One plain sentence per patent family, summarized from the published abstracts.
PATENT_NOTES = {
    "US9621577B2": (
        "When a site is hit by a denial-of-service attack, a gateway works with the internet provider or exchange to pull the attack traffic toward itself and filter it there.",
        "Bir site hizmet engelleme saldırısı aldığında, bir ağ geçidi internet sağlayıcısı veya değişim noktasıyla anlaşıp saldırı trafiğini kendine çeker ve orada süzer.",
        "Cuando un sitio recibe un ataque de denegación de servicio, un gateway coordina con el proveedor de internet o el punto de intercambio para atraer ese tráfico y filtrarlo ahí.",
        "Quando um site sofre um ataque de negação de serviço, um gateway combina com o provedor ou o ponto de troca de tráfego para atrair esse tráfego e filtrá-lo ali."),
    "US9769193B2": (
        "Checks security records on both the old and the new name servers before a domain can be moved, so a hijacker who doesn’t control the original server can be stopped.",
        "Bir alan adı taşınmadan önce hem eski hem yeni ad sunucusundaki güvenlik kayıtlarını kontrol eder; böylece asıl sunucuyu yönetmeyen bir saldırgan durdurulabilir.",
        "Revisa los registros de seguridad en el servidor de nombres anterior y en el nuevo antes de mover un dominio, para frenar a quien intente robarlo sin controlar el servidor original.",
        "Confere os registros de segurança no servidor de nomes antigo e no novo antes de mover um domínio, para barrar quem tenta sequestrá-lo sem controlar o servidor original."),
    "US9894041B2": (
        "Hides the name you are looking up inside an encrypted one, so a DNS server you don’t trust can pass the question along without reading or changing it.",
        "Sorguladığınız adı şifreli başka bir adın içine gizler; böylece güvenmediğiniz bir DNS sunucusu soruyu okuyamadan ve değiştiremeden iletir.",
        "Esconde el nombre que consultas dentro de otro cifrado, para que un servidor DNS en el que no confías pueda pasar la pregunta sin leerla ni cambiarla.",
        "Esconde o nome que você consulta dentro de outro criptografado, para que um servidor DNS em que você não confia repasse a pergunta sem ler nem alterar."),
    "US10270806B2": (
        "Some internet providers answer a mistyped name with their own page. This lets an app ask a DNS server it trusts instead, so it can tell when a name really doesn’t exist.",
        "Bazı internet sağlayıcıları yanlış yazılan bir ada kendi sayfalarıyla yanıt verir. Bu yöntemle uygulama güvendiği bir DNS sunucusuna sorar ve adın gerçekten var olmadığını anlayabilir.",
        "Algunos proveedores de internet responden a un nombre mal escrito con su propia página. Esto permite que la aplicación consulte un servidor DNS de confianza y sepa cuándo un nombre de verdad no existe.",
        "Alguns provedores respondem a um nome digitado errado com a própria página. Isto permite que o aplicativo consulte um servidor DNS de confiança e saiba quando um nome realmente não existe."),
    "US9887956B2": (
        "Lets a device tell a DNS cache to drop some or all of its stored answers and fetch fresh ones.",
        "Bir cihazın DNS önbelleğine kayıtlı yanıtların bir kısmını ya da tamamını silip yenilerini almasını söyleyebilmesini sağlar.",
        "Permite que un dispositivo le pida a una caché DNS que borre algunas o todas las respuestas guardadas y traiga otras nuevas.",
        "Permite que um dispositivo peça a um cache DNS que apague algumas ou todas as respostas guardadas e busque novas."),
    "US10298539B2": (
        "Keeps a standby name server on record, used only when every active one for the domain is unreachable.",
        "Alan adının etkin ad sunucularının hiçbirine ulaşılamadığında devreye giren yedek bir ad sunucusunu kayıtta tutar.",
        "Mantiene registrado un servidor de nombres de reserva que solo se usa cuando ninguno de los activos del dominio responde.",
        "Mantém registrado um servidor de nomes reserva, usado só quando nenhum dos ativos do domínio responde."),
    "US9819760B2": (
        "Speeds up large downloads such as videos and software updates by keeping a copy on a device already on your local network.",
        "Video ve yazılım güncellemesi gibi büyük indirmeleri, yerel ağınızdaki bir cihazda kopya tutarak hızlandırır.",
        "Acelera descargas grandes, como videos y actualizaciones de software, al guardar una copia en un equipo que ya está en tu red local.",
        "Acelera downloads grandes, como vídeos e atualizações de software, guardando uma cópia em um dispositivo que já está na sua rede local."),
}


def with_patent_notes(patents, lang):
    for number, notes in PATENT_NOTES.items():
        patents, n = re.subn(rf'(<li>(?:(?!</li>).)*?/patent/{number}/(?:(?!</li>).)*)</li>',
                             lambda m: f'{m[1]}<span class="note">{local(lang, notes)}</span></li>', patents, flags=re.S)
        assert n == 1, number
    return patents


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
    def post_link(key):
        item = next(p for p in posts if p["id"].endswith("-" + key))["langs"][l]
        return f'<a href="{item["path"]}">{html.escape(item["title"].rstrip("."))}</a>'

    before = t("To prepare:", "Hazırlık için:", "Para prepararse:", "Para se preparar:")
    reading = (f'<a href="{prefix}tools/menzil/">Menzil</a>', post_link("ceremony"), post_link("latam-data-centers"),
               link(prefix, l, "story"), f'<a href="{prefix}tools/derbent/">Derbent</a>')
    pages["teaching"] = (
        t("I offer guest lectures for universities without a speaking fee. Pick a question and we’ll work through it together.",
          "Üniversitelerde konuk eğitmen olarak ücret almadan ders veriyorum. Bir soru seçin, birlikte yanıtlayalım.",
          "Ofrezco clases invitadas en universidades sin cobrar honorarios. Elijan una pregunta y la resolvemos juntos.",
          "Dou aulas como convidado em universidades sem cobrar cachê. Escolham uma pergunta e vamos resolvê-la juntos."),
        "".join(row(a, b + f" {before} {ref}" + ("" if ref.endswith("?</a>") else ".")) for (a, b), ref in zip(topics, reading)) + f"<p>{instructions}</p>",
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
        '<img src="/mehmet-akcin.jpg" alt="Mehmet Akcin" width="104" height="104">' + row("Mehmet Akcin", short) +
        f'<details><summary>{t("Full bio","Biyografi","Biografía","Biografia")}</summary>{bio}</details>' +
        ''.join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a,b in topics) +
        f'<p><a href="{prefix}talks/">{t("Past talks","Geçmiş konuşmalar","Charlas anteriores","Palestras anteriores")} →</a></p><p>{instructions}</p>',
        button(t("Bio, photo and topics","Biyografi, fotoğraf ve konular","Biografía, foto y temas","Biografia, foto e temas") + " (.zip)", kit) + button(invite))
    patents = take(r'id="patents">.*?<details>.*?</summary>(.*?)</details>')
    pages["patents"] = (take(r'id="patents">.*?<p class="meta">(.*?)</p>'), with_patent_notes(patents, l), "")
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
        + take(r'<section id="contributions">.*?(<div class="job">.*?)</section>')
        + downstream_adoption(l), "")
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
    trip, why = re.findall(r'<p>(.*?)</p>', take(r'<div class="card why">(.*?)<p class="quote">'), re.S)
    rank = '<a href="https://asrank.caida.org/asns/7195">CAIDA AS Rank</a>'
    quote = take(r'<p class="quote">(.*?)</p>')
    pages["story"] = (
        t("A trip to Colombia for my eyes turned into a company. This is how it happened.",
          "Gözlerim için Kolombiya’ya yaptığım bir yolculuk sonunda bir şirkete dönüştü. Hikâye şöyle başladı.",
          "Un viaje a Colombia por mis ojos terminó convirtiéndose en una empresa. Así pasó.",
          "Uma viagem à Colômbia por causa dos meus olhos acabou virando uma empresa. Foi assim."),
        f'<blockquote>{quote}</blockquote>'
        + row(t("A trip for my eyes", "Gözlerim için bir yolculuk", "Un viaje por mis ojos", "Uma viagem pelos meus olhos"), trip)
        + row(t("Asking why", "Neden diye sormak", "Preguntarme por qué", "Perguntar por quê"), why)
        + row(t("Work I already knew", "Zaten bildiğim iş", "Un trabajo que ya conocía", "Um trabalho que eu já conhecia"),
              t("By then I had spent more than ten years on parts of the internet most people never see. At ICANN I helped bring anycast to L-root and ran the first DNS root key ceremony. At Microsoft I worked on DNS, and at Yahoo on interconnection strategy for its global network. I had also founded IX.PR, the first internet exchange point in the Caribbean. Slow, expensive connectivity was a problem I knew how to work on.",
                "O zamana kadar on yılı aşkın süredir internetin çoğu insanın hiç görmediği kısımlarında çalışmıştım. ICANN’de L-root’a anycast getirilmesine yardım ettim ve ilk DNS kök anahtarı törenini yönettim. Microsoft’ta DNS üzerinde, Yahoo’da ise küresel ağın ara bağlantı stratejisi üzerinde çalıştım. Karayipler’in ilk internet değişim noktası IX.PR’ı da kurmuştum. Yavaş ve pahalı bağlantı, üzerinde nasıl çalışılacağını bildiğim bir sorundu.",
                "Para entonces llevaba más de diez años trabajando en partes de internet que casi nadie ve. En ICANN ayudé a llevar anycast a L-root y dirigí la primera ceremonia de la clave raíz del DNS. En Microsoft trabajé en DNS y en Yahoo, en la estrategia de interconexión de su red global. También había fundado IX.PR, el primer punto de intercambio de internet del Caribe. Una conectividad lenta y cara era un problema que sabía cómo atacar.",
                "Naquela época eu já tinha mais de dez anos de trabalho em partes da internet que quase ninguém vê. Na ICANN ajudei a levar anycast para o L-root e conduzi a primeira cerimônia da chave raiz do DNS. Na Microsoft trabalhei com DNS e, no Yahoo, com a estratégia de interconexão da rede global. Também tinha fundado o IX.PR, o primeiro ponto de troca de tráfego do Caribe. Conectividade lenta e cara era um problema que eu sabia como atacar."))
        + row(t("Starting EdgeUno", "EdgeUno’yu kurmak", "Fundar EdgeUno", "Fundar a EdgeUno"),
              t(f"I founded EdgeUno in 2018 to build a network for Latin America first. We grew through four acquisitions and partnerships. Today EdgeUno sells connectivity, edge compute and security in the United States, Mexico, Brazil, Colombia, Argentina, Chile, Peru, Ecuador and Türkiye. As of December 2026 our network, AS7195, ranks #19 worldwide in {rank}, the highest of any Latin American network.",
                f"EdgeUno’yu 2018’de, önce Latin Amerika için bir ağ kurmak üzere başlattım. Dört satın alma ve ortaklıklarla büyüdük. Bugün EdgeUno ABD, Meksika, Brezilya, Kolombiya, Arjantin, Şili, Peru, Ekvador ve Türkiye’de bağlantı, edge bilişim ve güvenlik hizmeti sunuyor. Aralık 2026 itibarıyla ağımız AS7195, {rank} sıralamasında dünyada 19. sırada. Bu, Latin Amerikalı ağlar arasındaki en yüksek sıra.",
                f"Fundé EdgeUno en 2018 para construir una red pensando primero en Latinoamérica. Crecimos con cuatro adquisiciones y alianzas. Hoy EdgeUno vende conectividad, edge computing y seguridad en Estados Unidos, México, Brasil, Colombia, Argentina, Chile, Perú, Ecuador y Turquía. A diciembre de 2026, nuestra red, AS7195, ocupa el puesto 19 del mundo en el {rank}, el más alto de cualquier red latinoamericana.",
                f"Fundei a EdgeUno em 2018 para construir uma rede pensando primeiro na América Latina. Crescemos com quatro aquisições e parcerias. Hoje a EdgeUno vende conectividade, edge computing e segurança nos Estados Unidos, México, Brasil, Colômbia, Argentina, Chile, Peru, Equador e Turquia. Em dezembro de 2026, nossa rede, AS7195, ocupa o 19º lugar no mundo no {rank}, a melhor posição entre as redes latino-americanas."))
        + row(t("Back to where it started", "Başladığı yere dönmek", "Volver al principio", "De volta ao começo"),
              t("This all started with my eyes, so this part matters to me.",
                "Her şey gözlerimle başladı, bu yüzden bu kısım benim için çok önemli.",
                "Todo empezó por mis ojos, así que esta parte me importa mucho.",
                "Tudo começou pelos meus olhos, então essa parte é importante para mim.")
              + " " + take(r'<div class="big">200\+</div><p>(.*?)</p>')),
        button(t("Visit EdgeUno", "EdgeUno’yu ziyaret et", "Visita EdgeUno", "Visite a EdgeUno"), "https://edgeuno.com/"))
    return pages

SEARCH_TITLES = {
    'teaching': ('Guest Lectures on DNS, BGP and Internet Infrastructure', 'DNS, BGP ve internet altyapısı dersleri', 'Clases sobre DNS, BGP e infraestructura de internet', 'Aulas sobre DNS, BGP e infraestrutura da internet'),
    'speaker': ('Internet Infrastructure Speaker Kit', 'Konuşmacı dosyası, biyografi ve sunum konuları', 'Kit de conferencista y temas de charlas', 'Kit do palestrante e temas de palestras'),
    'impact': ('Open Source Contributions and Impact', 'Açık kaynak projelerine katkılar', 'Contribuciones a proyectos de código abierto', 'Contribuições para projetos de código aberto'),
    'patents': ('10 US Patents in DNS, Security and Content Delivery', 'DNS ve ağ güvenliği alanında 10 ABD patenti', '10 patentes de EE. UU. sobre DNS y redes', '10 patentes dos EUA sobre DNS e redes'),
    'research': ('Research Notes on BGP, Data Centers and AI', 'BGP, veri merkezleri ve yapay zekâ araştırmaları', 'Investigación sobre BGP, centros de datos e IA', 'Pesquisa sobre BGP, data centers e IA'),
    'behind-the-internet': ('Behind the Internet | Engineering and Leadership', 'Behind the Internet | Mühendislik ve liderlik', 'Behind the Internet | Ingeniería y liderazgo', 'Behind the Internet | Engenharia e liderança'),
    'story': ('Why I Built EdgeUno for Latin America', 'EdgeUno’yu neden Latin Amerika için kurdum', 'Por qué fundé EdgeUno para Latinoamérica', 'Por que fundei a EdgeUno para a América Latina'),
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
    'story': ('A trip to Colombia in search of a keratoconus cure showed Mehmet Akcin how slow and costly Latin America’s internet was. In 2018 he founded EdgeUno to fix it.',
              'Keratokonus tedavisi için gittiği Kolombiya’da Mehmet Akcin, Latin Amerika’da internetin ne kadar yavaş ve pahalı olduğunu gördü. 2018’de bunu değiştirmek için EdgeUno’yu kurdu.',
              'Un viaje a Colombia en busca de una cura para su queratocono le mostró a Mehmet Akcin lo lento y caro que era internet en Latinoamérica. En 2018 fundó EdgeUno.',
              'Uma viagem à Colômbia em busca de uma cura para o ceratocone mostrou a Mehmet Akcin como a internet na América Latina era lenta e cara. Em 2018 ele fundou a EdgeUno.'),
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
