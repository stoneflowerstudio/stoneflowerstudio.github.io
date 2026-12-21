/* Stone Flower Studio — Danik's cabinet: messages from the site and feedback from the app.
   Sign-in by an e-mail link (Supabase Auth); the database lets in only addresses in public.admins.
   Everything from visitors is shown with textContent, never as HTML. */
(function () {
  var URL_ = 'https://pkrdecwzndywlpqwphgh.supabase.co';
  var KEY = 'sb_publishable_PZ82JMWD1J8S5qBLuPCu_Q_eYM2qfTh';   // public key: what it may do is decided by RLS
  var STORE = 'sfs-admin-session';
  var $ = function (id) { return document.getElementById(id); };
  var session = null, tab = 'site', filter = 'new', data = { site: [], app: [] };

  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  function save(s) { session = s; try { s ? localStorage.setItem(STORE, JSON.stringify(s)) : localStorage.removeItem(STORE); } catch (e) {} }
  function fromAuth(j) { return { access_token: j.access_token, refresh_token: j.refresh_token, expires_at: j.expires_at || Math.floor(Date.now() / 1000) + (+j.expires_in || 3600) }; }

  function auth(path, body) {
    return fetch(URL_ + '/auth/v1/' + path, { method: 'POST', headers: { apikey: KEY, 'content-type': 'application/json' }, body: JSON.stringify(body) })
      .then(function (r) { return r.json().then(function (j) { if (!r.ok) throw new Error(j.msg || j.error_description || j.message || r.status); return j; }); });
  }
  function fresh() {
    if (!session) return Promise.reject(new Error('signed out'));
    if (session.expires_at - 60 > Date.now() / 1000) return Promise.resolve(session);
    return auth('token?grant_type=refresh_token', { refresh_token: session.refresh_token }).then(function (j) { save(fromAuth(j)); return session; });
  }
  function api(method, path, body, extra) {
    return fresh().then(function (s) {
      var h = { apikey: KEY, authorization: 'Bearer ' + s.access_token, 'content-type': 'application/json' };
      for (var k in extra || {}) h[k] = extra[k];
      return fetch(URL_ + path, { method: method, headers: h, body: body ? JSON.stringify(body) : undefined });
    }).then(function (r) {
      if (r.status === 401) { save(null); render(); throw new Error('signed out'); }
      if (!r.ok) return r.text().then(function (t) { throw new Error(t || r.status); });
      return r.status === 204 ? null : r.json();
    });
  }

  function view(name) { ['signin', 'sent', 'denied', 'cabinet'].forEach(function (v) { $(v).hidden = v !== name; }); }
  function note(text) { var n = $('note'); n.textContent = text || ''; n.hidden = !text; }

  // ---- sign-in
  $('signin-form').addEventListener('submit', function (e) {
    e.preventDefault();
    var email = $('email').value.trim(), btn = e.target.querySelector('button');
    btn.disabled = true; note('');
    auth('otp?redirect_to=' + encodeURIComponent(location.origin + location.pathname), { email: email, create_user: false })
      .then(function () { $('sent-to').textContent = email; view('sent'); },
            function (err) { note('Не получилось отправить ссылку: ' + err.message); })
      .then(function () { btn.disabled = false; });
  });
  $('signout').addEventListener('click', function () {
    var s = session; save(null); render();
    if (s) fetch(URL_ + '/auth/v1/logout', { method: 'POST', headers: { apikey: KEY, authorization: 'Bearer ' + s.access_token } });
  });
  $('signout2').addEventListener('click', function () { $('signout').click(); });

  // ---- tabs and filter
  document.querySelectorAll('[data-tab]').forEach(function (b) { b.addEventListener('click', function () { tab = b.getAttribute('data-tab'); draw(); }); });
  document.querySelectorAll('[data-filter]').forEach(function (b) { b.addEventListener('click', function () { filter = b.getAttribute('data-filter'); draw(); }); });
  $('reload').addEventListener('click', function () { load(); });

  function load() {
    note('');
    return Promise.all([
      api('GET', '/rest/v1/site_messages?select=*&order=created_at.desc&limit=500'),
      api('GET', '/rest/v1/feedback?select=id,created_at,text,app_version,device,android,lang,install_id,shot,status,note&order=created_at.desc&limit=500')
    ]).then(function (r) { data.site = r[0]; data.app = r[1]; draw(); }, function (err) { if (err.message !== 'signed out') note('Не загрузилось: ' + err.message); });
  }

  function when(iso) { return new Date(iso).toLocaleString('ru-RU', { day: 'numeric', month: 'long', hour: '2-digit', minute: '2-digit' }); }

  function setStatus(kind, row, status) {
    var table = kind === 'site' ? 'site_messages' : 'feedback';
    api('PATCH', '/rest/v1/' + table + '?id=eq.' + row.id, { status: status }, { prefer: 'return=minimal' })
      .then(function () { row.status = status; draw(); }, function (err) { note('Не сохранилось: ' + err.message); });
  }
  function remove(kind, row) {
    if (!confirm('Удалить сообщение #' + row.id + ' насовсем?')) return;
    var table = kind === 'site' ? 'site_messages' : 'feedback';
    api('DELETE', '/rest/v1/' + table + '?id=eq.' + row.id, null, { prefer: 'return=minimal' })
      .then(function () { data[kind] = data[kind].filter(function (r) { return r !== row; }); draw(); }, function (err) { note('Не удалилось: ' + err.message); });
  }
  function openShot(row) {
    var win = window.open('', '_blank');
    api('POST', '/storage/v1/object/sign/feedback-shots/' + encodeURIComponent(row.shot), { expiresIn: 300 })
      .then(function (j) { if (win) win.location = URL_ + '/storage/v1' + j.signedURL; }, function (err) { if (win) win.close(); note('Скриншот не открылся: ' + err.message); });
  }

  function card(kind, row) {
    var c = el('article', 'msg card' + (row.status === 'new' ? ' is-new' : ''));
    var head = el('div', 'msg-head');
    head.appendChild(el('b', null, kind === 'site' ? (row.name || row.email) : 'Отзыв #' + row.id));
    head.appendChild(el('span', 'muted', when(row.created_at)));
    var pills = el('span', 'msg-pills');
    (kind === 'site' ? [row.topic, row.app, row.lang] : [row.app_version, row.device, row.android && 'Android ' + row.android, row.lang])
      .filter(Boolean).forEach(function (t) { pills.appendChild(el('span', 'pill', t)); });
    head.appendChild(pills);
    c.appendChild(head);
    if (kind === 'site') c.appendChild(el('div', 'muted small', row.email));
    else c.appendChild(el('div', 'muted small', 'Установка: ' + row.install_id));
    c.appendChild(el('p', 'msg-text', row.text));
    var acts = el('div', 'msg-acts');
    var btn = function (label, fn, cls) { var b = el('button', 'btn line small ' + (cls || ''), label); b.type = 'button'; b.addEventListener('click', fn); acts.appendChild(b); };
    if (kind === 'site') {
      var a = el('a', 'btn acc small', 'Ответить');
      a.href = 'mailto:' + row.email + '?subject=' + encodeURIComponent('Re: ' + (row.topic || 'Stone Flower Studio')) +
        '&body=' + encodeURIComponent('\n\n> ' + row.text.split('\n').join('\n> '));
      acts.appendChild(a);
    }
    if (kind === 'app' && row.shot) btn('Скриншот', function () { openShot(row); });
    if (row.status !== 'done') btn('Готово', function () { setStatus(kind, row, 'done'); });
    if (row.status === 'new') btn('Прочитано', function () { setStatus(kind, row, 'seen'); });
    if (row.status !== 'new') btn('Вернуть в новые', function () { setStatus(kind, row, 'new'); });
    btn('Удалить', function () { remove(kind, row); }, 'danger');
    c.appendChild(acts);
    return c;
  }

  function draw() {
    var count = function (k) { return data[k].filter(function (r) { return r.status === 'new'; }).length; };
    document.querySelectorAll('[data-tab]').forEach(function (b) {
      var k = b.getAttribute('data-tab'), n = count(k);
      b.classList.toggle('on', k === tab);
      b.querySelector('.n').textContent = n ? n : '';
    });
    document.querySelectorAll('[data-filter]').forEach(function (b) { b.classList.toggle('on', b.getAttribute('data-filter') === filter); });
    var list = $('list'); list.textContent = '';
    var rows = data[tab].filter(function (r) { return filter === 'all' || (filter === 'new' ? r.status === 'new' : r.status !== 'done'); });
    if (!rows.length) list.appendChild(el('p', 'muted empty', filter === 'new' ? 'Новых сообщений нет.' : 'Здесь пусто.'));
    rows.forEach(function (r) { list.appendChild(card(tab, r)); });
  }

  function render() {
    if (!session) { view('signin'); return; }
    api('POST', '/rest/v1/rpc/is_admin', {}).then(function (ok) {
      if (!ok) { view('denied'); return; }
      view('cabinet'); load();
    }, function (err) { if (err.message !== 'signed out') { view('signin'); note('Вход не удался: ' + err.message); } });
  }

  // Back from the e-mail link: the tokens (or an error) come in the address after #.
  var h = new URLSearchParams(location.hash.slice(1));
  if (h.get('access_token')) save(fromAuth({ access_token: h.get('access_token'), refresh_token: h.get('refresh_token'), expires_at: +h.get('expires_at'), expires_in: h.get('expires_in') }));
  else { try { session = JSON.parse(localStorage.getItem(STORE) || 'null'); } catch (e) { session = null; } }
  if (location.hash) history.replaceState(null, '', location.pathname);
  render();
  if (h.get('error_description')) note('Ссылка не сработала: ' + h.get('error_description') + '. Попросите новую.');
})();
