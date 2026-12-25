"""Helpers for writing a batch of changes into wiki pages (research stretch of 25 December 2026).

A batch script imports these, queues its changes and calls finish(). Nothing is
written unless every change found its place. Paths are relative to wiki/.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path('/home/user/investment-wiki/wiki')
TODAY = '2026-12-25'
_buf = {}
_new = {}
errs = []


def L(slug, name):
    return f'[[{slug}|{name}]]'


def T(slug, name):
    """The same link for use inside a table cell."""
    return f'[[{slug}\\|{name}]]'


def get(rel):
    if rel not in _buf:
        _buf[rel] = (ROOT / rel).read_text()
    return _buf[rel]


def _section(lines, heading):
    """Index range (start, end) of the section whose heading text is `heading`."""
    hits = [i for i, l in enumerate(lines) if re.match(r'^#{2,3} ' + re.escape(heading) + r'\s*$', l)]
    if len(hits) != 1:
        return None
    i = hits[0]
    level = len(lines[i]) - len(lines[i].lstrip('#'))
    j = i + 1
    while j < len(lines):
        m = re.match(r'^(#{2,6}) ', lines[j])
        if m and len(m.group(1)) <= level:
            break
        j += 1
    return i, j


def add(rel, heading, text, stop_at_sub=True):
    """Append text as its own block at the end of the section `heading`.

    For a level-2 section that has level-3 subsections, the text goes before
    the first subsection unless stop_at_sub is False.
    """
    lines = get(rel).split('\n')
    r = _section(lines, heading)
    if r is None:
        errs.append(f'{rel}: no single section {heading!r}')
        return
    i, j = r
    if stop_at_sub and lines[i].startswith('## '):
        for k in range(i + 1, j):
            if lines[k].startswith('### '):
                j = k
                break
    while j > i + 1 and lines[j - 1].strip() == '':
        j -= 1
    block = text.split('\n')
    prev = lines[j - 1]
    joiner = [] if (prev.startswith(('- ', '|', '>')) and block[0][:1] == prev[:1] and block[0].startswith(('- ', '|', '>'))) else ['']
    lines[j:j] = joiner + block
    _buf[rel] = '\n'.join(lines)


def add_sub(rel, parent, heading, text):
    """Add a new level-3 subsection at the end of the level-2 section `parent`."""
    lines = get(rel).split('\n')
    r = _section(lines, parent)
    if r is None:
        errs.append(f'{rel}: no single section {parent!r}')
        return
    i, j = r
    while j > i + 1 and lines[j - 1].strip() == '':
        j -= 1
    lines[j:j] = ['', f'### {heading}', ''] + text.split('\n')
    _buf[rel] = '\n'.join(lines)


def add_section_before(rel, before_heading, heading, text):
    """Add a new level-2 section before the level-2 section `before_heading`."""
    lines = get(rel).split('\n')
    hits = [i for i, l in enumerate(lines) if l.rstrip() == f'## {before_heading}']
    if len(hits) != 1:
        errs.append(f'{rel}: no single section {before_heading!r}')
        return
    lines[hits[0]:hits[0]] = [f'## {heading}', ''] + text.split('\n') + ['']
    _buf[rel] = '\n'.join(lines)


def sub(rel, old, new):
    t = get(rel)
    if t.count(old) != 1:
        errs.append(f'{rel}: {t.count(old)} matches for: {old[:70]!r}')
        return
    _buf[rel] = t.replace(old, new)


def _line(rel, anchor):
    lines = get(rel).split('\n')
    hits = [i for i, l in enumerate(lines) if l.startswith(anchor)]
    if len(hits) != 1:
        errs.append(f'{rel}: {len(hits)} lines start with: {anchor[:70]!r}')
        return None, lines
    return hits[0], lines


def after(rel, anchor, new):
    i, lines = _line(rel, anchor)
    if i is None:
        return
    lines[i + 1:i + 1] = new.split('\n')
    _buf[rel] = '\n'.join(lines)


def before(rel, anchor, new):
    i, lines = _line(rel, anchor)
    if i is None:
        return
    lines[i:i] = new.split('\n')
    _buf[rel] = '\n'.join(lines)


def append_line(rel, anchor, text):
    i, lines = _line(rel, anchor)
    if i is None:
        return
    lines[i] = lines[i].rstrip() + ' ' + text
    _buf[rel] = '\n'.join(lines)


def newpage(rel, content):
    if (ROOT / rel).exists():
        errs.append(f'{rel}: already exists')
        return
    _new[rel] = content


def drive(slug, file_id):
    """Put a Drive file id on a source page that has none yet."""
    rel = f'sources/{slug}.md'
    if not (ROOT / rel).exists():
        errs.append(f'{rel}: missing')
        return
    t = get(rel)
    if not re.search(r'^drive_id:\s*$', t, flags=re.M):
        if re.search(r'^drive_id:\s*\S', t, flags=re.M):
            return
        errs.append(f'{rel}: no empty drive_id line')
        return
    _buf[rel] = re.sub(r'^drive_id:\s*$', f'drive_id: {file_id}', t, count=1, flags=re.M)


def finish():
    if errs:
        print('ERRORS, nothing written:')
        for e in errs:
            print('  ', e)
        sys.exit(1)
    for rel, t in _buf.items():
        t = re.sub(r'^updated: .*$', f'updated: {TODAY}', t, count=1, flags=re.M)
        (ROOT / rel).write_text(t)
    for rel, t in _new.items():
        (ROOT / rel).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / rel).write_text(t)
    print('written:', ', '.join(sorted(_buf)))
    if _new:
        print('new:', ', '.join(sorted(_new)))
