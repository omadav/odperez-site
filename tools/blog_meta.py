"""Quarto pre-render step for the blog: numbered posts and a table of contents.

- Every English post and its Spanish counterpart share a number, shown as "[N] Title".
  Numbers are stored in tools/blog_numbers.json, so they never change; new posts get the
  next number, in order of date (ties broken by the year of the paper discussed, then slug).
- Writes `number: N` into each post's front matter (used to sort listings).
- Writes toc.qmd and es/toc.qmd: posts grouped by topic, oldest first.
- Writes tools/blog_index.json, used by postrender_lang.py for "Posts on similar topics".
- Writes `topic-theme:` (learn / control / world) and `image: thumb.svg` into each post's front matter;
  thumb.svg is the post's first schematic figure, shown in the blog listings.
- Writes assets/_cloud-{en,es}.qmd (word cloud of the terms in tools/cloud_terms.py),
  assets/_rmap-{en,es}.qmd (map of topics) and assets/_timeline-{en,es}.qmd (papers by
  year), included in blog.qmd and toc.qmd.
The script is idempotent.
"""
import glob, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
NUMBERS = os.path.join(HERE, 'blog_numbers.json')
INDEX = os.path.join(HERE, 'blog_index.json')
SKIP_CATS = {'English', 'Español'}


def read_post(path):
    s = open(path, encoding='utf-8').read()
    m = re.match(r'---\n(.*?)\n---\n', s, re.S)
    fm = m.group(1)
    get = lambda k: (re.search(rf'^{k}:\s*"?(.*?)"?\s*$', fm, re.M) or [None, ''])[1]
    cats = re.search(r'^categories:\s*\[(.*?)\]\s*$', fm, re.M)
    banner = re.search(r'lang-switch-banner\}\n[^\n]*\]\(\.\./([^/]+)/index\.html\)', s)
    year = re.search(r'\((\d{4})\)\.\*\*', s)
    return dict(path=path, text=s, fm=fm, slug=os.path.basename(os.path.dirname(path)),
                title=re.sub(r'^\[\d+\]\s*', '', get('title')), date=get('date'), lang=get('lang') or 'en',
                cats=[c.strip() for c in cats.group(1).split(',')] if cats else [],
                other=banner.group(1) if banner else None, year=int(year.group(1)) if year else 0)


def set_field(fm, key, value):
    if value is None:
        return re.sub(rf'^{key}:.*\n?', '', fm, flags=re.M).rstrip('\n')
    if re.search(rf'^{key}:', fm, re.M):
        return re.sub(rf'^{key}:.*$', f'{key}: {value}', fm, flags=re.M)
    return fm + f'\n{key}: {value}'


def write_front_matter(p, number):
    fm = p['fm']
    title = p['title'].replace('"', '\\"')
    fm = re.sub(r'^title:.*$', f'title: "[{number}] {title}"', fm, count=1, flags=re.M)
    fm = set_field(fm, 'number', number)
    # not `theme:`, which Quarto reads as the page's Bootstrap theme
    fm = set_field(fm, 'theme', None)
    fm = set_field(fm, 'topic-theme', p.get('theme'))
    fm = set_field(fm, 'image', 'thumb.svg' if p.get('thumb') else None)
    new = p['text'].replace(p['fm'], fm, 1)
    if new != p['text']:
        open(p['path'], 'w', encoding='utf-8').write(new)


