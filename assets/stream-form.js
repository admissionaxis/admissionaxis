/* Free-call form on the stream pages. Sends to /api/enquiry (same server rules as the home form).
   It says "received" only when the server confirms the enquiry was saved. */
(function () {
  'use strict';
  var F = document.getElementById('spf'); if (!F) return;
  var ST = document.getElementById('sp-st'), SUB = document.getElementById('sp-sub'), MB = document.getElementById('sp-minor'), T0 = Date.now();
  function err(el, m) { var e = (el.closest('.full') || el.closest('div')).querySelector('.err'); if (e) e.textContent = m || ''; el.setAttribute && el.setAttribute('aria-invalid', m ? 'true' : 'false'); }
  function status(cls, html) { ST.className = 'pc-st ' + cls; ST.innerHTML = html; }
  function checked(n) { var r = F.querySelector('input[name=' + n + ']:checked'); return r ? r.value : ''; }

  function clearErr(e) { if (e.target && e.target.closest) err(e.target, ''); }
  F.addEventListener('input', clearErr);
  F.addEventListener('change', clearErr);
  F.addEventListener('change', function (e) {
    if (e.target.name !== 'age_group') return;
    var minor = e.target.value === 'under_18';
    MB.hidden = !minor;
    if (minor) {
      F.querySelector('input[name=audience][value=Parent]').checked = true;
      window.AAConsent && AAConsent.suppressTracking && AAConsent.suppressTracking(true);
    }
  });

  F.addEventListener('submit', function (ev) {
    ev.preventDefault(); status('', '');
    var ok = true, first = null;
    function bad(el, m) { err(el, m); ok = false; first = first || el; }
    var f = F.elements, minor = checked('age_group') === 'under_18';
    f.name.value.trim().length >= 2 ? err(f.name) : bad(f.name, 'Please enter your full name.');
    /^\+?[0-9\s-]{10,15}$/.test(f.phone.value.trim()) ? err(f.phone) : bad(f.phone, 'Enter a valid phone number.');
    /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(f.email.value.trim()) ? err(f.email) : bad(f.email, 'Enter a valid email address.');
    var aud = F.querySelector('input[name=audience]'); checked('audience') ? err(aud) : bad(aud, 'Please choose one.');
    var age = F.querySelector('input[name=age_group]'); checked('age_group') ? err(age) : bad(age, 'Please choose one.');
    if (minor) { if (checked('audience') !== 'Parent') bad(aud, 'For students under 18, a parent or guardian must send this form.'); f.guardian.checked ? err(f.guardian) : bad(f.guardian, 'Please confirm you are the parent or guardian.'); }
    f.consent.checked ? err(f.consent) : bad(f.consent, 'Please tick this box to continue.');
    if (!ok) { first.focus(); return; }

    SUB.disabled = true; SUB.textContent = 'Sending…';
    var d = { name: f.name.value, phone: f.phone.value, email: f.email.value, audience: checked('audience'), education: minor ? 'Class 11–12' : F.dataset.edu, service: F.dataset.service,
      course: F.dataset.course, message: (f.message ? f.message.value.trim().slice(0, 1000) : ''), website: f.website.value, consent: f.consent.checked, marketing: f.marketing.checked,
      age_group: checked('age_group'), guardian: f.guardian.checked, elapsed: Date.now() - T0 };
    var ac = new AbortController(), to = setTimeout(function () { ac.abort(); }, 12000);
    fetch('/api/enquiry', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(d), signal: ac.signal })
      .then(function (r) {
        clearTimeout(to);
        if (r.ok) {
          F.reset(); MB.hidden = true;
          status('good', '<strong>Thank you. Our team will reach out to you shortly.</strong> ' + (minor ? 'We will call you, the parent or guardian, first.' : 'A counsellor will contact you by phone, WhatsApp or email.'));
          window.AAThanks && AAThanks.show(minor);
          window.AAConsent && AAConsent.track && AAConsent.track('generate_lead', { service: d.service });
        } else if (r.status === 429) status('bad', 'Too many requests. Please try again in a little while.');
        else if (r.status === 400) status('bad', 'Please check the form and try again.');
        else throw new Error('x');
      })
      .catch(function () { clearTimeout(to); status('bad', '<strong>We could not send your request.</strong> Please <a href="https://wa.me/919185159516">message us on WhatsApp</a> or try again.'); })
      .then(function () { SUB.disabled = false; SUB.textContent = 'Request a free call'; });
  });
})();
