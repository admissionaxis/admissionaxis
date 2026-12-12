/*! Admission Axis consent manager. Loaded on every page.
 *  - Loads NOTHING non-essential until the visitor allows that category.
 *  - Google Consent Mode v2: defaults to "denied", updated from the visitor's choice.
 *  - Choice is kept in this browser only (localStorage key "aa_consent_v1"); it is not sent to a server.
 *
 *  TO ENABLE TRACKING: fill in an ID below (and add the tool to the Privacy Policy cookie table).
 *  Empty ID = that tool is never loaded.
 */
(function () {
  'use strict';
  var CONFIG = { GA4_ID: 'G-D5MFTBPYPW', GTM_ID: ['GTM-KLC954FZ'], META_PIXEL_ID: '' };
  var KEY = 'aa_consent_v1', MAX_AGE_MS = 365 * 24 * 3600 * 1000;
  var d = document, w = window;
  w.dataLayer = w.dataLayer || [];
  function gtag() { w.dataLayer.push(arguments); }

  // 1. Consent Mode defaults: everything denied until the visitor chooses.
  gtag('consent', 'default', { ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'denied', functionality_storage: 'denied', personalization_storage: 'denied', security_storage: 'granted', wait_for_update: 500 });

  function read() {
    try {
      var c = JSON.parse(localStorage.getItem(KEY));
      if (c && c.v === 1 && Date.now() - Date.parse(c.t) < MAX_AGE_MS) return c;
    } catch (e) {}
    return null;
  }
  function write(p) {
    var c = { v: 1, t: new Date().toISOString(), functional: !!p.functional, analytics: !!p.analytics, marketing: !!p.marketing };
    try { localStorage.setItem(KEY, JSON.stringify(c)); } catch (e) {}
    return c;
  }

  // 2. Loaders (each runs at most once, only after consent for its category).
  var loaded = {};
  function script(src, extra) { var s = d.createElement('script'); s.async = true; s.src = src; if (extra) extra(s); d.head.appendChild(s); }
  function loadAnalytics() {
    if (loaded.analytics) return; loaded.analytics = true;
    w.si = w.si || function () { (w.siq = w.siq || []).push(arguments); };   // Vercel Speed Insights
    script('/_vercel/speed-insights/script.js', function (s) { s.defer = true; });
    [].concat(CONFIG.GTM_ID || []).forEach(function (id) { if (!id) return; w.dataLayer.push({ 'gtm.start': Date.now(), event: 'gtm.js' }); script('https://www.googletagmanager.com/gtm.js?id=' + encodeURIComponent(id)); });
    if (CONFIG.GA4_ID) { w.gtag = gtag; gtag('js', new Date()); gtag('config', CONFIG.GA4_ID, { allow_google_signals: false, allow_ad_personalization_signals: false }); script('https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(CONFIG.GA4_ID)); }
  }
  function loadMarketing() {
    if (loaded.marketing || !CONFIG.META_PIXEL_ID) return; loaded.marketing = true;
    var f = w;
    if (!f.fbq) { var n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); }; if (!f._fbq) f._fbq = n; n.push = n; n.loaded = true; n.version = '2.0'; n.queue = []; script('https://connect.facebook.net/en_US/fbevents.js'); }
    w.fbq('init', CONFIG.META_PIXEL_ID); w.fbq('track', 'PageView');
  }

  var prev = null;
  function apply(c) {
    gtag('consent', 'update', {
      analytics_storage: c.analytics ? 'granted' : 'denied',
      ad_storage: c.marketing ? 'granted' : 'denied', ad_user_data: c.marketing ? 'granted' : 'denied', ad_personalization: c.marketing ? 'granted' : 'denied',
      functionality_storage: c.functional ? 'granted' : 'denied', personalization_storage: c.functional ? 'granted' : 'denied'
    });
    var revoked = prev && ((prev.analytics && !c.analytics) || (prev.marketing && !c.marketing));
    if (c.analytics) loadAnalytics();
    if (c.marketing) loadMarketing();
    if (w.fbq && !c.marketing) { try { w.fbq('consent', 'revoke'); } catch (e) {} }
    // Scripts that are already running cannot be unloaded: reload so a withdrawal takes full effect.
    if ((revoked && (loaded.analytics || loaded.marketing)) ) location.reload();
    prev = c;
  }

  // 3. UI ------------------------------------------------------------------
  var css = '.aac,.aac *{box-sizing:border-box}.aac{font:400 13px/1.5 Inter,system-ui,sans-serif!important;color:#334155}' +
    '.aac-bar{position:fixed;z-index:2147483000;left:0;right:0;bottom:0;background:#fff;border-top:1px solid #E5E9F0;box-shadow:0 -8px 30px -12px rgba(18,23,38,.25);padding:18px clamp(16px,3vw,40px);display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap}.aac-bar .aac-txt{flex:1 1 420px;max-width:860px}' +
    '.aac h2{font:600 18px/1.3 Poppins,system-ui,sans-serif!important;color:#121726!important;margin:0 0 4px!important;padding:0!important;letter-spacing:0!important}' +
    '.aac p{font-size:13px!important;line-height:1.5!important;margin:0 0 10px!important;color:#334155!important}.aac a{color:#D92D35!important;text-decoration:underline}' +
    '.aac-row{display:flex;flex-wrap:wrap;gap:8px}.aac-b{flex:1 1 120px;min-height:40px;border-radius:6px;border:1.5px solid #C92636;background:#fff;color:#B81F30;font:600 14px Poppins,system-ui,sans-serif!important;cursor:pointer;padding:8px 16px;margin:0}.aac-b[data-a=accept]{background:#C92636;color:#fff}.aac-b[data-a=accept]:hover{background:#D12C3D}.aac-bar .aac-row{flex:0 0 auto;flex-wrap:nowrap}.aac-bar .aac-b{flex:0 0 auto;min-width:150px}@media(max-width:760px){.aac-bar .aac-row{flex-wrap:wrap;width:100%}.aac-bar .aac-b{flex:1 1 40%;min-width:0;min-height:38px;padding:6px 8px;font-size:13px!important}.aac-bar .aac-b[data-a=accept]{flex-basis:100%}.aac-bar{padding:14px 16px;gap:12px}.aac h2{font-size:16px!important}}' +
    '.aac-b:hover{background:#F6F8FC}.aac-b:focus-visible,.aac-sw input:focus-visible{outline:3px solid #EF3A42;outline-offset:2px}' +
    '.aac-ov{position:fixed;inset:0;z-index:2147483001;background:rgba(18,23,38,.55);display:flex;align-items:center;justify-content:center;padding:12px}' +
    '.aac-dlg{background:#fff;border-radius:20px;max-width:520px;width:100%;max-height:92vh;overflow:auto;padding:20px}' +
    '.aac-cat{border:1px solid #E5E9F0;border-radius:14px;padding:10px 14px;margin:0 0 8px}.aac-cat b{color:#121726;font-weight:600;font-size:13px}.aac-cat p{margin:3px 0 0!important;font-size:12px!important}' +
    '.aac-sw{display:flex;justify-content:space-between;align-items:center;gap:12px}.aac-sw input{width:20px;height:20px;accent-color:#EF3A42}' +
        '@media(max-width:600px){.aac-bar{padding:10px 12px!important;gap:6px!important}.aac h2{font-size:14px!important;margin:0 0 2px!important}.aac-bar p{font-size:12px!important;line-height:1.4!important;margin:0 0 8px!important}.aac-more{display:none}.aac-bar .aac-row{flex-wrap:nowrap!important;gap:6px}.aac-bar .aac-b,.aac-bar .aac-b[data-a=accept]{flex:1 1 0!important;min-width:0;min-height:40px;padding:4px 6px;font-size:12px!important;line-height:1.2}}' +
    '@media(prefers-reduced-motion:no-preference){.aac-bar{animation:aacup .25s ease-out}@keyframes aacup{from{opacity:0;transform:translateY(12px)}}}' +
    '@media print{.aac-bar,.aac-ov{display:none!important}}';
  var CATS = [
    ['essential', 'Essential', 'Needed to run the site and remember this choice. Always on. Includes the anti-spam checks on our forms.', true],
    ['functional', 'Functional', 'Remember optional preferences. We do not currently use any functional cookies or storage.', false],
    ['analytics', 'Analytics', 'Help us understand how fast and how well the site works (Vercel Speed Insights' + (CONFIG.GA4_ID || [].concat(CONFIG.GTM_ID || []).length ? ', Google Analytics / Tag Manager' : '') + '). Off unless you allow it.', false],
    ['marketing', 'Marketing', CONFIG.META_PIXEL_ID ? 'Measure our advertising (Meta Pixel). Off unless you allow it.' : 'We do not currently use marketing cookies. This switch is ready for if we ever do, and nothing is loaded without it.', false]
  ];
  var bar, ov, lastFocus;

  function el(t, a, h) { var e = d.createElement(t); for (var k in a) e.setAttribute(k, a[k]); if (h) e.innerHTML = h; return e; }
  function ensureStyle() { if (!d.getElementById('aac-style')) { var s = el('style', { id: 'aac-style' }); s.textContent = css; d.head.appendChild(s); } }
  function close(node) { if (node && node.parentNode) node.parentNode.removeChild(node); }
  function choose(p) { var c = write(p); close(bar); close(ov); bar = ov = null; apply(c); if (lastFocus && lastFocus.focus) lastFocus.focus(); }

  function showBar() {
    ensureStyle(); if (bar) return;
    bar = el('div', { class: 'aac aac-bar', role: 'region', 'aria-label': 'Cookie consent' },
      '<div class="aac-txt"><h2>This website uses cookies</h2><p>We use essential storage to run this site. With your permission we also measure site performance. <span class="aac-more">Nothing optional loads until you allow it, and you can keep browsing whichever you choose. </span><a href="/privacy-policy#cookies">Privacy Policy</a></p></div>' +
      '<div class="aac-row"><button type="button" class="aac-b" data-a="reject">Reject non-essential</button><button type="button" class="aac-b" data-a="manage">Cookies settings</button><button type="button" class="aac-b" data-a="accept">Accept all cookies</button></div>');
    bar.addEventListener('click', function (e) {
      var a = e.target.getAttribute && e.target.getAttribute('data-a');
      if (a === 'accept') choose({ functional: 1, analytics: 1, marketing: 1 });
      else if (a === 'reject') choose({});
      else if (a === 'manage') openPrefs();
    });
    d.body.appendChild(bar);
  }

  function openPrefs() {
    ensureStyle(); if (ov) return;
    lastFocus = d.activeElement;
    var cur = read() || {};
    var rows = CATS.map(function (c) {
      return '<div class="aac-cat"><label class="aac-sw"><b>' + c[1] + '</b><input type="checkbox" data-c="' + c[0] + '"' + (c[3] ? ' checked disabled' : (cur[c[0]] ? ' checked' : '')) + ' aria-label="' + c[1] + ' cookies"></label><p>' + c[2] + '</p></div>';
    }).join('');
    ov = el('div', { class: 'aac aac-ov' });
    var dlg = el('div', { class: 'aac-dlg', role: 'dialog', 'aria-modal': 'true', 'aria-labelledby': 'aac-t' },
      '<h2 id="aac-t">Cookie preferences</h2><p>Choose which optional technologies we may use. You can change this at any time from the “Cookie Preferences” link in the footer. <a href="/privacy-policy#cookies">Details</a></p>' + rows +
      '<div class="aac-row"><button type="button" class="aac-b" data-a="reject">Reject non-essential</button><button type="button" class="aac-b" data-a="save">Save preferences</button><button type="button" class="aac-b" data-a="accept">Accept all</button></div>');
    ov.appendChild(dlg);
    ov.addEventListener('click', function (e) {
      if (e.target === ov) { if (read()) { close(ov); ov = null; } return; }
      var a = e.target.getAttribute && e.target.getAttribute('data-a');
      if (a === 'accept') choose({ functional: 1, analytics: 1, marketing: 1 });
      else if (a === 'reject') choose({});
      else if (a === 'save') { var p = {}; [].forEach.call(dlg.querySelectorAll('input[data-c]'), function (i) { p[i.getAttribute('data-c')] = i.checked; }); choose(p); }
    });
    ov.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && read()) { close(ov); ov = null; if (lastFocus) lastFocus.focus(); }
      if (e.key === 'Tab') {   // keep focus inside the dialog
        var f = [].filter.call(dlg.querySelectorAll('button,input:not([disabled])'), function (x) { return x.offsetParent !== null; });
        if (!f.length) return; var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && d.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && d.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
    d.body.appendChild(ov);
    dlg.querySelector('input:not([disabled]),button').focus();
  }

  // Any element with data-cookie-prefs opens the preferences (its href is a working fallback).
  d.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('[data-cookie-prefs]');
    if (t) { e.preventDefault(); openPrefs(); }
  });

  // Public API used by the enquiry form.
  var suppressed = false;
  w.AAConsent = {
    open: openPrefs,
    get: function () { return read(); },
    // Under-18 enquiries: never fire conversion or advertising events for them.
    suppressTracking: function (on) { suppressed = !!on; },
    track: function (name, data) {
      if (suppressed) return;
      var c = read(); if (!c) return;
      if (c.analytics) { w.dataLayer.push({ event: name, service: data && data.service }); if (w.gtag) w.gtag('event', name); }
      if (c.marketing && w.fbq) w.fbq('track', 'Lead');
    }
  };

  function init() {
    var c = read();
    if (c) apply(c); else showBar();
  }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', init); else init();
})();
