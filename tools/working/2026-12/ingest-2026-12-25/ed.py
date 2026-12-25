import pathlib, re, sys
ROOT = pathlib.Path('/home/user/investment-wiki/wiki')
TODAY = '2026-12-25'
_buf = {}; errs = []
SA = '[[nischa-financial-literacy-54-minutes|Shah Apr 2025]]'
SO = '[[nischa-how-to-invest-for-beginners|Shah Oct 2026]]'
YJ = '[[yang-stock-market-for-beginners|Yang Jan 2025]]'
SAt = SA.replace('|', '\\|'); SOt = SO.replace('|', '\\|'); YJt = YJ.replace('|', '\\|')
def get(rel):
    if rel not in _buf: _buf[rel] = (ROOT/rel).read_text()
    return _buf[rel]
def sub(rel, old, new):
    t = get(rel)
    if t.count(old) != 1: errs.append(f'{rel}: {t.count(old)} matches for: {old[:70]!r}'); return
    _buf[rel] = t.replace(old, new)
def after(rel, anchor, new):
    """insert new text (own lines) after the single line that starts with anchor"""
    t = get(rel); lines = t.split('\n'); hits = [i for i,l in enumerate(lines) if l.startswith(anchor)]
    if len(hits) != 1: errs.append(f'{rel}: {len(hits)} lines start with: {anchor[:70]!r}'); return
    lines[hits[0]+1:hits[0]+1] = new.split('\n'); _buf[rel] = '\n'.join(lines)
def before(rel, anchor, new):
    t = get(rel); lines = t.split('\n'); hits = [i for i,l in enumerate(lines) if l.startswith(anchor)]
    if len(hits) != 1: errs.append(f'{rel}: {len(hits)} lines start with: {anchor[:70]!r}'); return
    lines[hits[0]:hits[0]] = new.split('\n'); _buf[rel] = '\n'.join(lines)
def finish():
    if errs:
        print('ERRORS, nothing written:'); [print('  ', e) for e in errs]; sys.exit(1)
    for rel, t in _buf.items():
        t = re.sub(r'^updated: .*$', f'updated: {TODAY}', t, count=1, flags=re.M)
        (ROOT/rel).write_text(t)
    print('written:', ', '.join(sorted(_buf)))
def append_line(rel, anchor, text):
    """append text to the end of the single line that starts with anchor"""
    t = get(rel); lines = t.split('\n'); hits = [i for i,l in enumerate(lines) if l.startswith(anchor)]
    if len(hits) != 1: errs.append(f'{rel}: {len(hits)} lines start with: {anchor[:70]!r}'); return
    lines[hits[0]] = lines[hits[0]].rstrip() + ' ' + text; _buf[rel] = '\n'.join(lines)
