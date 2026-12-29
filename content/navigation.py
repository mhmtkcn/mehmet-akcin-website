"""Static links in every locale, including when JavaScript is unavailable."""
from html import escape
from .profile import LABELS, local

TEXT = {
    'menu': ('Menu', 'Menü', 'Menú', 'Menu'),
    'research': ('Research', 'Araştırma', 'Investigación', 'Pesquisa'),
    'speaking': ('Speaking & Teaching', 'Konuşmalar ve Dersler', 'Charlas y clases', 'Palestras e aulas'),
    'talks': ('Talks & interviews', 'Konuşmalar ve röportajlar', 'Charlas y entrevistas', 'Palestras e entrevistas'),
    'press': ('Press', 'Basın', 'Prensa', 'Imprensa'),
    'topics': ('Technical topics', 'Teknik konular', 'Temas técnicos', 'Tópicos técnicos'),
    'articles': ('Articles', 'Yazılar', 'Artículos', 'Artigos'),
    'about': ('About', 'Hakkımda', 'Acerca de mí', 'Sobre mim'),
    'bio': ('Biography', 'Biyografi', 'Biografía', 'Biografia'),
    'path': ('Career', 'Kariyer', 'Trayectoria', 'Carreira'),
    'work': ('Work at EdgeUno', 'EdgeUno’daki çalışmalarım', 'Mi trabajo en EdgeUno', 'Meu trabalho na EdgeUno'),
    'contributions': ('Contributions', 'Katkılar', 'Aportes', 'Contribuições'),
}


def menu(lang, prefix, ui, current):
    def label(key):
        return escape(local(lang, TEXT.get(key) or LABELS[key]))

    def link(path, name):
        href = prefix + path
        state = ' aria-current="page"' if current == href else ''
        return f'<a href="{href}"{state}>{name}</a>'

    def group(name, items):
        links = ''.join(link(path, label(key)) for path, key in items)
        return f'<details class="submenu"><summary>{name}</summary><div>{links}</div></details>'

    blog = group(ui['blog'], [('blog/', 'articles'), ('topics/', 'topics'), ('behind-the-internet/', 'behind-the-internet'),
                              ('research/', 'research')])
    events = group(label('speaking'), [('teaching/', 'teaching'), ('speaker/', 'speaker'),
                                       ('talks/', 'talks'), ('press/', 'press')])
    about = group(label('about'), [('#about', 'bio'), ('#path', 'path'), ('#work', 'work'), ('story/', 'story'),
                                    ('patents/', 'patents'), ('impact/', 'impact'),
                                    ('#contributions', 'contributions')])
    return f"""<button type="button" id="menu-toggle" aria-controls="section-links" aria-expanded="false" hidden>{label('menu')}</button>
    <nav id="section-links" class="nav" aria-label="{ui['nav_aria']}">
      {link('tools/', ui['tools'])}
      {blog}
      {events}
      {about}
      <a class="navcta" href="https://mehmet.edgeuno.com">{ui['booknav']}</a>
    </nav>
    <script>{BEHAVIOR}</script>"""


BEHAVIOR = """
(function () {
  const btn = document.getElementById('menu-toggle');
  const nav = document.getElementById('section-links');
  const mobile = matchMedia('(max-width: 1120px)');
  function close(except) {
    nav.querySelectorAll('details[open]').forEach(d => { if (d !== except) d.open = false; });
    if (!except) btn.setAttribute('aria-expanded', 'false');
  }
  function layout() {
    close();
    btn.hidden = !mobile.matches;
    nav.classList.toggle('compact', mobile.matches);
  }
  layout();
  mobile.addEventListener('change', layout);
  btn.addEventListener('click', () => {
    if (btn.getAttribute('aria-expanded') === 'true') close();
    else btn.setAttribute('aria-expanded', 'true');
  });
  document.addEventListener('click', e => {
    if (btn.contains(e.target)) return;
    if (!nav.contains(e.target) || e.target.closest('a')) close();
    else if (e.target.closest('summary')) close(e.target.closest('details'));
  });
  document.addEventListener('focusin', e => {
    if (!nav.contains(e.target) && e.target !== btn) close();
    else if (nav.contains(e.target)) {
      nav.querySelectorAll('details[open]').forEach(d => { if (!d.contains(e.target)) d.open = false; });
    }
  });
  document.addEventListener('keydown', e => {
    if (e.key !== 'Escape') return;
    const open = nav.querySelector('details[open]');
    if (open) {
      open.open = false;
      open.querySelector('summary').focus();
    } else if (btn.getAttribute('aria-expanded') === 'true') {
      close();
      btn.focus();
    }
  });
})();
"""
