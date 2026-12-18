# -*- coding: utf-8 -*-
"""PO ファイルの読み書き（外のライブラリなし）。export.py・import.py・check.py が使う。
公開用のリポジトリにも tools/po.py として写す＝英語の注だけにする。

Minimal PO reader/writer (no dependencies). Used by export.py, import.py and check.py.
"""
import re

def _esc(s):
    return s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n').replace('\t', '\\t')

def _unesc(s):
    out, i = [], 0
    while i < len(s):
        c = s[i]
        if c == '\\' and i + 1 < len(s):
            n = s[i + 1]
            out.append({'n': '\n', 't': '\t', '"': '"', '\\': '\\'}.get(n, n)); i += 2
        else:
            out.append(c); i += 1
    return ''.join(out)

def write(path, entries, header):
    """entries: list of dict(ctxt?, id, str, comments=[...], flags=[...])"""
    lines = []
    for h in header:
        lines.append('# ' + h if h else '#')
    lines += ['msgid ""', 'msgstr ""', '"Content-Type: text/plain; charset=UTF-8\\n"', '']
    for e in entries:
        for c in e.get('comments', []):
            lines.append('#. ' + c)
        if e.get('flags'):
            lines.append('#, ' + ', '.join(e['flags']))
        if e.get('ctxt'):
            lines.append('msgctxt "%s"' % _esc(e['ctxt']))
        lines.append('msgid "%s"' % _esc(e['id']))
        lines.append('msgstr "%s"' % _esc(e.get('str', '')))
        lines.append('')
    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))

def read(path):
    """Returns a list of dict(ctxt, id, str, comments, flags, line). The header entry (msgid "") is skipped."""
    entries, cur, field = [], None, None
    def flush():
        if cur is not None and cur.get('id', '') != '':
            entries.append(cur)
    with open(path, encoding='utf-8') as f:
        for n, raw in enumerate(f, 1):
            line = raw.rstrip('\n')
            if not line.strip():
                flush(); cur, field = None, None; continue
            if cur is None:
                cur = {'ctxt': None, 'id': '', 'str': '', 'comments': [], 'flags': [], 'line': n}
            if line.startswith('#.'):
                cur['comments'].append(line[2:].strip())
            elif line.startswith('#,'):
                cur['flags'] += [x.strip() for x in line[2:].split(',')]
            elif line.startswith('#'):
                pass
            else:
                m = re.match(r'(msgctxt|msgid|msgstr)\s+"(.*)"\s*$', line)
                if m:
                    field = {'msgctxt': 'ctxt', 'msgid': 'id', 'msgstr': 'str'}[m.group(1)]
                    cur[field] = _unesc(m.group(2))
                else:
                    m = re.match(r'"(.*)"\s*$', line)
                    if m and field:
                        cur[field] = (cur[field] or '') + _unesc(m.group(1))
                    else:
                        raise ValueError('%s:%d: cannot read this line: %s' % (path, n, line))
    flush()
    return entries
