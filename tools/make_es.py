"""Regenerate the Spanish copies of the hand-maintained English pages.

Run from the website/ folder after editing publications.qmd or media.qmd:
    python3 tools/make_es.py && quarto render
The other Spanish pages (es/index.qmd, es/research.qmd, ...) are written by hand.
"""
import re

NOTES = {  # English note -> Spanish note
    'posts/2026-12-paper-putamen-habits/index.html': '../posts/2026-12-nota-putamen-habitos/index.html',
    'posts/2026-12-paper-value-control-of-punishment/index.html': '../posts/2026-12-nota-control-por-valor-del-castigo/index.html',
    'posts/2026-12-paper-theory-actions-habits/index.html': '../posts/2026-12-nota-teoria-acciones-habitos/index.html',
}

def sub_all(s, pairs):
    for a, b in pairs:
        if a not in s:
            raise SystemExit(f'make_es.py: text not found, update the script: {a[:70]!r}')
        s = s.replace(a, b)
    return s

# ---------------- publications ----------------
s = open('publications.qmd').read()
for en, es in NOTES.items():
    s = s.replace(f'href="{en}">Why it matters<', f'href="{es}">Por qué importa<')
s = sub_all(s, [
    ('title: "Publications"', 'title: "Publicaciones"'),
    ('subtitle: "Peer-reviewed journal articles, working papers, preprints, and book chapters (* denotes shared first authorship)."',
     'subtitle: "Artículos en revistas con revisión de pares, documentos de trabajo, preprints y capítulos de libro (* indica primera autoría compartida)."'),
    ('toc: false\n', 'toc: false\nlang: es\n'),
    ('>All (', '>Todas ('),
    ('>Journal Articles (', '>Artículos en revistas ('),
    ('>Working Papers &amp; Preprints (', '>Documentos de trabajo y preprints ('),
    ('>Chapters &amp; Commentary (', '>Capítulos y comentarios ('),
    ('placeholder="Filter by title, author, journal, year..."', 'placeholder="Filtrar por título, autor, revista, año..."'),
    ('aria-label="Search publications"', 'aria-label="Buscar publicaciones"'),
    ('aria-label="Filter publications"', 'aria-label="Filtrar publicaciones"'),
    ('<h2>Selected publications</h2>', '<h2>Publicaciones destacadas</h2>'),
    ('Key papers, each with a short note explaining why it matters.', 'Artículos clave, cada uno con una nota breve que explica por qué importa.'),
    ('<h2 class="pub-full-list">Full list</h2>', '<h2 class="pub-full-list">Lista completa</h2>'),
    ('<h2>Peer-Reviewed Journal Articles</h2>', '<h2>Artículos en revistas con revisión de pares</h2>'),
    ('<h2>Working Papers & Preprints</h2>', '<h2>Documentos de trabajo y preprints</h2>'),
    ('<h2>Book Chapters & Invited Commentary</h2>', '<h2>Capítulos de libro y comentarios invitados</h2>'),
])
s = s.replace('<div class="pub-venue">Working Paper</div>', '<div class="pub-venue">Documento de trabajo</div>')
open('es/publications.qmd', 'w').write(s)

# ---------------- media ----------------
s = open('media.qmd').read()
s = sub_all(s, [
    ('title: "Media, Outreach & Talks"', 'title: "Medios, divulgación y charlas"'),
    ('subtitle: "Public writing, radio and television interviews, and selected conference presentations on behavioral science, habits, and decision making."',
     'subtitle: "Columnas, entrevistas en radio y televisión, y presentaciones en congresos sobre ciencias del comportamiento, hábitos y toma de decisiones."\nlang: es'),
    ('## Radio, Television & Podcast Interviews', '## Entrevistas en radio, televisión y podcasts'),
    ('## Selected Columns & Press Articles', '## Columnas y artículos de prensa'),
    ('## Selected Conference Presentations', '## Presentaciones en congresos'),
])
months = {'Jan': 'ene', 'Feb': 'feb', 'Mar': 'mar', 'Apr': 'abr', 'May': 'may', 'Jun': 'jun',
          'Jul': 'jul', 'Aug': 'ago', 'Sep': 'sep', 'Oct': 'oct', 'Nov': 'nov', 'Dec': 'dic'}
s = re.sub(r'\[(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) (\d{4})\]\{\.media-date\}',
           lambda m: f'[{months[m.group(1)]} {m.group(2)}]{{.media-date}}', s)
s = s.replace('(with ', '(con ').replace(' & B. ', ' y B. ').replace(' & S. ', ' y S. ')
open('es/media.qmd', 'w').write(s)
print('es/publications.qmd and es/media.qmd regenerated')
