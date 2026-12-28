"""Fills the CMS-editable parts of index.html, and builds the exam-date, counsellor and review blocks.

index.html contains markers like  <!--cms:hero_badge-->text<!--/cms-->.  Whatever sits between
a pair of markers is replaced on every build with the current content from /content/*.json.
All text from the CMS is HTML-escaped; links must be http(s) or mailto/tel.
"""
import json, os, re, html, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def _load(name):
    with open(os.path.join(ROOT, 'content', name), encoding='utf-8') as f:
        return json.load(f)

def esc(t):
    return html.escape(str(t), quote=True)

def safe_url(u):
    u = str(u).strip()
    return u if re.match(r'^(https://|http://|mailto:|tel:|/)', u) else '#'

def nice_date(iso):
    d = datetime.date.fromisoformat(str(iso)[:10])
    return '%d %s %d' % (d.day, d.strftime('%b'), d.year)

# ---- exam dates ----
def exam_data():
    d = _load('exam-dates.json')
    return d['exams'], nice_date(d['checked']), datetime.date.fromisoformat(str(d['checked'])[:10]).strftime('%-d %B %Y')

def _ist_today():
    return (datetime.datetime.utcnow() + datetime.timedelta(hours=5, minutes=30)).date().isoformat()

def _after(e):
    """True once the exam's last day (event_date, Indian time) has passed and an 'after' text is set."""
    return bool(e.get('event_date')) and str(e['event_date'])[:10] < _ist_today()

def _swap(e, key, after_key):
    """Marks text that flips by itself on the event date (also done in the browser by assets/exam-dates.js)."""
    cur = e[after_key] if _after(e) and e.get(after_key) else e[key]
    if e.get('event_date') and e.get(after_key):
        return '<span data-ed="%s" data-before="%s" data-after="%s">%s</span>' % (esc(str(e['event_date'])[:10]), esc(e[key]), esc(e[after_key]), esc(cur))
    return esc(cur)

def exams_table_rows():
    exams, _, _ = exam_data()
    return [[esc(e['name']), _swap(e, 'table_date', 'table_after'),
             '<a href="%s" target="_blank" rel="noopener">%s</a>' % (esc(safe_url(e['site_url'])), esc(e['site_label']))] for e in exams]

def exams_checked_long():
    return exam_data()[2]

def home_exam_list():
    exams, _, _ = exam_data()
    out = []
    for e in exams:
        if e.get('show_on_home') is False:
            continue
        href = '#' + re.sub(r'[^a-z0-9-]', '', e.get('anchor', '')) if e.get('anchor') else '/deadlines'
        out.append('\n          <li><a href="%s" class="flex justify-between py-3 font-semibold hover:text-brand"><span>%s</span><span class="font-normal text-slate-600">%s →</span></a></li>' % (href, esc(e['name']), _swap(e, 'home_date', 'home_after')))
    return ''.join(out) + '\n        '

# ---- announcement bar (content/notice.json); turn it off with enabled=false ----
def notice_html():
    n = _load('notice.json')
    if not n.get('enabled') or not str(n.get('text', '')).strip():
        return ''
    a = ''
    if n.get('official_url') and n.get('official_label'):
        a += '<a class="nb-a" href="%s" target="_blank" rel="noopener">%s <span aria-hidden="true">\u2197</span></a>' % (esc(safe_url(n['official_url'])), esc(n['official_label']))
    if n.get('guide_url') and n.get('guide_label'):
        a += '<a class="nb-a nb-g" href="%s">%s <span aria-hidden="true">\u2192</span></a>' % (esc(safe_url(n['guide_url'])), esc(n['guide_label']))
    lab = '<strong>%s.</strong> ' % esc(n['label']) if n.get('label') else ''
    return '<div class="nbar" role="region" aria-label="Announcement"><p>%s<span class="nb-t">%s</span></p>%s</div>' % (lab, esc(n['text']), a)

# ---- 20-second call-back prompt: can visitors close it? (content/lead-prompt.json) ----
def lead_meta():
    on = bool(_load('lead-prompt.json').get('dismissible'))
    return '<meta name="aa-lead-dismiss" content="1">' if on else ''

