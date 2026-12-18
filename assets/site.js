/* Latin Link: small progressive enhancements.
   GA4 loads only when assets/analytics.js sets a real G- measurement ID. */
(function () {
  var d = document;
  d.documentElement.classList.remove('no-js');

  /* Mobile navigation */
  var toggle = d.querySelector('.nav-t');
  var nav = d.getElementById('nav');
  function closeNav() { if (!toggle) return; toggle.setAttribute('aria-expanded', 'false'); nav.classList.remove('open'); }
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      var open = toggle.getAttribute('aria-expanded') === 'true';
      toggle.setAttribute('aria-expanded', String(!open));
      nav.classList.toggle('open', !open);
    });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) closeNav(); });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('open')) { closeNav(); toggle.focus(); } });
  }


  /* Mega-menus (click/tap; hover and focus handled in CSS on desktop) */
  var megas = d.querySelectorAll('.mega-t');
  if (megas.length) {
    megas.forEach(function (mt) {
      var mg = d.getElementById(mt.getAttribute('aria-controls'));
      if (!mg) return;
      mt.addEventListener('click', function () {
        var o = mt.getAttribute('aria-expanded') === 'true';
        megas.forEach(function (other) {
          other.setAttribute('aria-expanded', 'false');
          var panel = d.getElementById(other.getAttribute('aria-controls'));
          if (panel) panel.classList.remove('open');
        });
        mt.setAttribute('aria-expanded', String(!o));
        mg.classList.toggle('open', !o);
      });
    });
    d.addEventListener('click', function (e) {
      if (e.target.closest('.has-mega')) return;
      megas.forEach(function (mt) {
        mt.setAttribute('aria-expanded', 'false');
        var panel = d.getElementById(mt.getAttribute('aria-controls'));
        if (panel) panel.classList.remove('open');
      });
    });
    d.addEventListener('keydown', function (e) {
      if (e.key !== 'Escape') return;
      megas.forEach(function (mt) {
        var panel = d.getElementById(mt.getAttribute('aria-controls'));
        if (panel && panel.classList.contains('open')) {
          mt.setAttribute('aria-expanded', 'false');
          panel.classList.remove('open');
          mt.focus();
        }
      });
    });
  }
  var hd = d.querySelector('.hd');
  if (hd) window.addEventListener('scroll', function () { hd.classList.toggle('scrolled', window.scrollY > 40); }, { passive: true });

  /* Highlight the current section in the nav, and reveal-on-scroll */
  if ('IntersectionObserver' in window) {
    var links = {};
    d.querySelectorAll('.nav-l > li > a[href^="#"]').forEach(function (a) { links[a.getAttribute('href').slice(1)] = a; });
    var so = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        var a = links[en.target.id];
        if (!a) return;
        if (en.isIntersecting) {
          Object.keys(links).forEach(function (k) { links[k].removeAttribute('aria-current'); });
          a.setAttribute('aria-current', 'true');
        }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    Object.keys(links).forEach(function (id) { var s = d.getElementById(id); if (s) so.observe(s); });

    var ro = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); ro.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    d.querySelectorAll('.rv').forEach(function (el) { ro.observe(el); });
  } else {
    d.querySelectorAll('.rv').forEach(function (el) { el.classList.add('in'); });
  }

  /* Footer year */
  var y = d.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();

  /* Quote form.
     Default: no backend. Builds a pre-filled email to the address in data-mailto.
     To switch on a form service later, set data-endpoint on the <form>:
       - Formspree: data-endpoint="https://formspree.io/f/XXXXXXX"
       - Netlify Forms: add the attribute data-netlify="true" and set data-endpoint="/" (form-name is already included).
     When data-endpoint is set, the form is POSTed there and the email fallback is used only if that fails. */
  var form = d.getElementById('quote-form');
  var status = d.getElementById('form-status');
  if (form) {

  function val(name) { var el = form.elements[name]; return el && el.value ? el.value.trim() : ''; }
  function langs() {
    var out = [];
    form.querySelectorAll('input[name="languages"]:checked').forEach(function (c) { out.push(c.value); });
    var other = val('languages_other');
    if (other) out.push(other);
    return out.join(', ');
  }
  function buildMailto() {
    var to = form.getAttribute('data-mailto');
    var company = val('company');
    var subject = 'Quote request' + (company ? ' - ' + company : '') + ' (latinlinkmedical.com)';
    var lines = [
      'Hello Latin Link team,', '',
      'I would like a quote for a translation project.', '',
      'Name: ' + val('name'),
      'Work email: ' + val('email'),
      'Company: ' + (company || '-'),
      'Languages: ' + (langs() || '-'),
      'Document type: ' + (val('doctype') || '-'),
      'Deadline: ' + (val('deadline') || '-'), '',
      'Message:', val('message') || '-', '',
      '(I will attach the source files to this email.)'
    ];
    return 'mailto:' + to + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\r\n'));
  }
  function openMail() {
    window.location.href = buildMailto();
    status.textContent = 'Your email app should now open with your request filled in. Attach your files and press send. If nothing opened, email projects@latinlink.com directly.';
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var honey = form.querySelector('input[name="_gotcha"], input[name="bot-field"]');
    if (honey && honey.value) return;
    if (!form.checkValidity()) { form.reportValidity(); return; }
    var endpoint = form.getAttribute('data-endpoint') || '';
    if (!endpoint || endpoint.indexOf('FORMSPREE_ID_TODO') !== -1) { openMail(); return; }
    var data = new FormData(form);
    data.set('languages', langs());
    status.textContent = 'Sending…';
    fetch(endpoint, { method: 'POST', body: endpoint === '/' ? new URLSearchParams(data) : data, headers: { 'Accept': 'application/json' } })
      .then(function (r) {
        if (!r.ok) throw new Error('send failed');
        form.reset();
        status.textContent = 'Thank you. The Latin Link Projects Team will reply from projects@latinlink.com.';
        if (window.llEvent) window.llEvent('generate_lead', { form_id: 'quote', page_path: location.pathname });
      })
      .catch(function () { openMail(); });
  });

  }

  /* Quick Quote posts to Formspree. Mailto is the fallback when that request fails, or when the endpoint is still the placeholder. */
  var qq = d.getElementById('quick-quote-form');
  if (qq) {
    var pageField = qq.querySelector('input[name="page"]');
    if (pageField) pageField.value = location.pathname;
    var qqStatus = d.getElementById('qq-status');
    qq.addEventListener('submit', function (e) {
      e.preventDefault();
      var honey = qq.querySelector('input[name="_gotcha"]');
      if (honey && honey.value) return;
      if (!qq.checkValidity()) { qq.reportValidity(); return; }
      var endpoint = qq.getAttribute('data-endpoint') || '';
      function qqMail() {
        var to = qq.getAttribute('data-mailto') || 'projects@latinlink.com';
        var fd = new FormData(qq);
        var langs = [];
        qq.querySelectorAll('input[name="languages"]:checked').forEach(function (c) { langs.push(c.value); });
        var lines = ['Hello Latin Link team,', '', 'Quick quote request from ' + (fd.get('page') || location.pathname), '',
          'Name: ' + (fd.get('name') || ''), 'Work email: ' + (fd.get('email') || ''), 'Company: ' + (fd.get('company') || ''),
          'Languages: ' + (langs.join(', ') || '-'), 'Document type: ' + (fd.get('doctype') || '-'), 'Deadline: ' + (fd.get('deadline') || '-')];
        var skip = {'form-name':1,'_subject':1,'page':1,'_gotcha':1,'name':1,'email':1,'company':1,'languages':1,'doctype':1,'deadline':1};
        fd.forEach(function (v, k) { if (!skip[k] && v) lines.push(k.replace(/_/g, ' ') + ': ' + v); });
        lines.push('');
        window.location.href = 'mailto:' + to + '?subject=' + encodeURIComponent(fd.get('_subject') || 'Quick quote request — latinlinkmedical.com') + '&body=' + encodeURIComponent(lines.join('\r\n'));
        if (qqStatus) qqStatus.textContent = 'Your email app should open a message to projects@latinlink.com. If it does not, email that address directly. Please do not attach confidential files until we reply.';
      }
      if (!endpoint || endpoint.indexOf('FORMSPREE_ID_TODO') !== -1) { qqMail(); return; }
      if (qqStatus) qqStatus.textContent = 'Sending…';
      fetch(endpoint, { method: 'POST', body: new FormData(qq), headers: { 'Accept': 'application/json' } })
        .then(function (r) { if (!r.ok) throw new Error('send failed'); qq.reset(); if (qqStatus) qqStatus.textContent = 'Thank you. The Latin Link Projects Team will reply from projects@latinlink.com.'; if (window.llEvent) window.llEvent('generate_lead', (function () { var fvEl = qq.querySelector('input[name="form_variant"]'); var fv = fvEl ? fvEl.value : ''; if (!fvEl) return { form_id: 'quick_quote', form_variant: 'quote', page_path: location.pathname }; if (fv === 'quote_page') return { form_id: 'quote', form_variant: 'quote_page', page_path: location.pathname }; if (fv === 'verification_free_sample') return { form_id: 'sample_verification', form_variant: 'free_sample', page_path: location.pathname }; return { form_id: 'sample_verification', form_variant: 'verification', page_path: location.pathname }; })()); })
        .catch(qqMail);
    });
  }


  /* Submit state and field error marking (14 Dec 2026). Tracking unchanged. */
  d.querySelectorAll('form#quick-quote-form, form#quote-form').forEach(function (f) {
    f.addEventListener('invalid', function (e) { if (e.target && e.target.setAttribute) e.target.setAttribute('aria-invalid', 'true'); }, true);
    f.addEventListener('input', function (e) { var t = e.target; if (t && t.getAttribute && t.getAttribute('aria-invalid') === 'true' && t.checkValidity()) t.removeAttribute('aria-invalid'); }, true);
    f.addEventListener('change', function (e) { var t = e.target; if (t && t.getAttribute && t.getAttribute('aria-invalid') === 'true' && t.checkValidity()) t.removeAttribute('aria-invalid'); }, true);
    var st = f.querySelector('.status, #form-status');
    var btn = f.querySelector('button[type="submit"]');
    if (!st || !btn || !window.MutationObserver) return;
    new MutationObserver(function () {
      var busy = st.textContent.indexOf('Sending') === 0;
      btn.disabled = busy;
      if (busy) btn.setAttribute('aria-busy', 'true'); else btn.removeAttribute('aria-busy');
    }).observe(st, { childList: true, characterData: true, subtree: true });
  });

  /* Newsletter form: same mailto pattern as the quote form, no storage on this site. */
  var news = d.getElementById('news-form');
  if (news) {
    var nstatus = d.getElementById('news-status');
    news.addEventListener('submit', function (e) {
      e.preventDefault();
      if (news.elements['bot-field'] && news.elements['bot-field'].value) return;
      if (!news.checkValidity()) { news.reportValidity(); return; }
      var to = news.getAttribute('data-mailto') || 'projects@latinlink.com';
      var name = (news.elements['name'] && news.elements['name'].value || '').trim();
      var email = (news.elements['email'] && news.elements['email'].value || '').trim();
      var org = (news.elements['organisation'] && news.elements['organisation'].value || '').trim();
      var subject = 'Insights newsletter request' + (org ? ' - ' + org : '');
      var lines = [
        'Hello Latin Link team,', '',
        'Please add me to the Latin Link insights briefing.', '',
        'Name: ' + name,
        'Work email: ' + email,
        'Organisation: ' + (org || '-')
      ];
      window.location.href = 'mailto:' + to + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(lines.join('\r\n'));
      if (nstatus) nstatus.textContent = 'Your email app should now open with the request filled in. Press send to join the briefing. If nothing opened, email projects@latinlink.com directly.';
    });
  }

  /* Theme toggle: follows the system setting until the visitor chooses; the choice is remembered in localStorage. */
  var root = d.documentElement, tt = d.querySelector('.theme-t');
  function applyTheme(mode, save) {
    root.setAttribute('data-theme', mode);
    if (save) { try { localStorage.setItem('ll-theme', mode); } catch (e) {} }
    if (tt) {
      tt.setAttribute('aria-pressed', String(mode === 'dark'));
      tt.setAttribute('aria-label', mode === 'dark' ? 'Switch to light mode' : 'Switch to dark mode');
    }
  }
  if (tt) {
    applyTheme(root.getAttribute('data-theme') === 'dark' ? 'dark' : 'light', false);
    tt.addEventListener('click', function () { applyTheme(root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark', true); });
    if (window.matchMedia) {
      var mq = window.matchMedia('(prefers-color-scheme: dark)');
      var follow = function (e) { var s = null; try { s = localStorage.getItem('ll-theme'); } catch (x) {} if (s !== 'light' && s !== 'dark') applyTheme(e.matches ? 'dark' : 'light', false); };
      if (mq.addEventListener) mq.addEventListener('change', follow);
    }
  }

  /* Services carousel: swipe on touch, click-and-drag with a mouse (only scrolls when the cards overflow, i.e. below 980px). */
  var track = d.querySelector('.scards');
  if (track && window.PointerEvent) {
    var down = false, moved = false, sx = 0, sl = 0;
    track.addEventListener('pointerdown', function (e) {
      if (e.pointerType !== 'mouse' || e.button !== 0 || track.scrollWidth <= track.clientWidth) return;
      down = true; moved = false; sx = e.clientX; sl = track.scrollLeft;
    });
    window.addEventListener('pointermove', function (e) {
      if (!down) return;
      var dx = e.clientX - sx;
      if (!moved && Math.abs(dx) > 5) { moved = true; track.classList.add('dragging'); }
      if (moved) track.scrollLeft = sl - dx;
    });
    function endDrag() { if (!down) return; down = false; track.classList.remove('dragging'); }
    window.addEventListener('pointerup', endDrag);
    window.addEventListener('pointercancel', endDrag);
    track.addEventListener('click', function (e) { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; } }, true);
  }

  /* Design refresh 2026-12: locale lens (signature interaction), card spotlight, hero drift. All progressive enhancement, no external calls. */
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Locale lens: the same clinical sentence in each target market, with the words that differ highlighted. */
  var lens = d.querySelector('[data-lens]');
  if (lens) {
    var pairs = { 'es-es': 'es-la', 'es-la': 'es-es', 'pt-pt': 'pt-br', 'pt-br': 'pt-pt' };
    var exs = [].slice.call(lens.querySelectorAll('.lens-ex')).map(function (ex) {
      var m = {};
      [].forEach.call(ex.querySelectorAll('.lens-out li'), function (li) { m[li.getAttribute('data-m')] = { t: li.textContent, label: li.getAttribute('data-label'), lang: li.getAttribute('lang') }; });
      return { name: ex.getAttribute('data-name'), src: ex.querySelector('.lens-src').textContent, m: m };
    });
    var notes = {};
    [].forEach.call(lens.querySelectorAll('.lens-notes li'), function (li) { notes[li.getAttribute('data-m')] = li.textContent; });
    var order = ['es-es', 'es-la', 'pt-pt', 'pt-br', 'fr', 'it'];
    var cur = 'es-la', exi = 0;

    var ui = d.createElement('div'); ui.className = 'lens-ui';
    var tabs = '<div class="lens-tabs" role="tablist" aria-label="Target market">' + order.map(function (k) {
      return '<button type="button" role="tab" id="lt-' + k + '" data-m="' + k + '" aria-selected="false" tabindex="-1">' + exs[0].m[k].label + '</button>';
    }).join('') + '</div>';
    var seg = '<div class="lens-seg" role="group" aria-label="Example sentence">' + exs.map(function (e, i) {
      return '<button type="button" data-i="' + i + '" aria-pressed="false">' + e.name + '</button>';
    }).join('') + '</div>';
    ui.innerHTML = '<div class="lens-bar">' + tabs + seg + '</div>' +
      '<div class="lens-stage"><div class="lens-card lens-from"><p class="lens-k">English source</p><p class="lens-t" lang="en" id="lens-src"></p></div>' +
      '<div class="lens-link" aria-hidden="true"><span></span></div>' +
      '<div class="lens-card lens-to" role="tabpanel" aria-labelledby="lt-es-la"><p class="lens-k" id="lens-k"></p><p class="lens-t" id="lens-out" aria-live="polite"></p><p class="lens-diff" id="lens-diff"></p><p class="lens-note" id="lens-note"></p></div></div>';
    lens.insertBefore(ui, lens.firstChild);
    lens.classList.add('lens-on');
    var $ = function (id) { return d.getElementById(id); };
    var panel = ui.querySelector('[role=tabpanel]');

    var diff = function (a, b) { // word-level LCS; returns flags for tokens of a that are not in b
      var A = a.split(' '), B = b.split(' '), n = A.length, m = B.length, L = [], i, j;
      for (i = 0; i <= n; i++) { L[i] = []; for (j = 0; j <= m; j++) L[i][j] = 0; }
      for (i = n - 1; i >= 0; i--) for (j = m - 1; j >= 0; j--) L[i][j] = A[i] === B[j] ? L[i + 1][j + 1] + 1 : Math.max(L[i + 1][j], L[i][j + 1]);
      var f = A.map(function () { return true; }); i = 0; j = 0;
      while (i < n && j < m) { if (A[i] === B[j]) { f[i] = false; i++; j++; } else if (L[i + 1][j] >= L[i][j + 1]) i++; else j++; }
      return { A: A, f: f };
    };
    var render = function (animate) {
      var e = exs[exi], t = e.m[cur], pair = pairs[cur], out = $('lens-out'), html = '', cnt = 0;
      $('lens-src').textContent = e.src;
      if (pair) {
        var r = diff(t.t, e.m[pair].t);
        html = r.A.map(function (w, i) { if (r.f[i]) cnt++; var s = '<span class="w' + (r.f[i] ? ' d' : '') + '" style="--i:' + i + '">' + w + '</span>'; return s; }).join(' ');
      } else {
        html = t.t.split(' ').map(function (w, i) { return '<span class="w" style="--i:' + i + '">' + w + '</span>'; }).join(' ');
      }
      out.setAttribute('lang', t.lang);
      out.innerHTML = html;
      $('lens-k').textContent = t.label;
      $('lens-diff').textContent = pair ? (cnt + ' word' + (cnt === 1 ? '' : 's') + ' differ from ' + e.m[pair].label + '.') : 'Same source, written natively for this market.';
      $('lens-note').textContent = notes[cur] || '';
      if (animate && !reduce) { out.classList.remove('go'); void out.offsetWidth; out.classList.add('go'); }
      ui.querySelectorAll('[role=tab]').forEach(function (b) { var on = b.getAttribute('data-m') === cur; b.setAttribute('aria-selected', String(on)); b.tabIndex = on ? 0 : -1; });
      ui.querySelectorAll('.lens-seg button').forEach(function (b) { b.setAttribute('aria-pressed', String(+b.getAttribute('data-i') === exi)); });
      panel.setAttribute('aria-labelledby', 'lt-' + cur);
    };
    var select = function (k, focus) { if (order.indexOf(k) < 0) return; cur = k; render(true); if (focus) $('lt-' + k).focus(); };
    ui.querySelector('.lens-tabs').addEventListener('click', function (e) { var b = e.target.closest('[role=tab]'); if (b) select(b.getAttribute('data-m')); });
    ui.querySelector('.lens-tabs').addEventListener('keydown', function (e) {
      var i = order.indexOf(cur), k = e.key;
      if (k === 'ArrowRight' || k === 'ArrowDown') i = (i + 1) % order.length;
      else if (k === 'ArrowLeft' || k === 'ArrowUp') i = (i + order.length - 1) % order.length;
      else if (k === 'Home') i = 0; else if (k === 'End') i = order.length - 1; else return;
      e.preventDefault(); select(order[i], true);
    });
    ui.querySelector('.lens-seg').addEventListener('click', function (e) { var b = e.target.closest('button'); if (b) { exi = +b.getAttribute('data-i'); render(true); } });
    d.querySelectorAll('.loc-chips a[data-m]').forEach(function (a) { a.addEventListener('click', function () { select(a.getAttribute('data-m')); }); });
    render(false);
  }

  /* Cursor spotlight on cards (fine pointers only) */
  if (window.matchMedia && matchMedia('(hover:hover) and (pointer:fine)').matches && !reduce) {
    d.addEventListener('pointermove', function (e) {
      var c = e.target.closest && e.target.closest('.scard,.who-i,.pil,.sct,.sg');
      if (!c) return;
      var r = c.getBoundingClientRect();
      c.style.setProperty('--mx', (e.clientX - r.left) + 'px');
      c.style.setProperty('--my', (e.clientY - r.top) + 'px');
    }, { passive: true });
  }

  /* Text reveal for headings and leads that start below the fold.
     The hero is left alone so the first paint is immediate. If JS or the
     observer never runs, nothing is hidden.
     Note: h2.txt-wait is hidden with clip-path: inset(0 0 100% 0). Chromium
     applies clip-path when it works out intersection, so a fully clipped
     heading never reports isIntersecting and was never revealed. Headings are
     therefore revealed from their layout box (getBoundingClientRect), which
     clip-path does not change. Scroll/resize checks and a final timer back
     this up, so no heading can stay hidden. */
  if (!reduce) {
    var pendingText = [];
    function revealText(el) {
      el.classList.add('txt-in');
      pendingText = pendingText.filter(function (x) { return x !== el; });
    }
    function textInView(el) {
      var r = el.getBoundingClientRect();
      var vh = window.innerHeight || d.documentElement.clientHeight;
      if (!r.height && !r.width) return false;
      return r.bottom > 0 && r.top < vh * 0.92;
    }
    function checkText() {
      pendingText.slice().forEach(function (el) { if (textInView(el)) revealText(el); });
      if (!pendingText.length) {
        window.removeEventListener('scroll', onTextScroll);
        window.removeEventListener('resize', onTextScroll);
      }
    }
    var textTick = false;
    function onTextScroll() {
      if (textTick) return;
      textTick = true;
      window.requestAnimationFrame(function () { textTick = false; checkText(); });
    }
    var textIo = ('IntersectionObserver' in window) ? new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        /* isIntersecting is unreliable for clipped headings, so confirm with the layout box. */
        if (!en.isIntersecting && !textInView(en.target)) return;
        revealText(en.target);
        textIo.unobserve(en.target);
      });
      if (!pendingText.length) {
        window.removeEventListener('scroll', onTextScroll);
        window.removeEventListener('resize', onTextScroll);
      }
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0 }) : null;
    d.querySelectorAll('main h2, main .lead').forEach(function (el) {
      if (el.closest('.hero')) return;
      var r = el.getBoundingClientRect();
      if (r.top > window.innerHeight * 0.92) {
        el.classList.add('txt-wait');
        pendingText.push(el);
        if (textIo) textIo.observe(el);
      }
    });
    if (pendingText.length) {
      window.addEventListener('scroll', onTextScroll, { passive: true });
      window.addEventListener('resize', onTextScroll);
      /* Last resort: reveal anything still waiting once the page has loaded. */
      window.setTimeout(function () { checkText(); }, 1500);
      window.addEventListener('load', function () { window.setTimeout(checkText, 500); });
    }
  }

  /* generate_lead and contact_email_click. No names, emails or message text. */
  window.llEvent = function (name, params) {
    var id = window.LL_GA_ID || '';
    if (!/^G-[A-Z0-9]+$/.test(id) || typeof window.gtag !== 'function') return;
    try { window.gtag('event', name, params || {}); } catch (e) {}
  };
  d.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="mailto:projects@latinlink.com"]');
    if (!a) return;
    window.llEvent('contact_email_click');
  });

  /* Hairline only. It does not cover the page, and it removes itself. */
  if (!reduce) {
    var bar = d.createElement('div');
    bar.className = 'pre';
    bar.setAttribute('aria-hidden', 'true');
    d.body.insertBefore(bar, d.body.firstChild);
    var dropBar = function () { if (bar.parentNode) bar.remove(); };
    bar.addEventListener('animationend', dropBar);
    window.setTimeout(dropBar, 700);
  }
})();
