# -*- coding: utf-8 -*-
"""
Check translation files before they are merged.

  python3 tools/check.py                  check every translated entry
  python3 tools/check.py --base origin/main   check only entries changed since that git ref (used on pull requests)

Errors (the pull request cannot be merged until they are fixed):
  - an HTML tag or a placeholder such as {x} in the English text is missing from the translation,
    or the translation adds one (aria-label, title and alt may be translated)
Warnings (shown to the reviewer, not blocking):
  - entities such as &nbsp; differ (often fine: a language may need more or fewer no-break spaces)
  - a number in the English text does not appear in the translation
  - the translation is much longer than the English text (it may not fit on a phone screen)
  - a glossary term is in the English text but the glossary translation is not in the translation
  - the entry is not translated yet

(日本語の注：公開用のリポジトリの tools/check.py に写すので英語で書いた。まとめ役の手元では
 /usr/bin/python3 scripts/l10n-public/check.py --dir <切り出した所> で回す)
"""
import argparse, csv, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import po

LANGS = ('es', 'fr', 'ar')
TAG = re.compile(r'<(/?)([a-zA-Z0-9]+)([^>]*)>')
ENT = re.compile(r'&[a-zA-Z]+;|&#\d+;')
PH = re.compile(r'\{[a-zA-Z0-9_]+\}')
NUM = re.compile(r'\d+(?:[.,]\d+)?')
SOFT = {'wbr', 'br'}   # soft line breaks: the count may differ between languages

ATTR = re.compile(r'([a-zA-Z-]+)\s*=\s*("[^"]*"|\'[^\']*\'|\S+)')
READ = {'aria-label', 'title', 'alt'}   # text for readers: may be translated, so only the name is compared

def tags(s):
    out = []
    for m in TAG.finditer(s):
        if m.group(2).lower() in SOFT:
            continue
        attrs = sorted(k.lower() if k.lower() in READ else '%s=%s' % (k.lower(), v) for k, v in ATTR.findall(m.group(3)))
        out.append((m.group(1) + m.group(2).lower() + ' ' + ' '.join(attrs)).strip())
    return sorted(out)

def nums(s):
    s = TAG.sub(' ', s)
    return {n.replace(',', '.') for n in NUM.findall(s)}

def load_glossary(root):
    p = os.path.join(root, 'glossary.csv')
    if not os.path.exists(p):
        return []
    with open(p, encoding='utf-8') as f:
        return [r for r in csv.DictReader(f) if r.get('en')]

def base_entries(ref, path, root):
    rel = os.path.relpath(path, root)
    try:
        txt = subprocess.run(['git', 'show', '%s:%s' % (ref, rel)], cwd=root, capture_output=True, text=True, check=True).stdout
    except subprocess.CalledProcessError:
        return {}
    tmp = path + '.base.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        f.write(txt)
    try:
        return {(e['ctxt'], e['id']): e['str'] for e in po.read(tmp)}
    finally:
        os.remove(tmp)

def check_entry(e, lang, gloss):
    src, tr = e['id'], e['str']
    errs, warns = [], []
    if not tr:
        return errs, ['not translated yet']
    a, b = tags(src), tags(tr)
    if a != b:
        miss = [t for t in a if a.count(t) > b.count(t)]
        extra = [t for t in b if b.count(t) > a.count(t)]
        errs.append('HTML tags differ (missing: %s / added: %s)' % (', '.join(sorted(set(miss))) or '-', ', '.join(sorted(set(extra))) or '-'))
    if sorted(ENT.findall(src)) != sorted(ENT.findall(tr)):
        warns.append('entities differ (English: %s / translation: %s)' % (' '.join(ENT.findall(src)) or '-', ' '.join(ENT.findall(tr)) or '-'))
    if sorted(PH.findall(src)) != sorted(PH.findall(tr)):
        errs.append('placeholders differ (English: %s / translation: %s)' % (' '.join(PH.findall(src)) or '-', ' '.join(PH.findall(tr)) or '-'))
    lost = nums(src) - nums(tr)
    if lost:
        warns.append('numbers not found in the translation: ' + ', '.join(sorted(lost)))
    plain_s, plain_t = TAG.sub('', src), TAG.sub('', tr)
    if len(plain_s) >= 6 and len(plain_t) > len(plain_s) * 2.2:
        warns.append('much longer than the English text (%d → %d characters)' % (len(plain_s), len(plain_t)))
    low_s, low_t = plain_s.lower(), plain_t.lower()
    for g in gloss:
        want = (g.get(lang) or '').strip()
        if not want:
            continue
        if re.search(r'\b' + re.escape(g['en'].lower()) + r'\b', low_s) and want.lower() not in low_t:
            warns.append('glossary: “%s” is usually “%s”' % (g['en'], want))
    return errs, warns

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dir', default=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    ap.add_argument('--base', help='check only entries changed since this git ref')
    ap.add_argument('--quiet', action='store_true', help='print errors only')
    a = ap.parse_args()
    root = os.path.abspath(a.dir)
    gloss = load_glossary(root)
    n_err = n_warn = n_seen = 0
    for area in ('site', 'app'):
        for lang in LANGS:
            path = os.path.join(root, area, lang + '.po')
            if not os.path.exists(path):
                continue
            base = base_entries(a.base, path, root) if a.base else None
            for e in po.read(path):
                if base is not None and base.get((e['ctxt'], e['id'])) == e['str']:
                    continue
                n_seen += 1
                errs, warns = check_entry(e, lang, gloss)
                if base is None:
                    warns = [w for w in warns if w != 'not translated yet']
                for m in errs:
                    n_err += 1
                    print('ERROR   %s/%s.po:%d  %s\n        %s' % (area, lang, e['line'], m, e['id'][:120]))
                for m in warns:
                    n_warn += 1
                    if not a.quiet:
                        print('warning %s/%s.po:%d  %s\n        %s' % (area, lang, e['line'], m, e['id'][:120]))
    print('\nchecked %d entries: %d errors, %d warnings' % (n_seen, n_err, n_warn))
    sys.exit(1 if n_err else 0)

if __name__ == '__main__':
    main()
