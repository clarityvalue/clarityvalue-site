/* Clarity Value site shell: shared nav + footer, product-screen scaling, tabs, reveal. */
(function () {
  var SUN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4" fill="currentColor" stroke="none"/><line x1="12" y1="6" x2="12" y2="2.5"/><line x1="15" y1="6.8" x2="16.75" y2="3.77"/><line x1="17.2" y1="9" x2="20.23" y2="7.25"/><line x1="18" y1="12" x2="21.5" y2="12"/><line x1="17.2" y1="15" x2="20.23" y2="16.75"/><line x1="15" y1="17.2" x2="16.75" y2="20.23"/><line x1="12" y1="18" x2="12" y2="21.5"/><line x1="9" y1="17.2" x2="7.25" y2="20.23"/><line x1="6.8" y1="15" x2="3.77" y2="16.75"/><line x1="6" y1="12" x2="2.5" y2="12"/><line x1="6.8" y1="9" x2="3.77" y2="7.25"/><line x1="9" y1="6.8" x2="7.25" y2="3.77"/></svg>';
  var ARROW = '<svg viewBox="0 0 14 14" fill="none" aria-hidden="true"><path d="M2 7h10M8 3l4 4-4 4" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  var GROUPS = [
    ['Community development', [
      ['/land-management', 'Permitting and inspections', 'Applications, reviews, fees, inspections'],
      ['/plan-review', 'Plan review', 'Markup and comment letters'],
      ['/licensing', 'Licensing', 'Business licenses and renewals'],
      ['/record-requests', 'Records requests', 'Intake, review and response'],
      ['/311', 'Service requests and code cases', 'Complaints, notices, reinspection']]],
    ['Revenue', [
      ['/billing', 'Billing and receivables', 'Accounts, invoices, payments'],
      ['/utility-billing', 'Utility billing', 'Meters, reads, tiered rates'],
      ['/payments', 'Card payments', 'Checkout through your own provider']]],
    ['Finance', [
      ['/finance', 'General ledger, payables and budget', 'Funds, journals, bank matching'],
      ['/procurement', 'Procurement and contracts', 'Bids, scoring, purchase orders']]],
    ['Administration', [
      ['/human-resources', 'HR', 'Employees, jobs, certifications'],
      ['/records-management', 'Records management', 'Retention, holds, destruction'],
      ['/reports', 'Reporting', 'Charts, exports, scheduled delivery'],
      ['/platform', 'Platform and security', 'Sign-in, roles, audit trail, API'],
      ['/ai', 'AI', 'Drafts for staff to review']]]
  ];
  function nav() {
    var cols = GROUPS.map(function (g) {
      return '<div class="dd-col"><h4>' + g[0] + '</h4>' + g[1].map(function (l) {
        return '<a href="' + l[0] + '">' + l[1] + '<small>' + l[2] + '</small></a>';
      }).join('') + '</div>';
    }).join('');
    return '<header class="nav"><div class="wrap">' +
      '<a class="brand" href="/" aria-label="Clarity Value home">' + SUN + '<span>Clarity Value</span></a>' +
      '<button class="nav-toggle" type="button" aria-expanded="false">Menu</button>' +
      '<nav class="nav-links" aria-label="Main">' +
      '<a href="/#platform">Platform</a>' +
      '<div class="dd"><button type="button" aria-expanded="false">Solutions <svg width="10" height="10" viewBox="0 0 10 10" fill="none" aria-hidden="true"><path d="M2.5 4l2.5 2.5L7.5 4" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button><div class="dd-panel">' + cols + '</div></div>' +
      '<a href="/how-cities-start">How agencies get started</a>' +
      '<a href="/#customers">Customers</a>' +
      '<a class="nav-walk" href="/contacts">Request a walkthrough</a>' +
      '</nav>' +
      '<a class="cbtn primary" href="/contacts">Request a walkthrough ' + ARROW + '</a>' +
      '</div></header>';
  }
  function foot() {
    var cols = GROUPS.map(function (g) {
      return '<div><h4>' + g[0] + '</h4>' + g[1].map(function (l) { return '<a href="' + l[0] + '">' + l[1] + '</a>'; }).join('') + '</div>';
    }).join('');
    return '<footer class="foot"><div class="wrap"><div><a class="brand" href="/">' + SUN + '<span>Clarity Value</span></a>' +
      '<p style="margin-top:14px;max-width:30ch">One system for city, county and state government.</p>' +
      '<a href="/contacts" style="margin-top:14px">Request a walkthrough</a><a href="mailto:crobiou@clarityvalue.co">crobiou@clarityvalue.co</a></div>' + cols +
      '<svg class="seal" viewBox="0 0 120 120" aria-hidden="true"><defs><path id="sealp" d="M60 60 m-44 0 a44 44 0 1 1 88 0 a44 44 0 1 1 -88 0"/></defs><circle cx="60" cy="60" r="57" fill="none" stroke="currentColor" stroke-width="1"/><circle cx="60" cy="60" r="53.5" fill="none" stroke="currentColor" stroke-width=".5"/><circle cx="60" cy="60" r="33" fill="none" stroke="currentColor" stroke-width=".5"/><text font-family="Roboto Mono,monospace" font-size="8.2" letter-spacing="2.6" fill="currentColor"><textPath href="#sealp">CLARITY VALUE · MIAMI · ONE SYSTEM · </textPath></text><g transform="translate(60 60)" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle r="8" fill="currentColor" stroke="none"/>' + [0,45,90,135,180,225,270,315].map(function(d){return '<line x1="0" y1="-13" x2="0" y2="-21" transform="rotate('+d+')"/>';}).join('') + '</g></svg>' +
      '<div class="legal"><span>© ' + new Date().getFullYear() + ' Clarity Value <i class="colo">Set in Public Sans and Roboto Mono</i></span><span><a href="/privacy-policy">Privacy</a><a href="/terms-of-use">Terms</a></span></div></div></footer>';
  }
  /* the build bakes the shell into each page; without it, draw it here */
  document.documentElement.classList.add('js');
  document.querySelectorAll('[data-slot="nav"]').forEach(function (el) { el.outerHTML = el.innerHTML.trim() || nav(); });
  document.querySelectorAll('[data-slot="footer"]').forEach(function (el) { el.outerHTML = el.innerHTML.trim() || foot(); });

  var navEl = document.querySelector('.nav');
  if (navEl) {
    var dd = navEl.querySelector('.dd'), ddb = dd.querySelector('button'), tg = navEl.querySelector('.nav-toggle');
    ddb.addEventListener('click', function (e) { e.stopPropagation(); var o = dd.classList.toggle('open'); ddb.setAttribute('aria-expanded', o); });
    document.addEventListener('click', function (e) { if (!dd.contains(e.target)) { dd.classList.remove('open'); ddb.setAttribute('aria-expanded', false); } });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { dd.classList.remove('open'); ddb.setAttribute('aria-expanded', false); navEl.classList.remove('open'); tg.setAttribute('aria-expanded', false); } });
    tg.addEventListener('click', function () { var o = navEl.classList.toggle('open'); tg.setAttribute('aria-expanded', o); });
  }

  /* product screens are drawn at a fixed native width and scaled to fit */
  function fit() {
    var phone = window.matchMedia('(max-width:820px)').matches;
    document.querySelectorAll('.cvs .shot').forEach(function (shot) {
      var ui = shot.querySelector('.ui.zw'); if (!ui) return;
      if (!ui.dataset.w) { ui.dataset.w = parseFloat(ui.style.width) || 1180; }
      var w = +ui.dataset.w, hasSide = !!ui.querySelector('.side');
      var crop = !!shot.closest('.crop');
      if (crop) { var cw = hasSide ? w - 208 : w; ui.style.width = cw + 'px'; ui.style.zoom = shot.clientWidth / cw; }
      else if (phone) { var nw = hasSide ? w - 208 : w; ui.style.width = nw + 'px'; ui.style.zoom = Math.max(shot.clientWidth / nw, 0.62); }
      else { ui.style.width = w + 'px'; ui.style.zoom = shot.clientWidth / w; }
    });
  }
  fit(); window.addEventListener('resize', fit); window.addEventListener('load', fit);

  /* tabs */
  document.querySelectorAll('[data-tabs]').forEach(function (root) {
    var tabs = [].slice.call(root.querySelectorAll('[role="tab"]'));
    function pick(t, focus) {
      tabs.forEach(function (x) {
        var on = x === t; x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1;
        document.getElementById(x.getAttribute('aria-controls')).hidden = !on;
      });
      if (focus) t.focus(); fit();
    }
    /* panels ship visible; the tabbed view starts here */
    pick(tabs.filter(function (x) { return x.getAttribute('aria-selected') === 'true'; })[0] || tabs[0]);
    /* autoplay: advances while on screen, stops for good once the visitor takes over */
    var dur = +root.dataset.autoplay || 0, timer = null, stage = root.closest('.stage') || root;
    var calm = window.matchMedia('(prefers-reduced-motion:reduce)').matches;
    function stop() { clearInterval(timer); timer = null; stage.removeAttribute('data-playing'); }
    function play() {
      if (!dur || calm || timer) return;
      stage.style.setProperty('--dur', dur + 'ms'); stage.setAttribute('data-playing', '');
      timer = setInterval(function () {
        var i = tabs.findIndex(function (x) { return x.getAttribute('aria-selected') === 'true'; });
        pick(tabs[(i + 1) % tabs.length]);
      }, dur);
    }
    if (dur && !calm && 'IntersectionObserver' in window) {
      var seen = new IntersectionObserver(function (es) { es.forEach(function (e) { if (dur) { e.isIntersecting ? play() : stop(); } }); }, { threshold: 0.25 });
      seen.observe(root);
      ['pointerdown', 'keydown', 'focusin'].forEach(function (ev) { root.addEventListener(ev, function (e) { if (e.isTrusted) { dur = 0; stop(); } }); });
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { pick(t); });
      t.addEventListener('keydown', function (e) {
        var d = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
        if (e.key === 'Home') { e.preventDefault(); pick(tabs[0], true); }
        else if (e.key === 'End') { e.preventDefault(); pick(tabs[tabs.length - 1], true); }
        else if (d) { e.preventDefault(); pick(tabs[(i + d + tabs.length) % tabs.length], true); }
      });
    });
  });

  /* reveal on scroll */
  var rv = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window && rv.length) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -8% 0px' });
    rv.forEach(function (el) { io.observe(el); });
  } else { rv.forEach(function (el) { el.classList.add('is-in'); }); }
})();

