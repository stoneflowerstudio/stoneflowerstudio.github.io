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
  var form = document.querySelector('form.contact');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var v = function (n) { var el = form.elements[n]; return el ? el.value.trim() : ''; };
    var subject = '[' + v('topic') + ' · ' + v('app') + '] ' + (v('name') || '');
    var body = v('message') + '\n\n— ' + v('name') + (v('email') ? ' <' + v('email') + '>' : '');
    location.href = 'mailto:' + form.getAttribute('data-to') + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
  });
  document.querySelectorAll('[data-topic]').forEach(function (a) {
    a.addEventListener('click', function () { var s = form && form.elements.topic; if (s) s.value = a.getAttribute('data-topic'); });
  });
})();
