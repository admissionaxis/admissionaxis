/* "Get a free counselling call" pop-up lead form.
   Any link or button with the attribute data-lead opens it. Without JavaScript those links still go to the normal form.
   It sends to /api/enquiry, so the server rules, consent records and under-18 guardian step are the same as the main form.
   It says "thank you" only when the server confirms the enquiry was saved. */
(function () {
  'use strict';
  if (window.AALead) return;
  var CSS = [
    '.ll-ov{position:fixed;inset:0;z-index:2147482000;display:none;align-items:flex-end;justify-content:center;background:rgba(18,23,38,.6);-webkit-backdrop-filter:blur(3px);backdrop-filter:blur(3px)}',
    '.ll-ov.on{display:flex}',
    '.ll-card{position:relative;width:100%;max-width:520px;max-height:94vh;max-height:94dvh;overflow:auto;background:#fff;color:#334155;border-radius:24px 24px 0 0;padding:22px 20px calc(22px + env(safe-area-inset-bottom));box-shadow:0 -20px 60px rgba(0,0,0,.35);animation:ll-up .28s ease both}',
    '@media(min-width:600px){.ll-ov{align-items:center;padding:16px}.ll-card{border-radius:28px;padding:28px}}',
    '@keyframes ll-up{from{transform:translateY(24px);opacity:0}to{transform:none;opacity:1}}',
    '@media(prefers-reduced-motion:reduce){.ll-card{animation:none}}',
    '.ll-x{position:absolute;top:12px;right:12px;width:40px;height:40px;border:0;border-radius:50%;background:#F1F5F9;color:#121726;font-size:22px;line-height:1;cursor:pointer}',
    '.ll-x:focus-visible,.ll-card :focus-visible{outline:3px solid rgba(239,58,66,.45);outline-offset:2px}',
    'body .ll-card h2{margin:0 40px 4px 0;font:600 1.3rem/1.25 Poppins,system-ui,sans-serif;color:#121726;letter-spacing:0}',
    '@media(max-width:480px){body .ll-card h2{font-size:1.2rem}}',
    '.ll-sub{margin:0 0 14px;font-size:.92rem;color:#556377}',
    '.ll-g{display:grid;gap:12px}',
    '.ll-2{grid-template-columns:1fr 1fr}',
    '@media(max-width:420px){.ll-2{grid-template-columns:1fr}}',
    '.ll-l{display:block;margin:0 0 5px;font-weight:600;font-size:.88rem;color:#121726}',
    '.ll-f{width:100%;box-sizing:border-box;min-height:48px;border:1px solid #D9DEE8;border-radius:16px;padding:12px 14px;font:inherit;font-size:16px;color:#121726;background:#fff}',
    '.ll-f:focus{outline:none;border-color:#EF3A42;box-shadow:0 0 0 3px rgba(239,58,66,.18)}',
    '.ll-opts{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}',
    '.ll-opts.two{grid-template-columns:1fr 1fr}',
    '@media(max-width:380px){.ll-opts{grid-template-columns:1fr}}',
    '.ll-opt{position:relative;display:block;margin:0}',
    '.ll-opt input{position:absolute;opacity:0;inset:0;width:100%;height:100%;margin:0;cursor:pointer}',
    '.ll-opt span{display:flex;align-items:center;justify-content:center;min-height:46px;padding:8px 10px;border:1px solid #D9DEE8;border-radius:9999px;background:#fff;font-weight:600;font-size:.9rem;color:#121726;text-align:center}',
    '.ll-opt input:checked+span{background:linear-gradient(135deg,#C92636,#D6303F);border-color:transparent;color:#fff}',
    '.ll-opt input:focus-visible+span{outline:3px solid rgba(239,58,66,.45);outline-offset:2px}',
    '.ll-err{margin:4px 0 0;min-height:0;font-size:.82rem;color:#B91C2C}',
    '.ll-err:empty{display:none}',
    '.ll-box{display:flex;gap:10px;align-items:flex-start;font-size:.88rem;line-height:1.45}',
    '.ll-box input{width:20px;height:20px;margin-top:2px;flex:none;accent-color:#EF3A42}',
    '.ll-box a{color:#C8202B}',
    '.ll-minor{background:#FFF1F0;border-radius:16px;padding:12px 14px;font-size:.88rem}',
    '.ll-fine{font-size:.82rem;color:#556377;margin:2px 0 0}.ll-fine a{color:#C8202B}',
    '.ll-sub-btn{width:100%;min-height:52px;border:0;border-radius:9999px;background:linear-gradient(135deg,#EF3A42,#FF5E62);color:#fff;font:600 1rem Poppins,system-ui,sans-serif;cursor:pointer;box-shadow:0 14px 30px -12px rgba(239,58,66,.7)}',
    '.ll-sub-btn:disabled{opacity:.7;cursor:wait}',
    '.ll-st{margin:10px 0 0;font-size:.9rem;font-weight:600}.ll-st.bad{color:#B91C2C}',
    '.ll-hp{position:absolute!important;left:-9999px!important;width:1px;height:1px;opacity:0}',
    'body.ll-lock{overflow:hidden}',
    '.ll-ov.timed{background:rgba(18,23,38,.5);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px)}',
    '.ll-compact .ll-full{display:none!important}',
    '.ll-compact .ll-g{gap:8px}.ll-compact .ll-card{padding-top:18px;padding-bottom:calc(14px + env(safe-area-inset-bottom))}',
    '.ll-compact .ll-f{min-height:44px;padding:9px 14px}.ll-compact .ll-opt span{min-height:40px;padding:6px 8px;font-size:.85rem}',
    '.ll-compact .ll-l{margin-bottom:3px;font-size:.82rem}.ll-compact .ll-sub{margin-bottom:10px;font-size:.88rem}',
    '.ll-compact .ll-box{font-size:.8rem;line-height:1.35}.ll-compact .ll-sub-btn{min-height:48px}',
    '.ll-card:focus{outline:none}',
    '.ll-bar{position:fixed;z-index:79;left:max(12px,env(safe-area-inset-left));right:max(12px,env(safe-area-inset-right));bottom:max(12px,env(safe-area-inset-bottom));display:flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:0 18px;border:0;border-radius:9999px;background:linear-gradient(135deg,#EF3A42,#FF7A4D);color:#fff;font:600 1rem Poppins,system-ui,sans-serif;cursor:pointer;box-shadow:0 16px 34px -12px rgba(239,58,66,.75);opacity:0;transform:translateY(24px);pointer-events:none;transition:opacity .3s ease,transform .3s cubic-bezier(.2,.8,.2,1)}',
    '.ll-bar.on{opacity:1;transform:none;pointer-events:auto}',
    '.ll-bar svg{width:20px;height:20px;flex:none;fill:none;stroke:#fff;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}',
    '.ll-bar:focus-visible{outline:3px solid #121726;outline-offset:3px}',
    '@media(min-width:641px){.ll-bar{right:auto;left:max(20px,env(safe-area-inset-left));bottom:max(20px,env(safe-area-inset-bottom));padding:0 24px}}',
    '@media(max-width:640px){html.ll-has-bar .aah{bottom:calc(76px + env(safe-area-inset-bottom))}}',
    'html.ll-at-end .aah.on{opacity:0;transform:translateY(18px);pointer-events:none}',
    '@media(prefers-reduced-motion:reduce){.ll-bar{transition:none}}@media print{.ll-bar,.ll-ov{display:none!important}}'
  ].join('\n');

  function opt(name, val, label) { return '<label class="ll-opt"><input type="radio" name="' + name + '" value="' + val + '"><span>' + label + '</span></label>'; }
  var HTML =
    '<div class="ll-ov" id="ll" role="dialog" aria-modal="true" aria-labelledby="ll-h"><div class="ll-card" tabindex="-1">' +
    '<button type="button" class="ll-x" id="ll-x" aria-label="Close">&times;</button>' +
    '<h2 id="ll-h">Get a free counselling call</h2><p class="ll-sub" id="ll-sb">Tell us a little and we will call you. No fee is charged for this call.</p>' +
    '<form id="ll-f" novalidate><div class="ll-g">' +
    '<div class="ll-g ll-2"><div><label class="ll-l" for="ll-name">Full name *</label><input class="ll-f" id="ll-name" name="name" autocomplete="name" maxlength="100"><p class="ll-err"></p></div>' +
    '<div><label class="ll-l" for="ll-phone">Phone number *</label><input class="ll-f" id="ll-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" maxlength="20"><p class="ll-err"></p></div></div>' +
    '<div><label class="ll-l" for="ll-email">Email address *</label><input class="ll-f" id="ll-email" name="email" type="email" autocomplete="email" maxlength="120"><p class="ll-err"></p></div>' +
    '<div><span class="ll-l">I am a *</span><div class="ll-opts">' + opt('audience', 'Student', 'Student') + opt('audience', 'Parent', 'Parent') + opt('audience', 'Working Professional', 'Professional') + '</div><p class="ll-err"></p></div>' +
    '<div><span class="ll-l">This enquiry is for someone who is *</span><div class="ll-opts two">' + opt('age_group', '18_or_above', '18 or above') + opt('age_group', 'under_18', 'Under 18') + '</div><p class="ll-err"></p></div>' +
    '<div class="ll-minor" id="ll-minor" hidden><strong>For students under 18, a parent or guardian must send this form.</strong> Enter your own name, phone and email. We do not collect a child’s phone or email here, and we will call you first.' +
    '<label class="ll-box" style="margin-top:8px"><input type="checkbox" name="guardian"><span>I am the parent or lawful guardian of this student.</span></label><p class="ll-err"></p></div>' +
    '<div class="ll-g ll-2 ll-full"><div><label class="ll-l" for="ll-edu">Education level *</label><select class="ll-f" id="ll-edu" name="education"><option value="">Select</option><option>Class 10 or below</option><option>Class 11–12</option><option>Diploma</option><option>Undergraduate</option><option>Postgraduate</option><option>Working professional</option><option>Other</option></select><p class="ll-err"></p></div>' +
    '<div><label class="ll-l" for="ll-svc">Help needed with *</label><select class="ll-f" id="ll-svc" name="service"><option value="">Select</option><option>Career Counselling</option><option>College Admissions</option><option>Both</option><option>Not sure yet</option></select><p class="ll-err"></p></div></div>' +
    '<input type="text" name="website" class="ll-hp" tabindex="-1" autocomplete="off" aria-hidden="true">' +
    '<div><label class="ll-box"><input type="checkbox" name="consent"><span>I agree to the processing of my personal information for education counselling and admission assistance, as described in the <a href="/privacy-policy" target="_blank" rel="noopener">Privacy Policy</a>. *</span></label><p class="ll-err"></p></div>' +
    '<label class="ll-box ll-full"><input type="checkbox" name="marketing"><span>I would like to receive admission updates, educational opportunities and promotional communications from Admission Axis via WhatsApp, email, SMS or telephone. (Optional)</span></label>' +
    '<p class="ll-fine ll-full">Used only to reply to you. Manage your data any time in the <a href="/privacy-centre">Privacy Centre</a>.</p>' +
    '<button type="submit" class="ll-sub-btn" id="ll-sub">Request a free call</button><p class="ll-st" id="ll-st" role="status" aria-live="polite"></p>' +
    '</div></form></div></div>';

  var el, F, prev, t0, mode = 'full', BTN = 'Request a free call';
  function err(node, m) {
    var box = node.closest('.ll-opts') ? node.closest('.ll-opts').parentNode : node.closest('div');
    var e = box && box.querySelector('.ll-err'); if (e) e.textContent = m || '';
    if (node.setAttribute) node.setAttribute('aria-invalid', m ? 'true' : 'false');
  }
  function checked(n) { var r = F.querySelector('input[name=' + n + ']:checked'); return r ? r.value : ''; }
  function say(cls, html) { var s = el.querySelector('#ll-st'); s.className = 'll-st ' + cls; s.innerHTML = html; }

  var cssDone = false;
  function css() { if (cssDone) return; cssDone = true; var st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st); }

  function build() {
    if (el) return;
    css();
    var w = document.createElement('div'); w.innerHTML = HTML; el = w.firstElementChild; document.body.appendChild(el);
    F = el.querySelector('#ll-f');
    el.querySelector('#ll-x').addEventListener('click', close);
    el.addEventListener('click', function (e) { if (e.target === el) close(); });
    document.addEventListener('keydown', function (e) {
      if (!el.classList.contains('on')) return;
      if (e.key === 'Escape') { close(); return; }
      if (e.key !== 'Tab') return;
      var f = [].filter.call(el.querySelectorAll('button,a[href],input:not([type=hidden]):not(.ll-hp),select'), function (n) { return n.offsetParent !== null && !n.disabled; });
      if (!f.length) return;
      var a = f[0], z = f[f.length - 1];
      if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); } else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
    });
    F.addEventListener('input', function (e) { err(e.target, ''); });
    F.addEventListener('change', function (e) {
      err(e.target, '');
      if (e.target.name !== 'age_group') return;
      var minor = e.target.value === 'under_18';
      el.querySelector('#ll-minor').hidden = !minor;
      if (minor) {
        F.querySelector('input[name=audience][value=Parent]').checked = true;
        window.AAConsent && AAConsent.suppressTracking && AAConsent.suppressTracking(true);
      }
    });
    el.addEventListener('wheel', function (e) {
      var c = el.querySelector('.ll-card');
      if (mode === 'timed' && c.scrollHeight <= c.clientHeight + 1) window.scrollBy(0, e.deltaY);
    }, { passive: true });
    F.addEventListener('submit', submit);
  }

  function setMode(m) {
    mode = m;
    var timed = m === 'timed';
    el.classList.toggle('ll-compact', timed); el.classList.toggle('timed', timed);
    el.querySelector('#ll-h').textContent = timed ? 'Get a free call back' : 'Get a free counselling call';
    el.querySelector('#ll-sb').textContent = timed ? 'Share your details and a counsellor will call you. No fee is charged for this call.' : 'Tell us a little and we will call you. No fee is charged for this call.';
    BTN = timed ? 'Request a call back' : 'Request a free call';
    el.querySelector('#ll-sub').textContent = BTN;
  }
  function isOpen() { return !!el && el.classList.contains('on'); }
  function open(m) {
    build(); setMode(m === 'timed' ? 'timed' : 'full');
    prev = document.activeElement; t0 = Date.now();
    el.classList.add('on');
    if (mode === 'full') { document.body.classList.add('ll-lock'); setTimeout(function () { var n = F.elements.name; n && n.focus(); }, 60); }
    else setTimeout(function () { el.querySelector('.ll-card').focus(); }, 60);
    syncBar();
  }
  function close() {
    if (!el || !isOpen()) return;
    var wasTimed = mode === 'timed';
    el.classList.remove('on'); document.body.classList.remove('ll-lock');
    prev && prev.focus && prev.focus();
    if (wasTimed) snooze();
    syncBar();
  }

  function submit(ev) {
    ev.preventDefault(); say('', '');
    var f = F.elements, ok = true, first = null, minor = checked('age_group') === 'under_18';
    function bad(n, m) { err(n, m); ok = false; first = first || n; }
    f.name.value.trim().length >= 2 ? err(f.name) : bad(f.name, 'Please enter your full name.');
    /^\+?[0-9\s-]{10,15}$/.test(f.phone.value.trim()) ? err(f.phone) : bad(f.phone, 'Enter a valid phone number.');
    /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(f.email.value.trim()) ? err(f.email) : bad(f.email, 'Enter a valid email address.');
    var aud = F.querySelector('input[name=audience]'); checked('audience') ? err(aud) : bad(aud, 'Please choose one.');
    var age = F.querySelector('input[name=age_group]'); checked('age_group') ? err(age) : bad(age, 'Please choose one.');
    if (mode === 'full') {
      f.education.value ? err(f.education) : bad(f.education, 'Please choose one.');
      f.service.value ? err(f.service) : bad(f.service, 'Please choose one.');
    }
    if (minor) {
      if (checked('audience') !== 'Parent') bad(aud, 'For students under 18, a parent or guardian must send this form.');
      f.guardian.checked ? err(f.guardian) : bad(f.guardian, 'Please confirm you are the parent or guardian.');
    }
    f.consent.checked ? err(f.consent) : bad(f.consent, 'Please tick this box to continue.');
    if (!ok) { first.focus(); return; }

    var SUB = el.querySelector('#ll-sub'); SUB.disabled = true; SUB.textContent = 'Sending…';
    var d = { name: f.name.value, phone: f.phone.value, email: f.email.value, audience: checked('audience'), education: f.education.value || 'Other', service: f.service.value || 'Not sure yet',
      course: '', message: mode === 'timed' ? 'Source: quick call-back pop-up (timed)' : 'Source: call-back pop-up (button)', website: f.website.value, consent: f.consent.checked, marketing: f.marketing.checked,
      age_group: checked('age_group'), guardian: f.guardian.checked, elapsed: Date.now() - t0 };
    var ac = new AbortController(), to = setTimeout(function () { ac.abort(); }, 12000);
    fetch('/api/enquiry', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(d), signal: ac.signal })
      .then(function (r) {
        clearTimeout(to);
        if (r.ok) {
          F.reset(); el.querySelector('#ll-minor').hidden = true; markDone(); close();
          if (window.AAThanks) AAThanks.show(minor); else document.dispatchEvent(new CustomEvent('aa-thanks', { detail: { minor: minor } }));
          window.AAConsent && AAConsent.track && AAConsent.track('generate_lead', { service: d.service });
        } else if (r.status === 429) say('bad', 'Too many requests. Please try again in a little while.');
        else if (r.status === 400) say('bad', 'Please check the form and try again.');
        else throw new Error('x');
      })
      .catch(function () { clearTimeout(to); say('bad', 'We could not send your request. Please <a href="https://wa.me/919185159516">message us on WhatsApp</a> or try again.'); })
      .then(function () { SUB.disabled = false; SUB.textContent = BTN; });
  }

  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('[data-lead]');
    if (!a || e.button > 0 || e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault(); e.stopImmediatePropagation(); open('full');
  }, true);

  /* ---- Sticky "Talk to a counsellor" bar and a gentle timed prompt ---- */
  var path = location.pathname.replace(/\/+$/, ''), SKIP = /^\/(privacy-policy|privacy-centre|admin)/.test(path) || /404/.test(document.title);
  var DONE_KEY = 'aa_lead_done', N_KEY = 'aa_lead_prompts', FIRST = 15, SNOOZE = 300, MAXN = 3;
  var bar, shown = 0, nextAt = FIRST, atEnd = false;
  function store(k, v) { try { if (v === undefined) return window.localStorage.getItem(k); window.localStorage.setItem(k, v); } catch (e) {} }
  function sess(k, v) { try { if (v === undefined) return window.sessionStorage.getItem(k); window.sessionStorage.setItem(k, v); } catch (e) {} }
  function isDone() { var t = +store(DONE_KEY) || 0; return t && Date.now() - t < 30 * 864e5; }
  function markDone() { store(DONE_KEY, String(Date.now())); }
  function snooze() { nextAt = shown + SNOOZE; }
  function syncBar() {
    if (!bar) return;
    var on = (window.pageYOffset || document.documentElement.scrollTop) > 300 && !isOpen() && !atEnd;
    bar.classList.toggle('on', on);
    bar.tabIndex = on ? 0 : -1; bar.setAttribute('aria-hidden', on ? 'false' : 'true');
    document.documentElement.classList.toggle('ll-has-bar', on);
  }
  function makeBar() {
    bar = document.createElement('button'); bar.type = 'button'; bar.className = 'll-bar'; bar.setAttribute('data-lead', '');
    bar.setAttribute('aria-hidden', 'true'); bar.tabIndex = -1;
    bar.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg><span>Talk to a counsellor, free</span>';
    document.body.appendChild(bar);
    var ft = document.querySelector('footer');
    if (ft && 'IntersectionObserver' in window) new IntersectionObserver(function (en) {
      atEnd = en[0].isIntersecting; document.documentElement.classList.toggle('ll-at-end', atEnd); syncBar();
    }).observe(ft);
    var tick = false;
    window.addEventListener('scroll', function () { if (tick) return; tick = true; requestAnimationFrame(function () { tick = false; syncBar(); }); }, { passive: true });
    syncBar();
  }
  function visible(n) { return !!n && n.getClientRects().length > 0 && getComputedStyle(n).visibility !== 'hidden'; }
  function blocked() {
    var a = document.activeElement;
    if (isOpen() || visible(document.getElementById('ty')) || visible(document.querySelector('.aac-bar')) || visible(document.querySelector('.aac-ov'))) return true;
    return !!(a && /^(INPUT|TEXTAREA|SELECT)$/.test(a.tagName));
  }
  function timer() {
    setInterval(function () {
      if (document.visibilityState !== 'visible') return;
      shown++;
      if (shown < nextAt || (+sess(N_KEY) || 0) >= MAXN || isDone() || blocked()) return;
      sess(N_KEY, String((+sess(N_KEY) || 0) + 1));
      open('timed');
    }, 1000);
  }
  function init() {
    if (SKIP) return;
    css(); makeBar();
    if (!isDone() && !navigator.webdriver && !/bot|crawl|spider|lighthouse|headless/i.test(navigator.userAgent)) timer();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
  window.AALead = { open: open, close: close };
})();
