"""Tiny, safe Markdown renderer for the CMS-edited guide content.

Supported (all that the guides use):
  paragraphs, **bold**, *italic*, [links](url), ### sub-headings,
  - bullet lists, 1. numbered lists (rendered as the site's numbered steps),
  > notes (rendered as the highlighted note box), and | pipe | tables |.
Raw HTML is never passed through: everything is escaped, so a CMS editor cannot inject scripts.
from_html() converts the earlier hand-written HTML into this Markdown (used once, for the migration).
"""
import html, re
from html.parser import HTMLParser

_ESC = '\\`*_{}[]()#+-.!|<>'
_PH = {c: chr(0xE000 + i) for i, c in enumerate(_ESC)}
_UN = {v: k for k, v in _PH.items()}


def _safe_url(u):
    u = u.strip()
    return u if re.match(r'^(https?://|/|#|mailto:|tel:)', u, re.I) else '#'


def inline(t):
    for c, p in _PH.items():
        t = t.replace('\\' + c, p)
    t = html.escape(t, quote=False)

    def link(m):
        url = _safe_url(html.unescape(m.group(2)))
        ext = url.lower().startswith('http')
        extra = ' target="_blank" rel="noopener"' if ext else ''
        return '<a href="%s"%s>%s</a>' % (html.escape(url, quote=True), extra, m.group(1))
    t = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', link, t)
    t = re.sub(r'\*\*(\S(?:.*?\S)?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![\w*])\*(\S(?:[^*]*?\S)?)\*(?![\w*])', r'<em>\1</em>', t)
    for p, c in _UN.items():
        t = t.replace(p, c)
    return t


def render(md):
    lines = (md or '').replace('\r\n', '\n').split('\n')
    out, i = [], 0

    def starts_list(l):
        return re.match(r'^\s{0,3}([-*+])\s+', l) or re.match(r'^\s{0,3}\d+[.)]\s+', l)
    while i < len(lines):
        l = lines[i]
        if not l.strip():
            i += 1
            continue
        if l.startswith('### '):
            out.append('<h3>%s</h3>' % inline(l[4:].strip())); i += 1; continue
        if l.lstrip().startswith('>'):
            buf = []
            while i < len(lines) and lines[i].lstrip().startswith('>'):
                buf.append(lines[i].lstrip()[1:].strip()); i += 1
            out.append('<p class="note">%s</p>' % inline(' '.join(x for x in buf if x))); continue
        if l.lstrip().startswith('|'):
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith('|'):
                rows.append(lines[i].strip()); i += 1
            def cells(r):
                r = r.strip()
                r = r[1:] if r.startswith('|') else r
                r = r[:-1] if r.endswith('|') and not r.endswith('\\|') else r
                return [c.strip().replace('\\|', '|') for c in re.split(r'(?<!\\)\|', r)]
            head = cells(rows[0])
            body = [cells(r) for r in rows[1:] if not re.match(r'^\|?\s*:?-{2,}', r.replace(' ', ''))]
            out.append('<table class="tbl"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (
                ''.join('<th>%s</th>' % inline(c) for c in head),
                ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % inline(c) for c in r) for r in body)))
            continue
        m = starts_list(l)
        if m:
            ordered = bool(re.match(r'^\s{0,3}\d+[.)]\s+', l))
            items = []
            while i < len(lines) and starts_list(lines[i]):
                items.append(re.sub(r'^\s{0,3}([-*+]|\d+[.)])\s+', '', lines[i])); i += 1
                while i < len(lines) and lines[i].startswith('  ') and lines[i].strip() and not starts_list(lines[i]):
                    items[-1] += ' ' + lines[i].strip(); i += 1
                while i < len(lines) and not lines[i].strip() and i + 1 < len(lines) and starts_list(lines[i + 1]):
                    i += 1
            tag = 'ol class="steps"' if ordered else 'ul'
            out.append('<%s>%s</%s>' % (tag, ''.join('<li>%s</li>' % inline(x) for x in items), tag.split()[0])); continue
        buf = []
        while i < len(lines) and lines[i].strip() and not (lines[i].startswith('### ') or lines[i].lstrip().startswith(('>', '|')) or starts_list(lines[i])):
            buf.append(lines[i].strip()); i += 1
        out.append('<p>%s</p>' % inline(' '.join(buf)))
    return '\n'.join(out)


# ----------------------------------------------------------------------------- HTML -> Markdown
def _esc_text(t):
    t = t.replace('\\', '\\\\')
    for c in '*_[]|':
        t = t.replace(c, '\\' + c)
    return t


class _H2M(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks, self.stack, self.cur = [], [], ''
        self.list_items, self.in_li = None, False
        self.table = None
        self.href = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ('p', 'h3'):
            self.cur = ''
            self.stack.append((tag, a.get('class', '')))
        elif tag in ('ul', 'ol'):
            self.list_items = []; self.stack.append((tag, a.get('class', '')))
        elif tag == 'li':
            self.cur = ''; self.in_li = True
        elif tag == 'table':
            self.table = {'head': [], 'body': [], 'row': None, 'sec': 'body'}
        elif tag == 'thead':
            self.table['sec'] = 'head'
        elif tag == 'tbody':
            self.table['sec'] = 'body'
        elif tag == 'tr':
            self.table['row'] = []
        elif tag in ('td', 'th'):
            self.cur = ''
        elif tag in ('strong', 'b'):
            self.cur += '**'
        elif tag in ('em', 'i'):
            self.cur += '*'
        elif tag == 'a':
            self.href = a.get('href', ''); self.cur += '['

    def handle_endtag(self, tag):
        if tag in ('strong', 'b'):
            self.cur += '**'
        elif tag in ('em', 'i'):
            self.cur += '*'
        elif tag == 'a':
            self.cur += '](%s)' % self.href
        elif tag == 'p':
            t, cls = self.stack.pop(); txt = self.cur.strip()
            self.blocks.append(('> ' + txt) if 'note' in cls else txt); self.cur = ''
        elif tag == 'h3':
            self.stack.pop(); self.blocks.append('### ' + self.cur.strip()); self.cur = ''
        elif tag == 'li':
            self.list_items.append(self.cur.strip()); self.in_li = False; self.cur = ''
        elif tag in ('ul', 'ol'):
            t, cls = self.stack.pop()
            if t == 'ul':
                self.blocks.append('\n'.join('- ' + x for x in self.list_items))
            else:
                self.blocks.append('\n'.join('%d. %s' % (n + 1, x) for n, x in enumerate(self.list_items)))
            self.list_items = None
        elif tag in ('td', 'th'):
            self.table['row'].append(self.cur.strip()); self.cur = ''
        elif tag == 'tr':
            self.table[self.table['sec']].append(self.table['row']); self.table['row'] = None
        elif tag == 'table':
            t = self.table; self.table = None
            head = t['head'][0] if t['head'] else t['body'].pop(0)
            lines = ['| ' + ' | '.join(head) + ' |', '| ' + ' | '.join('---' for _ in head) + ' |']
            lines += ['| ' + ' | '.join(r) + ' |' for r in t['body']]
            self.blocks.append('\n'.join(lines))

    def handle_data(self, d):
        self.cur += _esc_text(d)


def from_html(h):
    p = _H2M()
    p.feed(h or '')
    p.close()
    return '\n\n'.join(b for b in p.blocks if b)


def inline_from_html(h):
    """Inline-only HTML (strong, em, a) to Markdown, for short fields such as the lede and FAQ answers."""
    p = _H2M()
    p.feed(h or '')
    p.close()
    return (p.cur or '').strip()
