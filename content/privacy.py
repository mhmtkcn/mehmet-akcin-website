# -*- coding: utf-8 -*-
# Privacy page, one localized version per language (not word-for-word translations).
# %%EMAIL%% is replaced at build time with an entity-encoded mailto link.

UPDATED = "2026-12-12"

PRIVACY = {
"en": dict(
  path="/privacy/", link="Privacy", title="Privacy", meta_title="Privacy | Mehmet Akcin",
  desc="How mehmet.akcin.net handles your data: cookie-free audience measurement, hosting, embedded services and how to reach me.",
  dek="I use privacy-conscious audience measurement, not advertising. Below is what your browser stores and what the services that deliver this site receive.",
  body="""
<h2>Who runs this site</h2>
<p>This is my personal website. I'm Mehmet Akcin, and I'm responsible for it. It is not an EdgeUno website. You can reach me at %%EMAIL%%.</p>

<h2>What I collect</h2>
<p>There are no forms, accounts, comments or advertising on the main site. I use GoatCounter on the homepage and blog to understand aggregate traffic, including visited pages, referrals, approximate country, browser and device information. It also keeps a few anonymous totals, such as how often an install command is copied or a contact link is opened, with nothing about who did it. GoatCounter does not set visitor cookies or persist IP addresses or full user-agent strings. It temporarily processes IP and browser information to count repeat visits. I do not sell visitor data. See the <a href="https://www.goatcounter.com/help/privacy" rel="noopener">GoatCounter privacy policy</a>. Analytics are not loaded in the games or when Do Not Track or Global Privacy Control is enabled.</p>

<h2>What your browser keeps</h2>
<p>If you switch between day and night mode or choose a language, your browser remembers that choice using local storage. It stays on your device, it's never sent to me, and you can clear it any time from your browser settings.</p>

<h2>Hosting</h2>
<p>The site is hosted on GitHub Pages, run by GitHub, Inc. in the United States. Like any web host, GitHub records the IP addresses of visitors to keep the service secure. I don't have access to those records. See the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">GitHub privacy statement</a>.</p>

<h2>Content from other services</h2>
<ul>
<li><b>TradingView.</b> The AIB Data Centers stock quote on the home page comes from TradingView. It loads when you scroll to it, and TradingView then receives your IP address and may set its own cookies. See the <a href="https://www.tradingview.com/privacy-policy/" rel="noopener">TradingView privacy policy</a>.</li>
<li><b>PQ Ready and Menzil.</b> The two boxes at the top of the home page send the domain or host you type to PQ Ready (pq.akcin.net) or Menzil (miami.akcin.net). I run both. They use what you type only to run the check, and keep results for a few minutes so repeat checks are fast.</li>
<li><b>Links.</b> Links to LinkedIn, X, my booking page and other sites take you to services with their own privacy policies.</li>
</ul>

<h2>If you email me</h2>
<p>I use your email only to reply to you, and I don't add you to any list.</p>

<h2>Your rights</h2>
<p>Depending on where you live, laws such as the GDPR (European Union and United Kingdom), the LGPD (Brazil), Law 1581 of 2012 (Colombia), KVKK (Türkiye) and the CCPA (California) give you the right to ask what data I hold about you, to correct it or to delete it. Write to me at %%EMAIL%% and I'll answer within 30 days.</p>

<h2>Changes</h2>
<p>If anything here changes, I'll update this page and the date below.</p>
"""),
"tr": dict(
  path="/tr/gizlilik/", link="Gizlilik", title="Gizlilik", meta_title="Gizlilik | Mehmet Akcin",
  desc="mehmet.akcin.net verilerinizi nasıl ele alıyor: çerezsiz ziyaret istatistikleri, barındırma, gömülü hizmetler ve iletişim.",
  dek="Bu sitede reklam değil, gizliliğe duyarlı ziyaret istatistikleri kullanıyorum. Aşağıda tarayıcınızın neleri sakladığını ve siteyi sunan hizmetlerin hangi bilgileri aldığını açıklıyorum.",
  body="""
<h2>Siteyi kim yönetiyor</h2>
<p>Bu benim kişisel web sitem. Ben Mehmet Akcin, siteden ben sorumluyum. Bu bir EdgeUno sitesi değildir. Bana %%EMAIL%% adresinden ulaşabilirsiniz.</p>

<h2>Hangi verileri topluyorum</h2>
<p>Ana sitede form, üyelik, yorum veya reklam yok. Ana sayfada ve blogda toplam ziyaretleri, ziyaret edilen sayfaları, yönlendiren kaynakları, yaklaşık ülkeyi, tarayıcı ve cihaz bilgilerini anlamak için GoatCounter kullanıyorum. Kurulum komutunun kaç kez kopyalandığı ya da iletişim bağlantılarının kaç kez açıldığı gibi birkaç işlemi de, kimin yaptığına dair hiçbir bilgi tutmadan yalnızca toplam olarak sayıyorum. GoatCounter ziyaretçi çerezi kullanmaz; IP adreslerini veya tam kullanıcı aracısı bilgilerini kalıcı olarak saklamaz. Tekrarlanan ziyaretleri saymak için IP ve tarayıcı bilgilerini geçici olarak işler. Ziyaretçi verilerini satmam. Bkz. <a href="https://www.goatcounter.com/help/privacy" rel="noopener">GoatCounter gizlilik politikası</a>. Oyunlarda veya Do Not Track ya da Global Privacy Control etkinse analiz yüklenmez.</p>

<h2>Tarayıcınızın sakladıkları</h2>
<p>Gündüz ve gece modu arasında geçiş yaparsanız ya da bir dil seçerseniz, tarayıcınız bu tercihi yerel depolamada (local storage) hatırlar. Bu bilgi yalnızca cihazınızda kalır, bana gönderilmez ve tarayıcı ayarlarınızdan istediğiniz zaman silebilirsiniz.</p>

<h2>Barındırma</h2>
<p>Site, ABD merkezli GitHub, Inc.’in işlettiği GitHub Pages üzerinde barındırılıyor. Her barındırma hizmeti gibi GitHub da güvenlik amacıyla ziyaretçilerin IP adreslerini kaydeder. Bu kayıtlara benim erişimim yok. Ayrıntılar için <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">GitHub gizlilik bildirimine</a> bakabilirsiniz.</p>

<h2>Başka hizmetlerden gelen içerik</h2>
<ul>
<li><b>TradingView.</b> Ana sayfadaki AIB Data Centers hisse fiyatı TradingView’dan gelir. Fiyat kutusuna geldiğinizde yüklenir; TradingView bu sırada IP adresinizi görür ve kendi çerezlerini kullanabilir. Bkz. <a href="https://www.tradingview.com/privacy-policy/" rel="noopener">TradingView gizlilik politikası</a>.</li>
<li><b>PQ Ready ve Menzil.</b> Ana sayfanın üstündeki iki kutu, yazdığınız alan adını ya da sunucuyu PQ Ready’ye (pq.akcin.net) veya Menzil’e (miami.akcin.net) gönderir. İkisini de ben çalıştırıyorum. Yazdığınızı yalnızca kontrolü yapmak için kullanırlar ve tekrar eden kontroller hızlı olsun diye sonuçları birkaç dakika saklarlar.</li>
<li><b>Bağlantılar.</b> LinkedIn, X, randevu sayfam ve diğer sitelere verilen bağlantılar, kendi gizlilik politikaları olan hizmetlere gider.</li>
</ul>

<h2>Bana e-posta gönderirseniz</h2>
<p>E-postanızı yalnızca size cevap vermek için kullanırım ve sizi hiçbir listeye eklemem.</p>

<h2>Haklarınız</h2>
<p>Yaşadığınız yere göre KVKK (Türkiye), GDPR (Avrupa Birliği ve Birleşik Krallık), LGPD (Brezilya), 1581 sayılı Kanun (Kolombiya) ve CCPA (Kaliforniya) gibi yasalar, hakkınızda tuttuğum verileri öğrenme, düzeltme ya da sildirme hakkı tanır. %%EMAIL%% adresine yazmanız yeterli; 30 gün içinde dönüş yaparım.</p>

<h2>Değişiklikler</h2>
<p>Burada bir şey değişirse bu sayfayı ve aşağıdaki tarihi güncellerim.</p>
"""),
"es": dict(
  path="/es/privacidad/", link="Privacidad", title="Privacidad", meta_title="Privacidad | Mehmet Akcin",
  desc="Cómo maneja sus datos mehmet.akcin.net: estadísticas sin cookies, hosting, servicios integrados y contacto.",
  dek="En este sitio uso estadísticas respetuosas de la privacidad, no publicidad. A continuación explico qué guarda su navegador y qué información reciben los servicios que hacen posible el sitio.",
  body="""
<h2>Quién está detrás de este sitio</h2>
<p>Este es mi sitio web personal. Soy Mehmet Akcin y soy el responsable. No es un sitio de EdgeUno. Puede escribirme a %%EMAIL%%.</p>

<h2>Qué datos recojo</h2>
<p>En el sitio principal no hay formularios, cuentas, comentarios ni publicidad. Uso GoatCounter en la página de inicio y el blog para conocer el tráfico agregado, incluidas las páginas visitadas, las referencias, el país aproximado y los datos del navegador y dispositivo. También lleva algunos totales anónimos, como cuántas veces se copia un comando de instalación o se abre un enlace de contacto, sin nada sobre quién lo hizo. GoatCounter no utiliza cookies de visitantes ni almacena de forma persistente las direcciones IP o los agentes de usuario completos. Procesa temporalmente la IP y datos del navegador para contar visitas repetidas. No vendo datos de visitantes. Consulte la <a href="https://www.goatcounter.com/help/privacy" rel="noopener">política de privacidad de GoatCounter</a>. No se carga la analítica en los juegos ni cuando están activados Do Not Track o Global Privacy Control.</p>

<h2>Lo que guarda su navegador</h2>
<p>Si cambia entre el modo día y el modo noche o elige un idioma, su navegador recuerda esa preferencia en el almacenamiento local. Se queda en su dispositivo, nunca me llega y puede borrarla cuando quiera desde la configuración del navegador.</p>

<h2>Hosting</h2>
<p>El sitio está alojado en GitHub Pages, de GitHub, Inc., en Estados Unidos. Como cualquier proveedor de hosting, GitHub registra las direcciones IP de los visitantes por seguridad. Yo no tengo acceso a esos registros. Consulte la <a href="https://docs.github.com/es/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">declaración de privacidad de GitHub</a>.</p>

<h2>Contenido de otros servicios</h2>
<ul>
<li><b>TradingView.</b> La cotización de AIB Data Centers en la página de inicio viene de TradingView. Se carga cuando usted llega a ella; en ese momento TradingView recibe su dirección IP y puede usar sus propias cookies. Consulte la <a href="https://www.tradingview.com/privacy-policy/" rel="noopener">política de privacidad de TradingView</a>.</li>
<li><b>PQ Ready y Menzil.</b> Las dos casillas de la parte superior de la página de inicio envían el dominio o host que usted escribe a PQ Ready (pq.akcin.net) o a Menzil (miami.akcin.net). Yo opero ambos. Usan lo que escribe solo para hacer la revisión y guardan los resultados unos minutos para que las revisiones repetidas sean rápidas.</li>
<li><b>Enlaces.</b> Los enlaces a LinkedIn, X, mi página de citas y otros sitios lo llevan a servicios con sus propias políticas de privacidad.</li>
</ul>

<h2>Si me escribe</h2>
<p>Uso su correo solo para responderle y no lo agrego a ninguna lista.</p>

<h2>Sus derechos</h2>
<p>Según dónde viva, normas como la Ley 1581 de 2012 de Colombia (habeas data), el RGPD (Unión Europea y Reino Unido), la LGPD (Brasil), la KVKK (Turquía) y la CCPA (California) le dan derecho a saber qué datos suyos tengo, a corregirlos o a pedir que los borre. Escríbame a %%EMAIL%% y le respondo en un máximo de 30 días.</p>

<h2>Cambios</h2>
<p>Si algo de esto cambia, actualizo esta página y la fecha de abajo.</p>
"""),
"pt": dict(
  path="/pt/privacidade/", link="Privacidade", title="Privacidade", meta_title="Privacidade | Mehmet Akcin",
  desc="Como o mehmet.akcin.net trata seus dados: estatísticas sem cookies, hospedagem, serviços incorporados e contato.",
  dek="Uso estatísticas de visitas que respeitam a privacidade, não publicidade. Abaixo explico o que seu navegador armazena e quais informações os serviços que disponibilizam o site recebem.",
  body="""
<h2>Quem é o responsável</h2>
<p>Este é o meu site pessoal. Sou Mehmet Akcin e sou o responsável por ele. Não é um site da EdgeUno. Você pode falar comigo pelo %%EMAIL%%.</p>

<h2>Quais dados eu coleto</h2>
<p>No site principal não há formulários, contas, comentários nem publicidade. Uso GoatCounter na página inicial e no blog para entender o tráfego agregado, incluindo páginas visitadas, referências, país aproximado e informações de navegador e dispositivo. Também guarda alguns totais anônimos, como quantas vezes um comando de instalação é copiado ou um link de contato é aberto, sem nada sobre quem fez isso. O GoatCounter não usa cookies de visitantes nem armazena de forma persistente endereços IP ou agentes de usuário completos. Processa temporariamente informações de IP e navegador para contar visitas repetidas. Não vendo dados de visitantes. Veja a <a href="https://www.goatcounter.com/help/privacy" rel="noopener">política de privacidade do GoatCounter</a>. A análise não é carregada nos jogos nem quando Do Not Track ou Global Privacy Control está ativado.</p>

<h2>O que o seu navegador guarda</h2>
<p>Se você alternar entre o modo dia e o modo noite ou escolher um idioma, o seu navegador lembra essa preferência no armazenamento local. Ela fica no seu aparelho, nunca chega até mim e você pode apagá-la quando quiser nas configurações do navegador.</p>

<h2>Hospedagem</h2>
<p>O site está hospedado no GitHub Pages, da GitHub, Inc., nos Estados Unidos. Como qualquer serviço de hospedagem, o GitHub registra os endereços IP dos visitantes por segurança. Eu não tenho acesso a esses registros. Veja a <a href="https://docs.github.com/pt/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">declaração de privacidade do GitHub</a>.</p>

<h2>Conteúdo de outros serviços</h2>
<ul>
<li><b>TradingView.</b> A cotação da AIB Data Centers na página inicial vem do TradingView. Ela carrega quando você chega até ela; nesse momento o TradingView recebe o seu endereço IP e pode usar cookies próprios. Veja a <a href="https://www.tradingview.com/privacy-policy/" rel="noopener">política de privacidade do TradingView</a>.</li>
<li><b>PQ Ready e Menzil.</b> As duas caixas no topo da página inicial enviam o domínio ou host que você digita para o PQ Ready (pq.akcin.net) ou para o Menzil (miami.akcin.net). Eu opero os dois. Eles usam o que você digita só para fazer a verificação e guardam os resultados por alguns minutos para que verificações repetidas sejam rápidas.</li>
<li><b>Links.</b> Os links para LinkedIn, X, minha página de agendamento e outros sites levam a serviços com as suas próprias políticas de privacidade.</li>
</ul>

<h2>Se você me mandar um e-mail</h2>
<p>Uso o seu e-mail só para responder e não coloco você em nenhuma lista.</p>

<h2>Seus direitos</h2>
<p>Dependendo de onde você mora, leis como a LGPD (Brasil), o GDPR (União Europeia e Reino Unido), a Lei 1581 de 2012 (Colômbia), a KVKK (Turquia) e a CCPA (Califórnia) garantem o direito de saber quais dados seus eu tenho, de corrigi-los ou de pedir que sejam apagados. É só escrever para %%EMAIL%% que eu respondo em até 30 dias.</p>

<h2>Alterações</h2>
<p>Se algo aqui mudar, atualizo esta página e a data abaixo.</p>
"""),
}

UPDATED_LABEL = {"en": "Last updated", "tr": "Son güncelleme", "es": "Última actualización", "pt": "Última atualização"}