# ---------------------------------------------------------------- topics and themes
# Three themes, drawn as the columns of the research map (left to right).
THEMES = [
    ('learn', 'How we learn', 'Cómo aprendemos', '#2f7d6d'),
    ('control', 'How behavior is controlled', 'Cómo se controla la conducta', '#1f5f8b'),
    ('world', 'Where it matters', 'Dónde importa', '#b4532a'),
]
# SVG attributes use the light palette (styles.css recolours them in dark mode);
# inline HTML styles use CSS variables so they follow the light/dark toggle.
COLOR = {t[0]: t[3] for t in THEMES}
CVAR = {t[0]: f'var(--th-{t[0]})' for t in THEMES}
# Topics shown on the map: English category, theme, Spanish label, short description (en, es).
TOPICS = [
    ('Pavlovian learning', 'learn', 'Aprendizaje pavloviano', 'Cues, contexts and occasion setting', 'Claves, contextos y establecedores de la ocasión'),
    ('Learning theory', 'learn', 'Teoría del aprendizaje', 'Error-correction models and their limits', 'Modelos de corrección del error y sus límites'),
    ('Causal learning', 'learn', 'Aprendizaje causal', 'What we believe our actions cause', 'Lo que creemos que causan nuestras acciones'),
    ('Reinforcement learning', 'learn', 'Aprendizaje por refuerzo', 'Learning values from rewards', 'Aprender valores a partir de recompensas'),
    ('Computational modeling', 'learn', 'Modelamiento computacional', 'Formal models of learning', 'Modelos formales del aprendizaje'),
    ('Actions & Habits', 'control', 'Acciones y hábitos', 'Goal-directed control versus habits', 'Control dirigido a metas versus hábitos'),
    ('Attention', 'control', 'Atención', 'What we look at, and what we ignore', 'Qué miramos y qué ignoramos'),
    ('Theory', 'control', 'Teoría', 'Formal theories of behavioral control', 'Teorías formales del control conductual'),
    ('Neuroscience', 'control', 'Neurociencia', 'Habits and goals in the brain', 'Hábitos y metas en el cerebro'),
    ('Choice modeling', 'world', 'Modelos de elección', 'Discrete choice, utility and heuristics', 'Elección discreta, utilidad y heurísticas'),
    ('Transport', 'world', 'Transporte', 'Habits in travel and mode choice', 'Hábitos en la elección de transporte'),
    ('Gambling', 'world', 'Juego y apuestas', 'Self-exclusion and gambling persistence', 'Autoexclusión y persistencia en el juego'),
    ('Public policy', 'world', 'Políticas públicas', 'Evidence for regulation and design', 'Evidencia para regular y diseñar'),
    ('Mental health', 'world', 'Salud mental', 'Learning processes in anxiety', 'Procesos de aprendizaje en la ansiedad'),
    ('AI & Behavior', 'world', 'IA y comportamiento', 'What AI agents learn to do', 'Lo que aprenden a hacer los agentes de IA'),
]
TOPIC = {t[0]: t for t in TOPICS}
# Spanish names of every English category (for anchors in es/toc.qmd).
CAT_ES = {t[0]: t[2] for t in TOPICS}
CAT_ES.update({'Paper notes': 'Notas de artículos', 'Commentary': 'Comentario', 'Review': 'Revisión',
               'Methods': 'Métodos', 'Decision Making': 'Toma de decisiones'})
CAT_EN = {v: k for k, v in CAT_ES.items()}
BROAD = {'Paper notes', 'Notas de artículos'}


