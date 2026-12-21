"""Generate bilingual "paper note" blog posts from tools/notes_data/*.py.

Each data module defines NOTES, a list of dicts (see notes_data/batch1.py for the
fields). For every note this writes posts/<slug_en>/index.qmd and
posts/<slug_es>/index.qmd, adds a "Why it matters" button to the matching entry in
publications.qmd, and records the EN->ES link in tools/notes_index.json (used by
make_es.py). Run from website/:

    python3 tools/notes.py && python3 tools/make_es.py && quarto render
"""
import glob, html, importlib.util, json, os, re, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

LABELS = {
    'en': dict(lang='en', why='Why it matters', cats=['English', 'Paper notes'],
               banner='También disponible en español', schematic='Schematic, not data.',
               read='Read the paper', preprint='Free preprint'),
    'es': dict(lang='es', why='Por qué importa', cats=['Español', 'Notas de artículos'],
               banner='Also available in English', schematic='Esquema, no son datos.',
               read='Leer el artículo', preprint='Preprint de acceso libre'),
}

ACCENT, WARM, TEXT, MUTED, LINE = '#1f5f8b', '#b4532a', '#1d1f23', '#5d636e', '#e4e1da'


def esc(s):
    return html.escape(s, quote=False)


def diagram(panels, caption, lang):
    """Row of 2-4 panels joined by arrows. Each panel: k (kicker), t (title), l (body text).
    A panel with 'hl': True gets an accent border; 'tone': 'warm' colours its kicker."""
    n = len(panels)
    W, gap = 760, 22
    pw = (W - gap * (n - 1)) / n
    chars_t = int(pw / 7.9)
    chars_b = int(pw / 6.8)
    wrapped = []
    for p in panels:
        t = textwrap.wrap(p['t'], chars_t)
        b = textwrap.wrap(p['l'], chars_b)
        wrapped.append((t, b))
    H = max(70 + 17 * len(t) + 8 + 16 * len(b) for t, b in wrapped) + 16
    out = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{esc(caption)}" '
           'xmlns="http://www.w3.org/2000/svg" font-family="Inter, Helvetica, Arial, sans-serif">',
           '<defs><marker id="nt-arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
           f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{MUTED}"/></marker></defs>']
    for i, (p, (t, b)) in enumerate(zip(panels, wrapped)):
        x = i * (pw + gap)
        stroke = ACCENT if p.get('hl') else LINE
        kc = WARM if p.get('tone') == 'warm' else ACCENT
        out.append(f'<rect x="{x + 2:.1f}" y="2" width="{pw - 4:.1f}" height="{H - 4}" rx="6" fill="#ffffff" stroke="{stroke}"/>')
        out.append(f'<text x="{x + 16:.1f}" y="28" font-size="11.5" font-weight="600" letter-spacing=".05em" fill="{kc}">{esc(p["k"].upper())}</text>')
        y = 54
        for line in t:
            out.append(f'<text x="{x + 16:.1f}" y="{y}" font-size="13" font-weight="600" fill="{TEXT}">{esc(line)}</text>')
            y += 17
        y += 8
        for line in b:
            out.append(f'<text x="{x + 16:.1f}" y="{y}" font-size="11.5" fill="{MUTED}">{esc(line)}</text>')
            y += 16
        if i < n - 1:
            ax = x + pw - 1
            out.append(f'<line x1="{ax:.1f}" y1="{H / 2:.1f}" x2="{ax + gap - 2:.1f}" y2="{H / 2:.1f}" '
                       f'stroke="{MUTED}" stroke-width="1.2" marker-end="url(#nt-arr)"/>')
    out.append('</svg>')
    return ('```{=html}\n<figure class="paper-figure">\n' + '\n'.join(out) +
            f'\n<figcaption>{esc(caption)}</figcaption>\n</figure>\n```')


