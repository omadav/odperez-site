"""Quarto pre-render step for the blog: numbered posts and a table of contents.

- Every English post and its Spanish counterpart share a number, shown as "[N] Title".
  Numbers are stored in tools/blog_numbers.json, so they never change; new posts get the
  next number, in order of date (ties broken by the year of the paper discussed, then slug).
- Writes `number: N` into each post's front matter (used to sort listings).
- Writes toc.qmd and es/toc.qmd: posts grouped by topic, oldest first.
- Writes tools/blog_index.json, used by postrender_lang.py for "Posts on similar topics".
The script is idempotent.
"""
import glob, json, os, re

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


def write_front_matter(p, number):
    fm = p['fm']
    title = p['title'].replace('"', '\\"')
    fm = re.sub(r'^title:.*$', f'title: "[{number}] {title}"', fm, count=1, flags=re.M)
    if re.search(r'^number:', fm, re.M):
        fm = re.sub(r'^number:.*$', f'number: {number}', fm, flags=re.M)
    else:
        fm += f'\nnumber: {number}'
    new = p['text'].replace(p['fm'], fm, 1)
    if new != p['text']:
        open(p['path'], 'w', encoding='utf-8').write(new)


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
    else:
        head = ('---\ntitle: "Índice"\nsubtitle: "Todas las entradas del blog, agrupadas por tema. '
                'Una entrada puede aparecer en más de un tema."\nlang: es\n---\n\n')
        prefix = '../posts/'
    out = [head, '::: {.blog-toc}\n']
    for cat in sorted(groups, key=lambda c: c.lower()):
        out.append(f'\n## {cat}\n\n')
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
        for p in group:
            p['number'] = numbers[k]
            write_front_matter(p, p['number'])
            index.append(dict(slug=p['slug'], lang=p['lang'], number=p['number'], title=p['title'],
                              cats=[c for c in p['cats'] if c not in SKIP_CATS]))
    json.dump(sorted(index, key=lambda d: (d['lang'], d['number'])), open(INDEX, 'w'), indent=1, ensure_ascii=False)
    for lang, path in (('en', 'toc.qmd'), ('es', os.path.join('es', 'toc.qmd'))):
        page = toc_page([p for p in posts if p['lang'] == lang], lang)
        target = os.path.join(ROOT, path)
        if not os.path.exists(target) or open(target, encoding='utf-8').read() != page:
            open(target, 'w', encoding='utf-8').write(page)
    print(f'blog_meta: {len(keys)} numbered posts ({len(new)} new)')


if __name__ == '__main__':
    main()