def slugify(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def anchor(cat):
    """Anchor of a topic in toc.qmd; the same in both languages."""
    return 't-' + slugify(CAT_EN.get(cat, cat))


def en_cats(p):
    return [CAT_EN.get(c, c) for c in p['cats'] if c not in SKIP_CATS and c not in BROAD]


def theme_of(cats):
    """Theme of the first category that is on the map."""
    for c in cats:
        if c in TOPIC:
            return TOPIC[c][1]
    return 'control'


def first_svg(text):
    m = re.search(r'<svg\b.*?</svg>', text, re.S)
    return m.group(0) if m else None


# Figures are written with the light palette; styles.css recolours inline SVGs in dark mode.
# Thumbnails are <img> files that CSS can't reach, so each gets a dark twin (thumb-dark.svg).
DARK = {'#fbfaf7': '#111418', '#ffffff': '#181c22', '#1d1f23': '#e6e8eb', '#5d636e': '#a3aab4', '#8a8f98': '#7b838e', '#e4e1da': '#2a3038', '#d6d2c9': '#2a3038', '#1f5f8b': '#6cb0e0', '#174a6d': '#8fc4ea', '#e8f0f6': '#1c2a36', '#2f7d6d': '#5cc0a3', '#b4532a': '#e8915f', '#f4f2ed': '#1d2229', '#eeebe4': '#232932', '#f1efea': '#222831', '#f7f5f0': '#20262e'}


def dark(s):
    return re.sub(r'#[0-9a-fA-F]{6}\b', lambda m: DARK.get(m.group(0).lower(), m.group(0)), s)


def write_if_changed(path, content):
    if not os.path.exists(path) or open(path, encoding='utf-8').read() != content:
        open(path, 'w', encoding='utf-8').write(content)


def esc(s):
    return html.escape(s, quote=True)


# ---------------------------------------------------------------- research map
def research_map(en_posts, lang):
    es = lang == 'es'
    counts = {t[0]: 0 for t in TOPICS}
    pairs = {}
    for p in en_posts:
        cs = [c for c in dict.fromkeys(en_cats(p)) if c in TOPIC]
        for c in cs:
            counts[c] += 1
        for i, a in enumerate(cs):
            for b in cs[i + 1:]:
                if TOPIC[a][1] != TOPIC[b][1]:
                    k = tuple(sorted((a, b), key=lambda c: [t[0] for t in THEMES].index(TOPIC[c][1])))
                    pairs[k] = pairs.get(k, 0) + 1
    W, NW, NH, STEP, TOP = 760, 222, 34, 44, 58
    colx = {t[0]: i * (W - NW) / 2 for i, t in enumerate(THEMES)}
    cols = {t[0]: [x for x in TOPICS if x[1] == t[0] and counts[x[0]]] for t in THEMES}
    tallest = max(len(v) for v in cols.values())
    H = TOP + tallest * STEP + 4
    pos = {}
    for th, items in cols.items():
        y0 = TOP + (tallest - len(items)) * STEP / 2
        for i, t in enumerate(items):
            pos[t[0]] = (colx[th], y0 + i * STEP)
    o = [f'<svg viewBox="0 0 {W} {H:.0f}" role="img" xmlns="http://www.w3.org/2000/svg" '
         'font-family="Inter, Helvetica, Arial, sans-serif" aria-label="'
         + ('Mapa de los temas del blog' if es else 'Map of the topics on this blog') + '">']
    # column headers, joined by arrows
    o.append('<defs><marker id="rm-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
             'orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#8a8f98"/></marker></defs>')
    for i, (th, en_l, es_l, col) in enumerate(THEMES):
        x = colx[th]
        o.append(f'<text x="{x + NW / 2:.1f}" y="18" text-anchor="middle" font-size="11" font-weight="600" '
                 f'letter-spacing=".07em" fill="{col}">{esc((es_l if es else en_l).upper())}</text>')
        o.append(f'<line x1="{x + 20:.1f}" y1="30" x2="{x + NW - 20:.1f}" y2="30" stroke="{col}" stroke-width="2.5" stroke-linecap="round"/>')
        if i < len(THEMES) - 1:
            o.append(f'<line x1="{x + NW + 8:.1f}" y1="30" x2="{colx[THEMES[i + 1][0]] - 8:.1f}" y2="30" '
                     'stroke="#8a8f98" stroke-width="1.2" marker-end="url(#rm-arr)"/>')
    # links: topics that appear together in a post
    o.append('<g class="rm-links" fill="none">')
    for (a, b), n in sorted(pairs.items(), key=lambda kv: kv[1]):
        if a not in pos or b not in pos:
            continue
        (xa, ya), (xb, yb) = pos[a], pos[b]
        x1, y1, x2, y2 = xa + NW, ya + NH / 2, xb, yb + NH / 2
        mx = (x1 + x2) / 2
        w = min(1.4 + 1.5 * (n - 1), 9)
        o.append(f'<path class="rm-link" data-a="{slugify(a)}" data-b="{slugify(b)}" '
                 f'd="M{x1:.1f},{y1:.1f} C{mx:.1f},{y1:.1f} {mx:.1f},{y2:.1f} {x2:.1f},{y2:.1f}" '
                 f'stroke="{COLOR[TOPIC[a][1]]}" stroke-width="{w:.1f}"><title>{n}</title></path>')
    o.append('</g>')
    # nodes
    for name, (x, y) in pos.items():
        _, th, es_l, d_en, d_es = TOPIC[name]
        col, label, desc = COLOR[th], (es_l if es else name), (d_es if es else d_en)
        n = counts[name]
        unit = ('entrada' if n == 1 else 'entradas') if es else ('post' if n == 1 else 'posts')
        o.append(f'<a class="rm-node" data-t="{slugify(name)}" href="toc.html#{anchor(name)}">'
                 f'<title>{esc(label)}: {esc(desc)} ({n} {unit})</title>'
                 f'<rect x="{x:.1f}" y="{y:.1f}" width="{NW}" height="{NH}" rx="17" fill="#ffffff" stroke="{col}" stroke-width="1.3"/>'
                 f'<circle cx="{x + 17:.1f}" cy="{y + NH / 2:.1f}" r="4.5" fill="{col}"/>'
                 f'<text x="{x + 30:.1f}" y="{y + NH / 2 + 4.3:.1f}" font-size="12.5" font-weight="600" fill="#1d1f23">{esc(label)}</text>'
                 f'<text x="{x + NW - 14:.1f}" y="{y + NH / 2 + 4.3:.1f}" text-anchor="end" font-size="12" font-weight="600" fill="{col}">{n}</text>'
                 '</a>')
    o.append('</svg>')
    # small screens: a plain list of the same topics
    lst = ['<div class="rmap-list">']
    for th, en_l, es_l, col in THEMES:
        lst.append(f'<div class="rmap-list-col" style="--tc:{CVAR[th]}"><p class="rmap-list-head">{esc(es_l if es else en_l)}</p>')
        for t in cols[th]:
            lst.append(f'<a href="toc.html#{anchor(t[0])}">{esc(t[2] if es else t[0])} <span>{counts[t[0]]}</span></a>')
        lst.append('</div>')
    lst.append('</div>')
    cap = ('Los temas del blog, desde el aprendizaje básico hasta sus aplicaciones. Las líneas unen temas que aparecen '
           'juntos en una entrada (más gruesas, más entradas). Pasa el cursor sobre un tema para ver sus conexiones o '
           'haz clic para ver sus entradas.') if es else (
           'The topics on this blog, from basic learning to its applications. Lines join topics that appear together '
           'in a post (thicker lines, more posts). Hover over a topic to see its links, or click it to see its posts.')
    script = ('<script>document.querySelectorAll(".rmap svg").forEach(function(s){s.querySelectorAll(".rm-node").forEach(function(n){'
              'var t=n.getAttribute("data-t");n.addEventListener("mouseenter",function(){s.classList.add("rm-focus");n.classList.add("on");'
              's.querySelectorAll(".rm-link").forEach(function(l){var a=l.getAttribute("data-a"),b=l.getAttribute("data-b");'
              'if(a===t||b===t){l.classList.add("on");var m=s.querySelector(\'.rm-node[data-t="\'+(a===t?b:a)+\'"]\');if(m)m.classList.add("on");}});});'
              'n.addEventListener("mouseleave",function(){s.classList.remove("rm-focus");s.querySelectorAll(".on").forEach(function(e){e.classList.remove("on");});});});});</script>')
    return ('```{=html}\n<figure class="rmap">\n' + '\n'.join(o) + '\n' + ''.join(lst) +
            f'\n<figcaption>{esc(cap)}</figcaption>\n</figure>\n{script}\n```\n')


# ---------------------------------------------------------------- timeline of papers
def timeline(posts, lang):
    es = lang == 'es'
    items = sorted([p for p in posts if p['year']], key=lambda p: (p['year'], p['number']))
    if not items:
        return ''
    y0, y1 = min(p['year'] for p in items), max(p['year'] for p in items)
    by_year = {}
    for p in items:
        by_year.setdefault(p['year'], []).append(p)
    W, R, STEP, PAD = 760, 11, 25, 24
    stack = max(len(v) for v in by_year.values())
    H = 14 + stack * STEP + 34
    base = H - 34
    span = max(y1 - y0, 1)
    X = lambda yr: PAD + (yr - y0) * (W - 2 * PAD) / span
    prefix = '../posts/' if es else 'posts/'
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" xmlns="http://www.w3.org/2000/svg" '
         'font-family="Inter, Helvetica, Arial, sans-serif" aria-label="'
         + ('Artículos comentados en el blog, por año' if es else 'Papers discussed on this blog, by year') + '">']
    o.append(f'<line x1="{PAD - 12}" y1="{base + 4}" x2="{W - PAD + 12}" y2="{base + 4}" stroke="#d6d2c9" stroke-width="1"/>')
    every = 1 if span <= 14 else 2
    for yr in range(y0, y1 + 1):
        if (yr - y0) % every == 0 or yr == y1:
            o.append(f'<line x1="{X(yr):.1f}" y1="{base + 4}" x2="{X(yr):.1f}" y2="{base + 9}" stroke="#d6d2c9"/>')
            o.append(f'<text x="{X(yr):.1f}" y="{base + 24}" text-anchor="middle" font-size="11" fill="#8a8f98">{yr}</text>')
    for yr, ps in by_year.items():
        for i, p in enumerate(ps):
            cx, cy = X(yr), base - R - i * STEP
            col = COLOR[p['theme']]
            o.append(f'<a class="tl-dot" href="{prefix}{p["slug"]}/index.html"><title>[{p["number"]}] {esc(p["title"])} ({yr})</title>'
                     f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R}" fill="{col}"/>'
                     f'<text x="{cx:.1f}" y="{cy + 3.6:.1f}" text-anchor="middle" font-size="10" font-weight="600" fill="#ffffff">{p["number"]}</text></a>')
    o.append('</svg>')
    legend = ''.join(f'<span style="--tc:{CVAR[k]}">{esc(e if es else n)}</span>' for k, n, e, c in THEMES)
    cap = ('Cada círculo es un artículo comentado en el blog, ubicado según su año de publicación; el número es el de la '
           'entrada. Haz clic en un círculo para leerla.') if es else (
           'Each circle is a paper discussed on this blog, placed by its year of publication; the number is the post '
           'number. Click a circle to read the post.')
    return ('```{=html}\n<figure class="timeline">\n' + '\n'.join(o) +
            f'\n<div class="viz-legend">{legend}</div>\n<figcaption>{esc(cap)}</figcaption>\n</figure>\n```\n')



