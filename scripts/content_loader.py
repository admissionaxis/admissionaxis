"""Loads editable content from /content (JSON files edited through the /admin CMS)
and turns it into the structures the page builder expects.

Markdown fields are rendered with mini_md (raw HTML is never passed through),
and plain-text fields are HTML-escaped, so editors cannot break a page or inject code.
"""
import json, os, glob, html, datetime
import mini_md as M

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, 'content')

def _load(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)

def _nice_date(iso):
    d = datetime.date.fromisoformat(str(iso)[:10])
    return '%d %s %d' % (d.day, d.strftime('%B'), d.year)

def _esc(t):
    return html.escape(str(t), quote=False)

def load_guides():
    guides = []
    for p in sorted(glob.glob(os.path.join(CONTENT, 'guides', '*.json'))):
        d = _load(p)
        iso = str(d['updated'])[:10]
        guides.append({
            'order': int(d.get('order', 999)),
            'slug': d['slug'], 'kind': d['kind'], 'group': d['group'],
            'short': _esc(d['short']), 'title': _esc(d['title']), 'h1': _esc(d['h1']), 'desc': _esc(d['desc']),
            'updated_iso': iso, 'updated': _nice_date(iso),
            'lede': M.inline(d['lede']),
            'facts': [(_esc(f['label']), _esc(f['value'])) for f in d.get('facts', [])],
            'sections': [(_esc(s['heading']), M.render(s['body'])) for s in d['sections']],
            'faq': [(_esc(f['q']), M.inline(f['a'])) for f in d.get('faq', [])],
            'sources': [(_esc(s['name']), s['url']) for s in d.get('sources', [])],
            'related': list(d.get('related', [])),
        })
    guides.sort(key=lambda g: (g['order'], g['slug']))
    return guides

def latest_updated(guides):
    iso = max(g['updated_iso'] for g in guides)
    return _nice_date(iso), iso
