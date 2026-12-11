// Live preview panes for the content manager. Shows editors roughly how a page will look.
// Everything typed by editors is HTML-escaped before display; only http(s), mailto, tel and site links are allowed.
(function () {
  if (!window.CMS || !window.h) return;
  var h = window.h;

  function esc(t) { return String(t == null ? '' : t).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function safeUrl(u) { u = String(u).trim(); return /^(https?:\/\/|mailto:|tel:|\/|#)/i.test(u) ? u : '#'; }
  function inline(t) {
    var s = esc(t);
    s = s.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, function (m, a, u) { return '<a href="' + esc(safeUrl(u.replace(/&amp;/g, '&'))) + '">' + a + '</a>'; });
    s = s.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>').replace(/(^|[^*])\*([^*\n]+)\*/g, '$1<em>$2</em>');
    return s;
  }
  function md(src) {
    var blocks = String(src || '').replace(/\r/g, '').split(/\n{2,}/), out = [];
    blocks.forEach(function (b) {
      var lines = b.split('\n').filter(function (l) { return l.trim() !== ''; });
      if (!lines.length) return;
      if (/^###\s+/.test(lines[0])) { out.push('<h3>' + inline(lines[0].replace(/^###\s+/, '')) + '</h3>'); lines = lines.slice(1); if (!lines.length) return; }
      if (lines.every(function (l) { return /^\s*[-*]\s+/.test(l); })) { out.push('<ul>' + lines.map(function (l) { return '<li>' + inline(l.replace(/^\s*[-*]\s+/, '')) + '</li>'; }).join('') + '</ul>'); return; }
      if (lines.every(function (l) { return /^\s*\d+[.)]\s+/.test(l); })) { out.push('<ol class="steps">' + lines.map(function (l) { return '<li>' + inline(l.replace(/^\s*\d+[.)]\s+/, '')) + '</li>'; }).join('') + '</ol>'); return; }
      if (lines.every(function (l) { return /^\s*>/.test(l); })) { out.push('<p class="note">' + inline(lines.map(function (l) { return l.replace(/^\s*>\s?/, ''); }).join(' ')) + '</p>'); return; }
      if (lines.length > 1 && lines.every(function (l) { return /^\s*\|/.test(l); })) {
        var rows = lines.filter(function (l) { return !/^\s*\|?[\s:|-]+\|?\s*$/.test(l); }).map(function (l) { return l.replace(/^\s*\||\|\s*$/g, '').split('|').map(function (c) { return inline(c.trim()); }); });
        out.push('<table class="tbl"><thead><tr>' + rows[0].map(function (c) { return '<th>' + c + '</th>'; }).join('') + '</tr></thead><tbody>' + rows.slice(1).map(function (r) { return '<tr>' + r.map(function (c) { return '<td>' + c + '</td>'; }).join('') + '</tr>'; }).join('') + '</tbody></table>'); return;
      }
      out.push('<p>' + inline(lines.join(' ')) + '</p>');
    });
    return out.join('');
  }
  function html(s) { return h('div', { dangerouslySetInnerHTML: { __html: s } }); }
  function data(entry) { var d = entry.getIn(['data']); return d && d.toJS ? d.toJS() : {}; }

  CMS.registerPreviewStyle('/guides/guide.css?preview=1');

  var Guide = function (props) {
    var d = data(props.entry);
    var facts = (d.facts || []).map(function (f) { return '<li><span>' + esc(f.label) + '</span><b>' + esc(f.value) + '</b></li>'; }).join('');
    var body = (d.sections || []).map(function (s) { return '<h2>' + esc(s.heading) + '</h2>' + md(s.body); }).join('');
    var faq = (d.faq || []).map(function (f) { return '<details open><summary>' + esc(f.q) + '</summary><p>' + inline(f.a) + '</p></details>'; }).join('');
    var src = (d.sources || []).map(function (s) { return '<li><a href="' + esc(safeUrl(s.url)) + '">' + esc(s.name) + '</a> <span>(' + esc(String(s.url || '').replace('https://', '')) + ')</span></li>'; }).join('');
    return h('main', { className: 'wrap', style: { padding: '8px 4px' } },
      html('<p class="eyebrow">' + esc(d.group) + ' guide</p><h1>' + esc(d.h1) + '</h1><p class="lede">' + inline(d.lede) + '</p>' +
        '<p class="byline"><span>By the Admission Axis counselling team</span><span>Last reviewed ' + esc(d.updated) + '</span></p>' +
        (facts ? '<ul class="facts">' + facts + '</ul>' : '') +
        '<article>' + body + (faq ? '<h2>Frequently asked questions</h2><div class="faq">' + faq + '</div>' : '') +
        (src ? '<h2>Official sources</h2><ul class="sources">' + src + '</ul>' : '') + '</article>'));
  };
  CMS.registerPreviewTemplate('guides', Guide);

  var Home = function (props) {
    var d = data(props.entry);
    return h('div', { className: 'wrap', style: { padding: '16px' } },
      html('<p class="eyebrow">Home page: top of the page</p><p><b>' + esc(d.hero_badge) + '</b></p><p class="lede">' + esc(d.hero_subtitle) + '</p>' +
        '<hr><p class="eyebrow">' + esc(d.services_eyebrow) + '</p><h2>' + esc(d.services_heading) + '</h2>' +
        '<div style="display:grid;gap:12px;grid-template-columns:1fr 1fr"><div class="note"><b>' + esc(d.service1_title) + '</b><br>' + esc(d.service1_text) + '<br><b>' + esc(d.service1_link) + '</b></div>' +
        '<div class="note"><b>' + esc(d.service2_title) + '</b><br>' + esc(d.service2_text) + '<br><b>' + esc(d.service2_link) + '</b></div></div>' +
        '<hr><h2>' + esc(d.help_heading) + '</h2>'));
  };
  var Exams = function (props) {
    var d = data(props.entry), rows = (d.exams || []).map(function (e) { return '<tr><td>' + esc(e.name) + '</td><td>' + esc(e.table_date) + '</td><td>' + esc(e.site_label) + '</td></tr>'; }).join('');
    return h('div', { className: 'wrap', style: { padding: '16px' } }, html('<h2>Upcoming dates</h2><div class="tblwrap"><table class="tbl"><thead><tr><th>Exam</th><th>Date or window</th><th>Official site</th></tr></thead><tbody>' + rows + '</tbody></table></div><p class="fine">Checked ' + esc(d.checked) + '. Dates can change. Always confirm on the exam’s official website.</p>'));
  };
  CMS.registerPreviewTemplate('home', Home);
  CMS.registerPreviewTemplate('exam_dates', Exams);
})();