# ---------------------------------------------------------------- word cloud
def post_body(text):
    s = re.sub(r'^---\n.*?\n---\n', '', text, flags=re.S)
    s = re.sub(r'```\{=html\}.*?```', '', s, flags=re.S)
    s = re.sub(r'\]\([^)]*\)', ']', s)
    return re.sub(r'https?://\S+', '', s)


def word_cloud(posts, lang):
    """Key terms from tools/cloud_terms.py, sized by how often they appear in the posts."""
    import math, zlib
    from cloud_terms import TERMS
    es = lang == 'es'
    text = '\n'.join(post_body(p['text']) for p in posts)
    words = []
    for en_l, en_re, es_l, es_re, th in TERMS:
        n = len(re.findall(es_re if es else en_re, text, re.I))
        if n:
            words.append((es_l if es else en_l, n, th))
    words.sort(key=lambda w: (-w[1], w[0]))
    top = words[0][1]
    W, H, cx, cy = 760, 440, 380, 220
    placed, out = [], []

    def width(word, fs):
        wide = sum(1 for ch in word if ch.isupper() or ch in 'mwMW')
        return fs * (0.56 * len(word) + 0.12 * wide) + 6

    for i, (word, n, th) in enumerate(words):
        fs = round(12 + 38 * math.sqrt(n / top), 1)
        w, h = width(word, fs), fs * 1.02
        h_ = zlib.crc32(word.encode())
        vertical = i >= 4 and n < top * 0.35 and len(word) <= 12 and h_ % 4 == 0
        bw, bh = (h, w) if vertical else (w, h)
        start = (h_ % 628) / 100
        t = 0
        while t < 700:
            a = start + t
            x = cx + 0.55 * t * 1.9 * math.cos(a)
            y = cy + 0.55 * t * math.sin(a)
            box = (x - bw / 2, y - bh / 2, x + bw / 2, y + bh / 2)
            if box[0] >= 0 and box[2] <= W and box[1] >= 0 and box[3] <= H and all(
                    box[2] + 2 < b[0] or box[0] - 2 > b[2] or box[3] + 1 < b[1] or box[1] - 1 > b[3] for b in placed):
                break
            t += 0.05
        else:
            continue
        placed.append(box)
        rot = f' transform="rotate(-90 {x:.1f} {y:.1f})"' if vertical else ''
        unit = ('menciones' if n != 1 else 'mención') if es else ('mentions' if n != 1 else 'mention')
        weight = 700 if fs >= 34 else 600 if fs >= 20 else 500
        out.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" dominant-baseline="central" '
                   f'font-size="{fs}" font-weight="{weight}" fill="{COLOR[th]}"{rot} style="--d:{i * 35}ms">'
                   f'<title>{esc(word)}: {n} {unit}</title>{esc(word)}</text>')
    x0 = min(b[0] for b in placed) - 4; y0 = min(b[1] for b in placed) - 4
    x1 = max(b[2] for b in placed) + 4; y1 = max(b[3] for b in placed) + 4
    svg = (f'<svg viewBox="{x0:.0f} {y0:.0f} {x1 - x0:.0f} {y1 - y0:.0f}" role="img" xmlns="http://www.w3.org/2000/svg" '
           'font-family="Inter, Helvetica, Arial, sans-serif" letter-spacing="-0.01em" aria-label="'
           + ('Nube de palabras del blog' if es else 'Word cloud of the blog') + '">\n' + '\n'.join(out) + '\n</svg>')
    cap = ('Los términos que más aparecen en las entradas del blog: mientras más grande la palabra, más veces aparece. '
           'Los colores siguen los tres temas del mapa.') if es else (
           'The terms that come up most often in the blog posts: the bigger the word, the more often it appears. '
           'Colours follow the three themes of the map.')
    return f'```{{=html}}\n<figure class="wcloud">\n{svg}\n<figcaption>{esc(cap)}</figcaption>\n</figure>\n```\n'