/* the plan sheet draws itself, once, when the stage first comes into view */
(function () {
  var sheet = document.querySelector('.stage svg.sheet');
  if (!sheet || window.matchMedia('(prefers-reduced-motion:reduce)').matches || !('IntersectionObserver' in window)) return;
  var marks = sheet.querySelectorAll('line,path,circle,rect[fill="none"],polyline');
  marks.forEach(function (el, i) {
    if (el.closest('defs')) return;
    el.setAttribute('pathLength', '1');
    el.style.strokeDasharray = '1';
    el.style.strokeDashoffset = '1';
    el.style.transition = 'stroke-dashoffset 1.1s cubic-bezier(.2,.7,.2,1) ' + (120 + i * 9) + 'ms';
  });
  var labels = sheet.querySelectorAll('text');
  labels.forEach(function (el, i) { el.style.opacity = '0'; el.style.transition = 'opacity .5s ease ' + (700 + i * 8) + 'ms'; });
  var io = new IntersectionObserver(function (es) {
    if (!es[0].isIntersecting) return;
    io.disconnect();
    requestAnimationFrame(function () {
      marks.forEach(function (el) { el.style.strokeDashoffset = '0'; });
      labels.forEach(function (el) { el.style.opacity = '1'; });
    });
    setTimeout(function () { marks.forEach(function (el) { el.style.strokeDasharray = ''; el.style.strokeDashoffset = ''; el.style.transition = ''; el.removeAttribute('pathLength'); }); }, 4200);
  }, { threshold: 0.2 });
  io.observe(sheet);
})();
/* nav hairline turns gold once the page has scrolled */
(function () { var n = document.querySelector('.nav'); if (!n) return; var f = function () { n.classList.toggle('scrolled', window.scrollY > 8); }; f(); window.addEventListener('scroll', f, { passive: true }); })();

/* carry ?topic= from a solution page into the walkthrough request */
(function () { var f = document.querySelector('form[name="demo-request"] input[name="topic"]'); if (!f) return; var m = /[?&]topic=([a-z0-9-]{1,40})/i.exec(location.search); if (m) f.value = m[1]; })();
