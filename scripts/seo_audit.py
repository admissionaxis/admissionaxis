#!/usr/bin/env python3
"""SEO audit for the generated site. Run after `python3 scripts/build_guides.py`.

    python3 scripts/seo_audit.py          # prints problems, exits 1 if any "error" is found
    npm run seo                           # same thing

Checks every public page (home, guides, stream pages, privacy pages) for:
  title length and uniqueness, meta description length and uniqueness, exactly one H1,
  self-referencing canonical, Open Graph tags, valid JSON-LD, image alt text,
  noindex by mistake, internal links that do not resolve, and sitemap coverage.
Warnings never fail the run. Errors do.
"""
import glob, html, json, os, re, sys
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMAIN = 'https://admissionaxis.com'
SKIP_DIRS = ('admin', 'node_modules', 'design-source', 'docs', 'tests', 'scripts', 'content', 'api', 'supabase', 'assets')

errors, warnings = [], []
def err(page, msg): errors.append('%s: %s' % (page, msg))
def warn(page, msg): warnings.append('%s: %s' % (page, msg))

def pages():
    out = {}
    for f in glob.glob(os.path.join(ROOT, '**', 'index.html'), recursive=True):
        rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
        if rel.split('/')[0] in SKIP_DIRS: continue
        url = '/' + rel[:-len('index.html')]
        out[url] = f
    return out

def text(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
def meta(s, attr, name):
    m = re.search(r'<meta[^>]+%s="%s"[^>]*content="([^"]*)"' % (attr, re.escape(name)), s) or \
        re.search(r'<meta[^>]+content="([^"]*)"[^>]*%s="%s"' % (attr, re.escape(name)), s)
    return html.unescape(m.group(1)) if m else None

def resolves(path, known):
    path = path.split('#')[0].split('?')[0]
    if path in ('', '/'): return True
    if path in known or path + '/' in known: return True
    clean = path.rstrip('/')
    for cand in (clean + '.html', clean + '/index.html'):
        if os.path.exists(os.path.join(ROOT, cand.lstrip('/'))): return True
    return os.path.exists(os.path.join(ROOT, clean.lstrip('/')))

def main():
    pg = pages()
    titles, descs = {}, {}
    for url, f in sorted(pg.items()):
        s = open(f, encoding='utf-8').read()
        tm = re.search(r'<title>(.*?)</title>', s, re.S)
        title = html.unescape(tm.group(1)).strip() if tm else ''
        if not title: err(url, 'missing <title>')
        elif len(title) > 60: err(url, 'title is %d characters (max 60): %s' % (len(title), title))
        elif len(title) < 25: warn(url, 'title is short (%d characters)' % len(title))
        titles.setdefault(title, []).append(url)

        d = meta(s, 'name', 'description')
        if not d: err(url, 'missing meta description')
        else:
            if len(d) > 160: err(url, 'description is %d characters (max 160)' % len(d))
            elif len(d) < 70: warn(url, 'description is short (%d characters)' % len(d))
            descs.setdefault(d, []).append(url)

        h1 = re.findall(r'<h1\b', s)
        if len(h1) != 1: err(url, '%d <h1> tags (need exactly 1)' % len(h1))

        c = re.search(r'<link[^>]+rel="canonical"[^>]+href="([^"]+)"', s)
        want = DOMAIN + url
        if not c: err(url, 'missing canonical link')
        elif c.group(1).rstrip('/') != want.rstrip('/'): err(url, 'canonical is %s, expected %s' % (c.group(1), want))

        for prop in ('og:title', 'og:description', 'og:image', 'og:url'):
            if not meta(s, 'property', prop): warn(url, 'missing %s' % prop)

        robots = meta(s, 'name', 'robots') or ''
        if 'noindex' in robots.lower(): err(url, 'page has noindex')

        for i, block in enumerate(re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)):
            try: json.loads(block)
            except Exception as e: err(url, 'JSON-LD block %d is not valid JSON (%s)' % (i + 1, e))
        if not re.search(r'application/ld\+json', s): warn(url, 'no structured data')

        for img in re.findall(r'<img\b[^>]*>', s):
            if 'alt=' not in img: err(url, 'image without alt text: %s' % img[:90])

        for href in set(re.findall(r'<a\b[^>]*\shref="(/[^"#?]*)', s)):
            if not resolves(href, pg): err(url, 'broken internal link: %s' % href)

    for t, urls in titles.items():
        if t and len(urls) > 1: err(', '.join(urls), 'duplicate title: %s' % t)
    for d, urls in descs.items():
        if len(urls) > 1: err(', '.join(urls), 'duplicate meta description')

    sm = open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read()
    in_map = set(urlparse(u).path for u in re.findall(r'<loc>([^<]+)</loc>', sm))
    for u in in_map:
        if not resolves(u, pg): err('sitemap.xml', 'lists a page that does not exist: %s' % u)
    for u in pg:
        if u not in in_map and u.rstrip('/') not in in_map and u + '/' not in in_map:
            warn(u, 'not in sitemap.xml')
    rb = open(os.path.join(ROOT, 'robots.txt'), encoding='utf-8').read()
    if 'Sitemap:' not in rb: err('robots.txt', 'no Sitemap line')

    print('Checked %d pages.' % len(pg))
    for w in warnings: print('  warning  ' + w)
    for e in errors: print('  ERROR    ' + e)
    print('%d error(s), %d warning(s).' % (len(errors), len(warnings)))
    return 1 if errors else 0

if __name__ == '__main__':
    sys.exit(main())