# ---- counsellors (shown on /counsellors only when real profiles exist) ----
def counsellors_html():
    items = [c for c in _load('counsellors.json').get('counsellors', []) if c.get('name') and c.get('confirmed')]
    if not items:
        return None
    cards = ''
    for c in items:
        cards += '<article class="sp-card"><h3>%s</h3><p class="sp-role">%s</p>%s%s</article>' % (
            esc(c['name']), esc(c.get('role', '')),
            '<p>%s</p>' % esc(c['bio']) if c.get('bio') else '',
            '<p class="fine">Qualifications: %s</p>' % esc(c['qualifications']) if c.get('qualifications') else '')
    return '<section class="sp-sec" aria-labelledby="sp-c"><h2 id="sp-c">Our counsellors</h2><div class="sp-cards">%s</div></section>' % cards

# ---- parent / student reviews (home page; only entries with written permission are shown) ----
def reviews_html():
    items = [r for r in _load('reviews.json').get('reviews', []) if r.get('quote') and r.get('name') and r.get('permission')]
    if not items:
        return ''
    cards = ''
    for i, r in enumerate(items[:6]):
        meta = ' · '.join(x for x in [r.get('relation', ''), r.get('city', ''), r.get('exam', '')] if x)
        cards += '<figure class="tile %s rv"><blockquote class="text-sm">“%s”</blockquote><figcaption class="mt-3 text-sm"><b>%s</b>%s</figcaption></figure>' % (
            ['bg-blush', 'bg-mist', 'bg-cream'][i % 3], esc(r['quote']), esc(r['name']), '<br><span class="text-xs">%s</span>' % esc(meta) if meta else '')
    return ('<section id="reviews" class="px-4 py-20"><div class="mx-auto max-w-6xl"><div class="text-center max-w-2xl mx-auto rv"><p class="eyebrow">What families say</p>'
            '<h2 class="mt-3 text-3xl md:text-4xl font-extrabold">Words from parents and students</h2></div>'
            '<div class="mt-8 grid gap-4 md:grid-cols-2 lg:grid-cols-3">%s</div>'
            '<p class="mt-4 text-center text-xs">Shared with the written permission of each person quoted.</p></div></section>') % cards

# ---- featured guides (home page) ----
def featured_html(guides, heading, slugs):
    by = {g['slug']: g for g in guides}
    picks = [by[x] for x in slugs if x in by][:6]
    if not picks:
        return ''
    tone = ['bg-blush', 'bg-mist', 'bg-cream']
    cards = ''.join('<a href="/guides/%s/" class="tile %s rv"><h3 class="text-lg font-extrabold">%s</h3><p class="mt-1 text-sm">%s</p><p class="mt-3 text-sm font-semibold text-brand">Read the guide →</p></a>' % (
        esc(g['slug']), tone[i % 3], g['h1'], g['desc']) for i, g in enumerate(picks))
    return ('<section id="featured-guides" class="px-4 py-20"><div class="mx-auto max-w-6xl"><div class="text-center max-w-2xl mx-auto rv"><p class="eyebrow">Free guides</p>'
            '<h2 class="mt-3 text-3xl md:text-4xl font-extrabold">%s</h2></div>'
            '<div class="mt-8 grid gap-4 md:grid-cols-2 lg:grid-cols-3">%s</div>'
            '<p class="mt-6 text-center text-sm"><a class="underline text-brand" href="/guides/">See all guides</a></p></div></section>') % (esc(heading), cards)

# ---- home page fill ----
HOME_KEYS = ['hero_badge', 'hero_subtitle', 'services_eyebrow', 'services_heading', 'service1_title', 'service1_text',
             'service1_link', 'service2_title', 'service2_text', 'service2_link', 'help_heading']

def _fill(s, key, value):
    pat = re.compile(r'<!--cms:%s-->.*?<!--/cms-->' % re.escape(key), re.S)
    if len(pat.findall(s)) != 1:
        raise SystemExit('index.html: expected exactly one <!--cms:%s--> marker pair' % key)
    return pat.sub(lambda m: '<!--cms:%s-->%s<!--/cms-->' % (key, value), s)

def fill_home(path, guides=None):
    s = open(path, encoding='utf-8').read()
    home = _load('home.json')
    for k in HOME_KEYS:
        if k in home and str(home[k]).strip():
            s = _fill(s, k, html.escape(str(home[k]).strip(), quote=False))
    s = _fill(s, 'notice', notice_html())
    s = _fill(s, 'lead_dismiss', lead_meta())
    s = _fill(s, 'exams', home_exam_list())
    s = _fill(s, 'exams_checked', esc(exam_data()[1]))
    s = _fill(s, 'featured', featured_html(guides or [], home.get('featured_heading', 'Answers parents ask most'), home.get('featured_guides', [])))
    s = _fill(s, 'reviews', reviews_html())
    open(path, 'w', encoding='utf-8').write(s)