def toc_page(posts, lang):
    groups = {}
    for p in posts:
        for c in p['cats']:
            if c not in SKIP_CATS:
                groups.setdefault(c, []).append(p)
    if lang == 'en':
        head = ('---\ntitle: "Table of Contents"\nsubtitle: "All blog posts, grouped by topic. '
                'A post can appear under more than one topic."\n---\n\n')
        prefix = 'posts/'
        viz = ('{{< include assets/_rmap-en.qmd >}}\n\n## Papers by year {.unnumbered}\n\n'
               '{{< include assets/_timeline-en.qmd >}}\n\n## Terms that come up most {.unnumbered}\n\n'
               '{{< include assets/_cloud-en.qmd >}}\n\n')
    else:
        head = ('---\ntitle: "Índice"\nsubtitle: "Todas las entradas del blog, agrupadas por tema. '
                'Una entrada puede aparecer en más de un tema."\nlang: es\n---\n\n')
        prefix = '../posts/'
        viz = ('{{< include ../assets/_rmap-es.qmd >}}\n\n## Artículos por año {.unnumbered}\n\n'
               '{{< include ../assets/_timeline-es.qmd >}}\n\n## Los términos más frecuentes {.unnumbered}\n\n'
               '{{< include ../assets/_cloud-es.qmd >}}\n\n')
    out = [head, viz, '## ' + ('Posts by topic' if lang == 'en' else 'Entradas por tema') + ' {.unnumbered}\n\n::: {.blog-toc}\n']
    for cat in sorted(groups, key=lambda c: c.lower()):
        col = CVAR[TOPIC[CAT_EN.get(cat, cat)][1]] if CAT_EN.get(cat, cat) in TOPIC else 'var(--subtle)'
        out.append(f'\n## {cat} {{#{anchor(cat)} style="--tc:{col}"}}\n\n')
        for p in sorted(groups[cat], key=lambda p: p['number']):
            out.append(f"- [\\[{p['number']}\\] {p['title']}]({prefix}{p['slug']}/index.html)\n")
    out.append(':::\n')
    return ''.join(out)


