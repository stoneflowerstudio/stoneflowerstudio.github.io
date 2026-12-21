/* Stone Flower Studio — theme toggle and the contact form (opens the visitor's mail app until the inbox is ready). */
(function () {
  var root = document.documentElement;
  var btn = document.querySelector('.theme-btn');
  if (btn) btn.addEventListener('click', function () {
    var next = root.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
    root.setAttribute('data-theme', next);
    try { localStorage.setItem('sfs-theme', next); } catch (e) {}
    document.dispatchEvent(new Event('sfs-theme'));
  });
  // The form goes to the studio's server (function «contact»); if that fails, it offers the e-mail address.
  var form = document.querySelector('form.contact');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var v = function (n) { var el = form.elements[n]; return el ? el.value.trim() : ''; };
    var btn = form.querySelector('button[type=submit]'), status = form.querySelector('.form-status');
    var label = btn.textContent, to = form.getAttribute('data-to');
    var show = function (kind, text, withMail) {
      status.hidden = false; status.className = 'full form-status ' + kind; status.textContent = text;
      if (withMail) { var a = document.createElement('a'); a.href = 'mailto:' + to; a.textContent = ' ' + to; status.appendChild(a); }
    };
    btn.disabled = true; btn.textContent = form.getAttribute('data-sending');
    fetch(form.getAttribute('data-endpoint'), {
      method: 'POST', headers: { 'content-type': 'application/json' },
      body: JSON.stringify({ name: v('name'), email: v('email'), topic: v('topic'), app: v('app'), text: v('message'), lang: form.getAttribute('data-lang'), website: v('website') })
    }).then(function (r) {
      if (r.ok) { show('ok', form.getAttribute('data-ok')); form.elements.message.value = ''; }
      else show('bad', form.getAttribute(r.status === 429 ? 'data-limit' : 'data-err'), true);
    }, function () { show('bad', form.getAttribute('data-err'), true); })
      .then(function () { btn.disabled = false; btn.textContent = label; });
  });
  document.querySelectorAll('[data-topic]').forEach(function (a) {
    a.addEventListener('click', function () { var s = form && form.elements.topic; if (s) s.value = a.getAttribute('data-topic'); });
  });
})();
