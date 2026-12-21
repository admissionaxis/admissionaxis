/* Floating "Need help? Call now" helper (right side, appears as the visitor scrolls),
   plus instant-navigation prefetch for internal links. No cookies, no tracking of its own. */
(function () {
  'use strict';
  if (window.__aaHelper) return; window.__aaHelper = 1;
  var PHONE = '+919185159516', WA = 'https://wa.me/919185159516';
  var css = '.aah{position:fixed;right:max(14px,env(safe-area-inset-right));bottom:max(18px,env(safe-area-inset-bottom));z-index:80;display:flex;flex-direction:column;align-items:flex-end;gap:10px;' +
    'opacity:0;transform:translateY(18px) scale(.96);pointer-events:none;transition:opacity .35s ease,transform .35s cubic-bezier(.2,.8,.2,1);font-family:Inter,system-ui,sans-serif}' +
    '.aah.on{opacity:1;transform:none;pointer-events:auto}.aah.off{display:none}' +
    '.aah-b{position:absolute;right:0;bottom:calc(100% + 10px);width:max-content;max-width:230px;background:#fff;color:#121726;border:1px solid #E5E9F0;border-radius:16px 16px 4px 16px;padding:10px 30px 10px 14px;font-size:.88rem;line-height:1.35;box-shadow:0 14px 30px -14px rgba(18,23,38,.45);animation:aahIn .4s ease both}' +
    '.aah-b strong{display:block;font-weight:600}.aah-x{position:absolute;top:4px;right:4px;width:26px;height:26px;border:0;background:none;color:#64748B;font-size:18px;line-height:1;cursor:pointer;border-radius:50%}' +
    '.aah-x:hover{background:#F1F5F9}.aah-r{display:flex;align-items:center;gap:10px}' +
    '.aah a.aah-wa,.aah a.aah-call{display:inline-flex;align-items:center;justify-content:center;gap:8px;text-decoration:none;min-height:48px;border-radius:999px;font-weight:600;font-size:.95rem;box-shadow:0 14px 28px -12px rgba(18,23,38,.55);transition:transform .2s ease,filter .2s ease}' +
    '.aah a.aah-wa{width:48px;background:linear-gradient(180deg,#232C4D,#0D1222);color:#fff}' +
    '.aah a.aah-call{padding:0 18px 0 14px;background:linear-gradient(135deg,#EF3A42,#FF5E62);color:#fff}' +
    '.aah a:active{transform:scale(.96)}@media(hover:hover){.aah a:hover{filter:brightness(1.07);transform:translateY(-2px)}}' +
    '.aah a:focus-visible,.aah-x:focus-visible{outline:3px solid #121726;outline-offset:2px}.aah svg{width:20px;height:20px;fill:none;stroke:#fff;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;flex:none}' +
    '@keyframes aahIn{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}' +
    '@media(max-width:480px){.aah a.aah-call span{display:none}.aah a.aah-call{width:48px;padding:0}.aah-b{max-width:200px}}' +
    '@media(prefers-reduced-motion:reduce){.aah,.aah-b{transition:none;animation:none}}@media print{.aah{display:none!important}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  var box = document.createElement('div'); box.className = 'aah'; box.setAttribute('role', 'complementary'); box.setAttribute('aria-label', 'Need help?');
  box.innerHTML =
    '<div class="aah-b" hidden><strong>Need help?</strong>Talk to a counsellor. It is free.<button type="button" class="aah-x" aria-label="Dismiss help message">×</button></div>' +
    '<div class="aah-r"><a class="aah-wa" href="' + WA + '" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 11.5a8 8 0 0 1-11.9 7L4 20l1.5-4A8 8 0 1 1 20 11.5z"/><path d="M9 9.5c.3 2.2 2.3 4.2 4.5 4.5l1.2-1.2-1.8-1-.8.7a3.5 3.5 0 0 1-1.6-1.6l.7-.8-1-1.8z"/></svg></a>' +
    '<a class="aah-call" href="tel:' + PHONE + '" aria-label="Call Admission Axis now"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h3l1.5 4-2 1.3a10 10 0 0 0 5.2 5.2L14 12.5l4 1.5v3a2 2 0 0 1-2 2A12 12 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg><span>Call now</span></a></div>';
  function mount() { document.body.appendChild(box); update(); }
  var bubble = box.querySelector('.aah-b'), shownBubble = false;
  var seen = false; try { seen = sessionStorage.getItem('aa_help_seen') === '1'; } catch (e) {}
  box.querySelector('.aah-x').addEventListener('click', function () { bubble.hidden = true; try { sessionStorage.setItem('aa_help_seen', '1'); } catch (e) {} seen = true; });
  function track(m) { try { window.AAConsent && AAConsent.track && AAConsent.track('contact_click', { method: m }); } catch (e) {} }
  box.querySelector('.aah-call').addEventListener('click', function () { track('call'); });
  box.querySelector('.aah-wa').addEventListener('click', function () { track('whatsapp'); });

  var ticking = false;
  function blocked() { return !!document.querySelector('.aac-bar,.aac-ov,.ty-ov.on'); }   // cookie banner / dialogs / thank-you card
  function update() {
    ticking = false;
    var show = (window.scrollY || document.documentElement.scrollTop) > 320 && !blocked();
    box.classList.toggle('on', show);
    if (show && !shownBubble && !seen) { shownBubble = true; setTimeout(function () { if (box.classList.contains('on') && !seen) { bubble.hidden = false; setTimeout(function () { bubble.hidden = true; seen = true; try { sessionStorage.setItem('aa_help_seen', '1'); } catch (e) {} }, 9000); } }, 2500); }
  }
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
  new MutationObserver(update).observe(document.documentElement, { childList: true, subtree: true, attributes: true, attributeFilter: ['class'] });
  if (document.body) mount(); else document.addEventListener('DOMContentLoaded', mount);

  /* Instant navigation: prefetch an internal page as soon as the visitor shows intent. */
  var done = {};
  function prefetch(a) {
    if (!a || !a.href || a.target === '_blank' || a.origin !== location.origin) return;
    var u = a.pathname + a.search; if (u === location.pathname + location.search || done[u] || /^\/api\//.test(u)) return;
    var c = navigator.connection; if (c && (c.saveData || /2g/.test(c.effectiveType || ''))) return;
    done[u] = 1; var l = document.createElement('link'); l.rel = 'prefetch'; l.href = u; l.as = 'document'; document.head.appendChild(l);
  }
  ['pointerenter', 'touchstart', 'focusin'].forEach(function (ev) {
    document.addEventListener(ev, function (e) { var a = e.target.closest && e.target.closest('a[href]'); if (a) prefetch(a); }, { passive: true, capture: true });
  });
})();
