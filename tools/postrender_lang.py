"""Quarto post-render step: makes the English/Spanish switch part of the HTML itself.

Spanish pages are those under docs/es/ plus any page rendered with lang: es (the
Spanish paper notes and posts). On them, the navbar links point to the es/ pages and
their labels and the footer are translated. Every page gets a flag that links to the
same page in the other language. No JavaScript is involved, so the switch cannot be
lost to caching, slow loading or blocked scripts. The script is idempotent.
"""
import glob, html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('QUARTO_PROJECT_OUTPUT_DIR') or os.path.join(HERE, '..', 'docs')
OUT = os.path.abspath(OUT)

PAGES = ['index.html', 'research.html', 'publications.html', 'blog.html', 'teaching.html', 'media.html', 'cv.html', 'toc.html']
NAV_ES = {'Research': 'Investigación', 'Publications': 'Publicaciones', 'Blog': 'Blog',
          'Teaching': 'Docencia', 'Media': 'Medios', 'CV': 'CV'}
FOOTER = ('Department of Industrial Engineering, University of Chile',
          'Departamento de Ingeniería Industrial, Universidad de Chile')

FLAG_CL = ('<svg viewBox="0 0 30 20" width="22" height="15" aria-hidden="true"><rect width="30" height="10" fill="#fff"/>'
           '<rect y="10" width="30" height="10" fill="#D52B1E"/><rect width="10" height="10" fill="#0039A6"/>'
           '<polygon points="5.00,1.90 5.73,3.99 7.95,4.04 6.19,5.39 6.82,7.51 5.00,6.25 3.18,7.51 3.81,5.39 2.05,4.04 4.27,3.99" fill="#fff"/></svg>')
FLAG_GB = ('<svg viewBox="0 0 60 30" width="22" height="15" aria-hidden="true"><clipPath id="gbS"><path d="M0,0 v30 h60 v-30 z"/></clipPath>'
           '<clipPath id="gbT"><path d="M30,15 h30 v15 z v15 h-30 z h-30 v-15 z v-15 h30 z"/></clipPath><g clip-path="url(#gbS)">'
           '<path d="M0,0 v30 h60 v-30 z" fill="#012169"/><path d="M0,0 L60,30 M60,0 L0,30" stroke="#fff" stroke-width="6"/>'
           '<path d="M0,0 L60,30 M60,0 L0,30" clip-path="url(#gbT)" stroke="#C8102E" stroke-width="4"/>'
           '<path d="M30,0 v30 M0,15 h60" stroke="#fff" stroke-width="10"/><path d="M30,0 v30 M0,15 h60" stroke="#C8102E" stroke-width="6"/></g></svg>')


BROAD = {'Paper notes', 'Notas de artículos'}
INDEX_PATH = os.path.join(HERE, 'blog_index.json')
BLOG = json.load(open(INDEX_PATH, encoding='utf-8')) if os.path.exists(INDEX_PATH) else []


def related_block(rel):
    """'Posts on similar topics' for a post page: up to 5 posts in the same language sharing a topic."""
    m = re.match(r'posts/([^/]+)/index\.html$', rel)
    if not m:
        return ''
    me = next((d for d in BLOG if d['slug'] == m.group(1)), None)
    if not me:
        return ''
    mine = set(me['cats']) - BROAD
    scored = []
    for d in BLOG:
        if d['lang'] != me['lang'] or d['slug'] == me['slug']:
            continue
        shared = len(mine & set(d['cats']))
        if shared:
            scored.append((shared, d['number'], d))
    scored.sort(key=lambda t: (-t[0], -t[1]))
    if not scored:
        return ''
    head = 'Entradas sobre temas similares' if me['lang'] == 'es' else 'Posts on similar topics'
    toc = '../../es/toc.html' if me['lang'] == 'es' else '../../toc.html'
    more = 'Ver todas por tema' if me['lang'] == 'es' else 'All posts by topic'
    items = ''.join(f'<li><a href="../{d["slug"]}/index.html">[{d["number"]}] {html.escape(d["title"])}</a></li>'
                    for _, _, d in scored[:5])
    return (f'<section class="colada-related"><h2>{head}</h2><ul>{items}</ul>'
            f'<p class="colada-toc-link"><a href="{toc}">{more} &rarr;</a></p></section>\n')


def process(path):
    rel = os.path.relpath(path, OUT).replace(os.sep, '/')
    off = '../' * rel.count('/')
    s = open(path, encoding='utf-8').read()
    if '<nav class="navbar' not in s:
        return False
    head = s[:600]
    is_es = rel.startswith('es/') or 'lang="es"' in head
    orig = s
    a = s.index('<nav class="navbar')
    b = s.index('</nav>', a)
    nav = s[a:b]

    if is_es:
        for page in PAGES:
            nav = nav.replace(f'href="{off}{page}"', f'href="{off}es/{page}"')
        for en, es in NAV_ES.items():
            nav = nav.replace(f'<span class="menu-text">{en}</span>', f'<span class="menu-text">{es}</span>')
        s = s.replace(FOOTER[0], FOOTER[1])

    if 'lang-switch' not in nav:
        if rel.startswith('es/'):
            target = off + rel[3:]
        elif rel in PAGES:
            target = off + 'es/' + rel
        else:
            m = re.search(r'class="lang-switch-banner".*?<a href="([^"]+)"', s, re.S)
            target = m.group(1) if m else off + ('index.html' if is_es else 'es/index.html')
        flag = (f'<li class="nav-item lang-switch"><a class="nav-link lang-flag" href="{target}" '
                f'hreflang="{"en" if is_es else "es"}" title="{"English" if is_es else "Español"}" '
                f'aria-label="{"Switch to English" if is_es else "Ver en español"}">'
                f'{FLAG_GB if is_es else FLAG_CL}<span class="lang-code">{"EN" if is_es else "ES"}</span></a></li>\n')
        i = nav.index('navbar-nav navbar-nav-scroll ms-auto')
        j = nav.index('</ul>', i)
        nav = nav[:j] + flag + nav[j:]

    s = s[:a] + nav + s[b:]
    if 'colada-related' not in s:
        block = related_block(rel)
        if block:
            k = s.find('<a onclick="window.scrollTo(0, 0); return false;" role="button" id="quarto-back-to-top">')
            if k == -1:
                k = s.find('</main>')
            if k != -1:
                s = s[:k] + block + s[k:]
    if s != orig:
        open(path, 'w', encoding='utf-8').write(s)
        return True
    return False


if __name__ == '__main__':
    n = sum(process(p) for p in glob.glob(os.path.join(OUT, '**', '*.html'), recursive=True))
    print(f'postrender_lang: updated {n} pages')