def post(note, lang):
    L = LABELS[lang]
    other = 'es' if lang == 'en' else 'en'
    d = note[lang]
    cats = L['cats'] + d.get('cats', [])
    links = [f"[doi.org/{note['doi']}](https://doi.org/{note['doi']})"] if note.get('doi') else []
    if note.get('preprint'):
        links.append(f"[{L['preprint']}]({note['preprint']})")
    if note.get('url') and not note.get('doi'):
        links.append(f"[{L['read']}]({note['url']})")
    ref = f"**{note['authors']} ({note['year']}).** {note['title']}{'' if note['title'][-1] in '?!.' else '.'} *{note.get('venue_' + lang, note['venue'])}*." + (
        ' ' + ' · '.join(links) if links else '')
    parts = [
        '---',
        f'title: {json.dumps(d["title"], ensure_ascii=False)}',
        f'description: {json.dumps(d["desc"], ensure_ascii=False)}',
        'author: "Omar David Pérez"',
        f'date: "{note.get("date", "2026-12-11")}"',
        'categories: [' + ', '.join(cats) + ']',
        f'lang: {lang}',
        '---', '',
        '::: {.lang-switch-banner}',
        f"{L['banner']}: [{note[other]['title']}](../{note['slug_' + other]}/index.html)",
        ':::', '',
        '::: {.paper-ref}', ref, ':::', '',
        '::: {.blog-post-body}', '',
        '::: {.significance}', f"**{L['why']}.** {d['sig']}", ':::', '',
    ]
    for head, body in d['sections']:
        if head == '@diagram':
            parts += [diagram(note['diagram'][lang], d['caption'], lang), '']
            continue
        parts += [f'## {head}', '', body.strip(), '']
    parts += [':::', '']
    return '\n'.join(parts)


# Notes written by hand (not generated), whose buttons are rebuilt with the rest.
HAND_NOTES = [
    ('Distributed activity in the human posterior putamen distinguishes goal-directed from habitual control',
     'posts/2026-12-paper-putamen-habits/index.html'),
    ('Value control of punishment', 'posts/2026-12-paper-value-control-of-punishment/index.html'),
    ('A theory of actions and habits: The interaction of rate correlation and contiguity systems in free-operant behavior',
     'posts/2026-12-paper-theory-actions-habits/index.html'),
]


def add_button(pubs, title_html, en_url):
    """Insert the note button into every entry with this exact title, without crossing into the next entry."""
    btn = f'<a class="pub-btn pub-note-btn" href="{en_url}">Why it matters</a>'
    pat = re.compile(r'(pub-title">' + re.escape(title_html) + r'</div>(?:(?!<div class="pub-item).)*?<div class="pub-actions">)', re.S)
    pubs, k = pat.subn(lambda mm: mm.group(1) + btn, pubs)
    if k == 0:
        print('WARNING: no publications entry matched', title_html[:60])
    return pubs


def main():
    notes = []
    for f in sorted(glob.glob(os.path.join(HERE, 'notes_data', '*.py'))):
        spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        notes += m.NOTES
    index_path = os.path.join(HERE, 'notes_index.json')
    index = json.load(open(index_path)) if os.path.exists(index_path) else {}
    pubs_path = os.path.join(ROOT, 'publications.qmd')
    pubs = open(pubs_path).read()
    # Rebuild every note button from scratch, so reruns never duplicate or misplace them.
    pubs = re.sub(r'<a class="pub-btn pub-note-btn" href="[^"]*">Why it matters</a>', '', pubs)
    for title_html, en_url in HAND_NOTES:
        pubs = add_button(pubs, title_html, en_url)
    for note in notes:
        for lang in ('en', 'es'):
            slug = note['slug_' + lang]
            os.makedirs(os.path.join(ROOT, 'posts', slug), exist_ok=True)
            open(os.path.join(ROOT, 'posts', slug, 'index.qmd'), 'w').write(post(note, lang))
        en_url = f"posts/{note['slug_en']}/index.html"
        index[en_url] = f"../posts/{note['slug_es']}/index.html"
        # add the button to every publications.qmd entry whose title matches
        title_html = note['match']
        pubs = add_button(pubs, title_html, en_url)
    open(pubs_path, 'w').write(pubs)
    json.dump(index, open(index_path, 'w'), indent=1, ensure_ascii=False)
    print(f'{len(notes)} notes written')


if __name__ == '__main__':
    main()
