/* Privacy Centre form: validates, sends to /api/privacy-request, and only says "received"
   when the server confirms the request was saved. It never pretends to succeed. */
(function () {
  'use strict';
  var F = document.getElementById('pcf'); if (!F) return;
  var ST = document.getElementById('pc-st'), T0 = Date.now(), SUB = document.getElementById('pc-sub');
  var EMAIL = 'contact.admissionaxis@gmail.com';
  var NEED_DETAILS = { grievance: 1, nominate: 1 };

  function setErr(el, m) { var e = el.closest('div').querySelector('.err'); if (e) e.textContent = m || ''; el.setAttribute('aria-invalid', m ? 'true' : 'false'); }
  function type() { var r = F.querySelector('input[name=type]:checked'); return r ? r.value : ''; }
  function status(cls, html) { ST.className = 'pc-st ' + cls; ST.innerHTML = html; }

  F.addEventListener('change', function () {
    var t = type();
    document.getElementById('pc-dl').textContent = NEED_DETAILS[t] ? 'Details *' : 'Details (optional)';
  });
  // /privacy-centre?type=delete preselects an option
  var q = new URLSearchParams(location.search).get('type'), pre = q && F.querySelector('input[value="' + q + '"]'); if (pre) pre.checked = true;

  F.addEventListener('submit', function (ev) {
    ev.preventDefault(); status('', '');
    var ok = true, first = null;
    function bad(el, m) { setErr(el, m); ok = false; first = first || el; }
    var t = type(), tErr = F.querySelector('[data-for=type]'); tErr.textContent = t ? '' : 'Please choose what you would like to do.'; if (!t) { ok = false; first = F.querySelector('input[name=type]'); }
    var n = F.elements.name, e = F.elements.email, p = F.elements.phone, d = F.elements.details;
    n.value.trim().length >= 2 ? setErr(n) : bad(n, 'Please enter your full name.');
    /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(e.value.trim()) ? setErr(e) : bad(e, 'Enter a valid email address.');
    !p.value.trim() || /^\+?[0-9\s-]{10,15}$/.test(p.value.trim()) ? setErr(p) : bad(p, 'Enter a valid phone number.');
    NEED_DETAILS[t] && !d.value.trim() ? bad(d, 'Please add a few details.') : setErr(d);
    if (!ok) { first.focus(); return; }

    SUB.disabled = true; SUB.textContent = 'Sending…';
    var body = { type: t, on_behalf: F.elements.on_behalf.value, name: n.value, email: e.value, phone: p.value, details: d.value, website: F.elements.website.value, elapsed: Date.now() - T0 };
    var ac = new AbortController(), to = setTimeout(function () { ac.abort(); }, 12000);
    fetch('/api/privacy-request', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body), signal: ac.signal })
      .then(function (r) { clearTimeout(to); return r.json().catch(function () { return {}; }).then(function (j) { return { r: r, j: j }; }); })
      .then(function (x) {
        if (x.r.ok && x.j.ok) {
          F.reset();
          status('good', '<strong>Request received.</strong>' + (x.j.reference ? ' Your reference is <code>' + String(x.j.reference).replace(/[^0-9a-f-]/gi, '') + '</code>.' : '') + ' We will contact you on the email or phone you gave to verify your identity before we show, change or delete anything.');
        } else if (x.r.status === 429) status('bad', 'Too many requests. Please try again in a little while.');
        else throw new Error('x');
      })
      .catch(function () { clearTimeout(to); status('bad', '<strong>We could not send your request.</strong> It has not been recorded. Please email <a href="mailto:' + EMAIL + '">' + EMAIL + '</a> or message us on <a href="https://wa.me/919185159516">WhatsApp</a>.'); })
      .then(function () { SUB.disabled = false; SUB.textContent = 'Submit request'; });
  });
})();