def main():
    posts = [read_post(f) for f in sorted(glob.glob(os.path.join(ROOT, 'posts', '*', 'index.qmd')))]
    by_slug = {p['slug']: p for p in posts}
    numbers = json.load(open(NUMBERS)) if os.path.exists(NUMBERS) else {}
    # The key of a pair is its English slug (or the post's own slug if it has no English version).
    def key(p):
        if p['lang'] == 'en' or not p['other'] or p['other'] not in by_slug:
            return p['slug']
        return p['other']
    keys = {}
    for p in posts:
        keys.setdefault(key(p), []).append(p)
    new = [k for k in keys if k not in numbers]
    new.sort(key=lambda k: (min(p['date'] for p in keys[k]), max(p['year'] for p in keys[k]), k))
    nxt = max(numbers.values(), default=0) + 1
    for k in new:
        numbers[k] = nxt
        nxt += 1
    json.dump(dict(sorted(numbers.items(), key=lambda kv: kv[1])), open(NUMBERS, 'w'), indent=1)

    index = []
    for k, group in keys.items():
        theme = theme_of(en_cats(group[0]))
        for p in group:
            p['number'] = numbers[k]
            p['theme'] = theme
            svg = first_svg(p['text'])
            p['thumb'] = bool(svg)
            if svg:
                svg = svg.replace('Inter, Helvetica', 'IBM Plex Sans, Helvetica')
                d = os.path.dirname(p['path'])
                write_if_changed(os.path.join(d, 'thumb.svg'), svg + '\n')
                write_if_changed(os.path.join(d, 'thumb-dark.svg'), dark(svg) + '\n')
            write_front_matter(p, p['number'])
            index.append(dict(slug=p['slug'], lang=p['lang'], number=p['number'], title=p['title'],
                              cats=[c for c in p['cats'] if c not in SKIP_CATS]))
    json.dump(sorted(index, key=lambda d: (d['lang'], d['number'])), open(INDEX, 'w'), indent=1, ensure_ascii=False)
    for lang, path in (('en', 'toc.qmd'), ('es', os.path.join('es', 'toc.qmd'))):
        page = toc_page([p for p in posts if p['lang'] == lang], lang)
        target = os.path.join(ROOT, path)
        if not os.path.exists(target) or open(target, encoding='utf-8').read() != page:
            open(target, 'w', encoding='utf-8').write(page)
    en_posts = [p for p in posts if p['lang'] == 'en']
    for lang in ('en', 'es'):
        write_if_changed(os.path.join(ROOT, 'assets', f'_rmap-{lang}.qmd'), research_map(en_posts, lang))
        write_if_changed(os.path.join(ROOT, 'assets', f'_cloud-{lang}.qmd'),
                         word_cloud([p for p in posts if p['lang'] == lang], lang))
        write_if_changed(os.path.join(ROOT, 'assets', f'_timeline-{lang}.qmd'),
                         timeline([p for p in posts if p['lang'] == lang], lang))
    print(f'blog_meta: {len(keys)} numbered posts ({len(new)} new)')


if __name__ == '__main__':
    main()
