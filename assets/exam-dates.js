/* Switches exam date texts by themselves once an exam's last day has passed (Indian time).
   The same switch is made when the site is built, so this only matters between deploys. */
(function () {
  var els = document.querySelectorAll('[data-ed]');
  if (!els.length) return;
  var today = new Date(Date.now() + 5.5 * 3600e3).toISOString().slice(0, 10);
  [].forEach.call(els, function (el) {
    el.textContent = el.getAttribute('data-ed') < today ? el.getAttribute('data-after') : el.getAttribute('data-before');
  });
})();
