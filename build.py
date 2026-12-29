#!/usr/bin/env python3
"""Stone Flower Studio site: static pages in English (root) and Russian (/ru/).
Edit EMAIL / UPDATED below and run: python3 build.py  (writes the .html files next to it)."""
import os

EMAIL = "troshkindv61@gmail.com"          # публичная почта поддержки
UPDATED_EN = "December 21, 2026"
UPDATED_RU = "21 декабря 2026 г."
ROOT = os.path.dirname(os.path.abspath(__file__))

SHOW_GAMES = False    # «Для своих»: включить, когда будет первая игра (APK в assets/)
SHOW_DONATE = False   # «Поддержать»: включить, когда выберем сервис донатов и кошелёк
CONTACT_URL = "https://pkrdecwzndywlpqwphgh.supabase.co/functions/v1/contact"   # функция contact (Vspomnit/server)
DONATE_URL = "#"      # ссылка на сервис донатов
CRYPTO_URL = "#"      # страница/адрес криптокошелька

SUN = '<svg class="sun" aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
MOON = '<svg class="moon" aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg>'
# runs before paint: saved theme, else the system one; marks that JS is on (for reveal effects)
HEAD_JS = "<script>(function(){var t;try{t=localStorage.getItem('sfs-theme')}catch(e){}if(!t)t=matchMedia('(prefers-color-scheme: light)').matches?'light':'dark';var r=document.documentElement;r.setAttribute('data-theme',t);r.classList.add('js')})()</script>"

T = {
 "en": dict(lang="en", home="Home", app="Vspomnit", privacy="Privacy", support="Support", other="Русский", theme="Switch theme: light or dark",
            foot="© 2026 Stone Flower Studio", prefix=""),
 "ru": dict(lang="ru", home="Главная", app="Вспомнить", privacy="Конфиденциальность", support="Поддержка", other="English", theme="Сменить тему: светлая или тёмная",
            foot="© 2026 Stone Flower Studio", prefix="ru/"),
}

def page(lang, slug, title, body, desc, navs=None, home=False):
    t = T[lang]
    depth = slug.count("/") + (1 if slug else 0) + (1 if lang == "ru" else 0)
    up = "../" * depth
    def link(s): return up + t["prefix"] + (s + "/" if s else "")
    other_lang = "ru" if lang == "en" else "en"
    other = up + T[other_lang]["prefix"] + (slug + "/" if slug else "")
    if navs is None:
        navs = "".join(f'<a href="{link(s)}"{" class=on" if s == slug else ""}>{t[k]}</a>'
                       for s, k in (("", "home"), ("vspomnit", "app"), ("privacy", "privacy"), ("support", "support")))
    flower = f'<canvas id="sfs-flower" aria-hidden="true"></canvas>' if home else ''
    html = f"""<!doctype html>
<html lang="{t['lang']}" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta name="theme-color" content="#0B0F0D">
<link rel="icon" href="{up}assets/favicon.png"><link rel="apple-touch-icon" href="{up}assets/apple-touch-icon.png">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://stoneflowerstudio.github.io/assets/og-logo.png">
<link rel="alternate" hreflang="{other_lang}" href="{other}">
{HEAD_JS}
<link rel="stylesheet" href="{up}assets/site.css"></head><body>
{flower}
<header class="top"><div class="wrap"><a class="brand" href="{link('')}"><img src="{up}assets/logo.svg" alt=""><span>Stone Flower Studio</span></a>
<nav class="main">{navs}</nav>
<button type="button" class="theme-btn" aria-label="{t['theme']}">{SUN}{MOON}</button>
<a class="lang" href="{other}">{t['other']}</a></div></header>
<div class="page">
{body.replace('{UP}', up).replace('{EMAIL}', EMAIL)}
</div>
<footer><div class="wrap"><span>{t['foot']}</span><span class="links"><a href="{link('privacy')}">{t['privacy']}</a><a href="{link('support')}">{t['support']}</a><a href="mailto:{EMAIL}">{EMAIL}</a></span></div></footer>
<script src="{up}assets/site.js"></script>{f'<script src="{up}assets/flower.js"></script>' if home else ''}
</body></html>
"""
    path = os.path.join(ROOT, t["prefix"], slug, "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(html)

# ---------- HOME ----------
ICON = {
 "heart": '<path d="M12 21s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 5.5-7 10-7 10z"/>',
 "lock": '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
 "grow": '<path d="M4 20l5-6 4 3 7-9"/><path d="M15 8h5v5"/>',
 "play": '<path d="M5 3l14 9-14 9z"/>', "square": '<rect x="4" y="4" width="16" height="16" rx="4"/>', "circle": '<circle cx="12" cy="12" r="8"/>',
 "plus": '<path d="M12 5v14M5 12h14"/>', "down": '<path d="M12 4v12M6 10l6 6 6-6M5 20h14"/>',
 "replay": '<path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5"/>',
}
def ic(n, size=28, color="var(--acc-text)"):
    return f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON[n]}</svg>'

L = {
 "ru": dict(
  eyebrow="Приложения и игры", h1="Делаем приложения, которыми пользуемся сами",
  lead="Небольшая студия. Мы делаем спокойные, надёжные вещи с душой — и в первую очередь для себя.",
  b_apps="Наши приложения", b_beta="Стать тестировщиком", replay="Вырастить цветок ещё раз",
  values=[("heart", "Для себя — значит честно", "Каждое приложение сначала нужно нам самим. Поэтому в нём нет лишнего."),
          ("lock", "Ваши данные — ваши", "Личное хранится на телефоне. Без слежки и лишних разрешений."),
          ("grow", "Растём вместе с вами", "Отзывы тестировщиков реально меняют приложения. Нас слышно — и мы слышим.")],
  n_apps="Приложения", n_beta="Бета-тест", n_fun="Для своих", n_support="Поддержать", n_contact="Связь",
  apps_h="Наши приложения", apps_p="Скоро в магазинах — выбирайте тот, которым пользуетесь.",
  app_name="Вспомнить", app_pill="бета", app_desc="Голосовые заметки, которые сами напомнят в нужный момент.",
  stores=[("play", "Скоро в", "Google Play"), ("square", "Скоро в", "AppGallery"), ("circle", "Скоро в", "RuStore")],
  next_app="Здесь появится следующее приложение. Станьте тестировщиком — узнаете первыми.",
  beta_eyebrow="В разработке", beta_h="Попробуйте раньше всех",
  beta_p="Эти приложения ещё в работе. Мы делаем их с душой и для себя. Если вам нравится то, что получается, лучшая поддержка — попробовать раньше всех и рассказать, что не так.",
  beta_app_sub="Заметки голосом и напоминания", beta_more="Подробнее о «Вспомнить»",
  fun_h="Для своих", fun_p="Игры, которые мы сделали просто из интереса или для своей компании. В магазинах их нет, юмор в них — внутренний, и не всем он будет понятен. Но если любопытно — скачивайте бесплатно и играйте.",
  shot="Кадр из игры", game="[Название игры]", game_line="[Одна строка — о чём игра]", apk="Скачать APK",
  apk_h="Как установить APK", apk_p="Android спросит разрешение на установку «из неизвестного источника» — это нормально для файлов не из магазина. Разрешите один раз для браузера, а после установки можно выключить.",
  sup_h="Поддержать студию", sup_p="Если вам нравится то, что мы делаем, и вы хотите нас поддержать, можно помочь финансово. Всё уходит на развитие: тестовые телефоны, сервер, публикацию в магазинах. Это добровольно — приложения от этого не станут для вас хуже или лучше.",
  donate="Поддержать", crypto="Криптокошелёк",
  c_h="Связаться с нами", c_p="Вопрос, идея, нашли ошибку? Напишите — мы читаем каждое сообщение и отвечаем на почту, которую вы укажете.", c_time="Обычно отвечаем в течение 1–3 дней.",
  f_name="Имя", f_name_ph="Как к вам обращаться", f_email="Почта для ответа", f_topic="Тема",
  topics=["Вопрос", "Идея", "Нашёл ошибку", "Бета-тест", "Сотрудничество"], f_app="Приложение", apps_opts=["Вспомнить", "Игры «Для своих»", "Другое"],
  f_msg="Сообщение", f_msg_ph="Расскажите подробнее", send="Отправить", sending="Отправляем…", f_note="Отправляя, вы соглашаетесь с <a href=\"privacy/#site\">политикой конфиденциальности</a>.",
  f_ok="Спасибо! Сообщение у нас — ответим на указанную почту.", f_limit="Слишком много сообщений за сегодня. Попробуйте завтра или напишите на почту:", f_err="Не получилось отправить. Напишите, пожалуйста, на почту:",
  title="Stone Flower Studio — приложения, которыми пользуемся сами", desc="Stone Flower Studio — небольшая студия: спокойные, надёжные приложения с душой."),
 "en": dict(
  eyebrow="Apps and games", h1="We make apps we use ourselves",
  lead="A small studio. We make calm, reliable things with care — first of all for ourselves.",
  b_apps="Our apps", b_beta="Become a tester", replay="Grow the flower again",
  values=[("heart", "Made for us — so it's honest", "Every app is something we need ourselves first. So there's nothing extra in it."),
          ("lock", "Your data is yours", "Personal things stay on your phone. No tracking, no needless permissions."),
          ("grow", "We grow together", "Testers' feedback really changes our apps. You're heard — and we listen.")],
  n_apps="Apps", n_beta="Beta", n_fun="Just for fun", n_support="Support us", n_contact="Contact",
  apps_h="Our apps", apps_p="Coming to stores soon — pick the one you use.",
  app_name="Vspomnit", app_pill="beta", app_desc="Voice notes that remind you at the right moment.",
  stores=[("play", "Soon on", "Google Play"), ("square", "Soon on", "AppGallery"), ("circle", "Soon on", "RuStore")],
  next_app="Our next app will appear here. Become a tester to hear about it first.",
  beta_eyebrow="In development", beta_h="Try it before everyone else",
  beta_p="These apps are still in the works. We make them with care, for ourselves. If you like where they're going, the best support is to try them early and tell us what's wrong.",
  beta_app_sub="Voice notes and reminders", beta_more="More about Vspomnit",
  fun_h="Just for fun", fun_p="Games we made out of curiosity or for our friends. They're not in stores, and the humour is an inside joke. But if you're curious — download them for free and play.",
  shot="Game screenshot", game="[Game title]", game_line="[One line about the game]", apk="Download APK",
  apk_h="How to install an APK", apk_p="Android will ask to allow installs from an unknown source — that's normal for files outside a store. Allow it once for your browser; you can turn it off after installing.",
  sup_h="Support the studio", sup_p="If you like what we do and want to support us, you can help financially. Everything goes into development: test phones, the server, store publishing. It's voluntary — the apps won't get better or worse for you either way.",
  donate="Support", crypto="Crypto wallet",
  c_h="Get in touch", c_p="A question, an idea, found a bug? Write to us — we read every message and reply to the email you give.", c_time="We usually reply within 1–3 days.",
  f_name="Name", f_name_ph="What should we call you", f_email="Email for the reply", f_topic="Topic",
  topics=["Question", "Idea", "Found a bug", "Beta test", "Partnership"], f_app="App", apps_opts=["Vspomnit", "Just-for-fun games", "Other"],
  f_msg="Message", f_msg_ph="Tell us more", send="Send", sending="Sending…", f_note="By sending, you agree to the <a href=\"privacy/#site\">privacy policy</a>.",
  f_ok="Thank you! We have your message and will reply to the email you gave.", f_limit="Too many messages today. Please try tomorrow or email us:", f_err="Couldn’t send it. Please email us:",
  title="Stone Flower Studio — apps we use ourselves", desc="Stone Flower Studio is a small studio making calm, reliable apps with care."),
}

def home(lang):
    l = L[lang]; beta_topic = l["topics"][3]
    secs = [("apps", l["n_apps"]), ("beta", l["n_beta"])]
    if SHOW_GAMES: secs.append(("fun", l["n_fun"]))
    if SHOW_DONATE: secs.append(("support", l["n_support"]))
    secs.append(("contact", l["n_contact"]))
    idx = {sid: i + 1 for i, (sid, _) in enumerate(secs)}
    navs = "".join(f'<a href="#{sid}" data-go="{idx[sid]}">{name}</a>' for sid, name in secs)
    values = "".join(f'<div class="card small lift">{ic(i)}<h3>{h}</h3><p>{p}</p></div>' for i, h, p in l["values"])
    badges = "".join(f'<span class="badge soon">{ic(i, 18, "currentColor")}<span><small>{pre}</small>{name}</span></span>' for i, pre, name in l["stores"])
    b = f"""<main class="wrap">
<section data-sec="0" style="padding: 40px 0 8px">
<div style="display:flex;flex-wrap:wrap;align-items:center;gap:8px 24px">
<div style="flex:1 1 520px;min-width:0">
<h1 class="studio">Stone Flower Studio</h1><p class="tagline">{l['h1']}</p><p class="lead">{l['lead']}</p>
<div style="display:flex;flex-wrap:wrap;align-items:center;gap:12px 18px">
<a class="btn acc" href="#apps">{l['b_apps']}</a><a class="btn line" href="#contact" data-topic="{beta_topic}">{l['b_beta']}</a>
<button type="button" class="ghost" id="sfs-replay">{ic('replay', 16, 'currentColor')}{l['replay']}</button>
</div></div>
<div id="sfs-slot" aria-hidden="true" style="flex:1 1 340px;height:380px"></div>
</div>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr));margin-top:16px">{values}</div>
</section>

<section id="apps" data-sec="{idx['apps']}" class="block rv pre">
<h2 style="margin-bottom:6px">{l['apps_h']}</h2><p class="muted" style="margin:0 0 20px">{l['apps_p']}</p>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(320px,1fr))">
<div class="card lift" style="display:flex;gap:16px;align-items:flex-start">
<img src="{{UP}}assets/vspomnit.svg" alt="" style="width:64px;height:64px;border-radius:16px;flex:none">
<div style="min-width:0"><a href="vspomnit/" style="color:var(--text);font-weight:800;font-size:18px;text-decoration:none">{l['app_name']}</a><span class="pill">{l['app_pill']}</span>
<p style="margin:2px 0 14px">{l['app_desc']}</p><div class="badges">{badges}</div></div></div>
<div style="border:1px dashed var(--line2);border-radius:20px;padding:22px;display:flex;gap:16px;align-items:center;color:var(--muted)">
<div style="width:64px;height:64px;border-radius:16px;border:1px dashed var(--line2);flex:none;display:flex;align-items:center;justify-content:center">{ic('plus', 24, 'var(--muted)')}</div>
<p style="margin:0;font-size:15px">{l['next_app']}</p></div>
</div></section>

<section id="beta" data-sec="{idx['beta']}" class="block rv pre">
<div class="panel"><div style="flex:999 1 460px;min-width:0">
<p class="eyebrow amber">{l['beta_eyebrow']}</p><h2>{l['beta_h']}</h2><p class="soft" style="margin:0">{l['beta_p']}</p></div>
<div style="flex:1 1 300px;display:flex;flex-direction:column;gap:12px">
<div class="card" style="border-radius:18px;padding:16px;display:flex;gap:14px;align-items:center"><img src="{{UP}}assets/vspomnit.svg" alt="" style="width:52px;height:52px;border-radius:14px;flex:none">
<div style="min-width:0"><b>{l['app_name']}</b><span class="pill">{l['app_pill']} 0.4</span><p style="margin:2px 0 0;font-size:14px">{l['beta_app_sub']}</p></div></div>
<div style="display:flex;flex-wrap:wrap;gap:10px"><a class="btn acc" style="flex:1 1 auto" href="#contact" data-topic="{beta_topic}">{l['b_beta']}</a><a class="btn line" style="flex:1 1 auto" href="vspomnit/">{l['beta_more']}</a></div>
</div></div></section>
"""
    if SHOW_GAMES:
        game = f"""<div class="card lift" style="padding:0;overflow:hidden"><div style="aspect-ratio:16/9;background:var(--slot);color:var(--muted);display:flex;align-items:center;justify-content:center;font-size:14px">{l['shot']}</div>
<div style="padding:16px 18px"><b>{l['game']}</b><p style="margin:2px 0 12px;font-size:14px">{l['game_line']}</p><a href="#" style="display:inline-flex;align-items:center;gap:6px;font-weight:700;font-size:14px;text-decoration:none">{ic('down', 16, 'currentColor')}{l['apk']}</a></div></div>"""
        b += f"""
<section id="fun" data-sec="{idx['fun']}" class="block rv pre">
<h2 style="margin-bottom:6px">{l['fun_h']}</h2><p class="muted" style="margin:0 0 20px;max-width:720px">{l['fun_p']}</p>
<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">{game}{game}
<div class="card" style="background:var(--bg2);font-size:14px;color:var(--muted)"><b style="color:var(--text)">{l['apk_h']}</b><p style="margin:6px 0 0;font-size:14px">{l['apk_p']}</p></div>
</div></section>
"""
    if SHOW_DONATE:
        b += f"""
<section id="support" data-sec="{idx['support']}" class="block rv pre">
<div class="card" style="display:flex;flex-wrap:wrap;gap:28px;align-items:center;border-radius:24px;padding:32px">
<div style="flex:999 1 460px;min-width:0"><h2>{l['sup_h']}</h2><p class="soft" style="margin:0;font-size:16px">{l['sup_p']}</p></div>
<div style="flex:1 1 260px;display:flex;flex-direction:column;gap:10px"><a class="btn amber" href="{DONATE_URL}">{l['donate']}</a><a class="btn line" href="{CRYPTO_URL}">{l['crypto']}</a></div>
</div></section>
"""
    opts = lambda xs: "".join(f"<option>{x}</option>" for x in xs)
    b += f"""
<section id="contact" data-sec="{idx['contact']}" class="block rv pre" style="padding-bottom:8px">
<div style="display:flex;flex-wrap:wrap;gap:32px">
<div style="flex:1 1 280px"><h2>{l['c_h']}</h2><p class="muted" style="margin:0 0 12px">{l['c_p']}</p><p class="muted" style="margin:0;font-size:14px">{l['c_time']}</p></div>
<form class="contact" data-to="{{EMAIL}}" data-endpoint="{CONTACT_URL}" data-lang="{lang}" data-sending="{l['sending']}" data-ok="{l['f_ok']}" data-limit="{l['f_limit']}" data-err="{l['f_err']}" style="flex:999 1 480px;min-width:0">
<label class="hp" aria-hidden="true">Website<input name="website" type="text" tabindex="-1" autocomplete="off"></label>
<label>{l['f_name']}<input name="name" type="text" placeholder="{l['f_name_ph']}" autocomplete="name"></label>
<label>{l['f_email']}<input name="email" type="email" placeholder="you@example.com" autocomplete="email" required></label>
<label>{l['f_topic']}<select name="topic">{opts(l['topics'])}</select></label>
<label>{l['f_app']}<select name="app">{opts(l['apps_opts'])}</select></label>
<label class="full">{l['f_msg']}<textarea name="message" rows="5" placeholder="{l['f_msg_ph']}" required></textarea></label>
<div class="full" style="display:flex;flex-wrap:wrap;align-items:center;gap:12px 20px"><button type="submit" class="btn acc">{l['send']}</button><span class="muted" style="font-size:13px">{l['f_note']}</span></div>
<p class="full form-status" role="status" aria-live="polite" hidden></p>
</form></div></section>
</main>"""
    page(lang, "", l["title"], b, l["desc"], navs=navs, home=True)

home("en")
home("ru")

# ---------- APP ----------
page("en", "vspomnit", "Vspomnit — voice notes that remember", """
<main class="wrap doc"><div style="display:flex;gap:18px;align-items:center"><img src="{UP}assets/vspomnit.svg" alt="" width="88" height="88" style="border-radius:22px">
<div><h1 style="margin:0">Vspomnit</h1><p class="muted" style="margin:4px 0 0">Speak — it writes it down and reminds you on time.</p></div></div>
<h2>What it does</h2><ul class="feat">
<li><b>Notes by voice.</b> Tap the microphone and talk — the app tidies up the text for you.</li>
<li><b>Reminders that understand time.</b> Say “tomorrow at 9 call mum” and the reminder is set — as a notification or a full alarm.</li>
<li><b>“Didn’t forget?”</b> In the evening it gently brings back what you put aside.</li>
<li><b>Sections, tiles, themes and note backgrounds</b> — keep things your way.</li>
<li><b>Your notes stay on your phone.</b> No account, no cloud. Backups are files you keep yourself.</li>
<li><b>PRO (coming):</b> smart actions — shorten, tidy up, add punctuation — always with one-tap undo.</li></ul>
<h2>Status</h2><p>Vspomnit is in a closed beta. It will appear in app stores soon.</p>
<p><a href="privacy/">Privacy policy for the free version on RuStore and Google Play</a></p>
<p><a href="../privacy/">Privacy policy for the test version and website</a> · <a href="../support/">Support</a></p></main>""",
     "Vspomnit — voice notes and reminders that remember for you.")

page("ru", "vspomnit", "Вспомнить — заметки голосом, которые помнят за вас", """
<main class="wrap doc"><div style="display:flex;gap:18px;align-items:center"><img src="{UP}assets/vspomnit.svg" alt="" width="88" height="88" style="border-radius:22px">
<div><h1 style="margin:0">Вспомнить</h1><p class="muted" style="margin:4px 0 0">Говорите — запишу и напомню вовремя.</p></div></div>
<h2>Что умеет</h2><ul class="feat">
<li><b>Заметки голосом.</b> Нажмите микрофон и говорите — приложение само приведёт текст в порядок.</li>
<li><b>Напоминания, которые понимают время.</b> Скажите «завтра в 9 позвонить маме» — напоминание поставится само: уведомлением или будильником.</li>
<li><b>«Не забыл?»</b> Вечером мягко напомнит о том, что вы отложили.</li>
<li><b>Разделы, плитки, темы и фоны заметок</b> — всё под себя.</li>
<li><b>Заметки остаются на телефоне.</b> Без аккаунта и облака. Резервная копия — файл, который храните вы.</li>
<li><b>PRO (скоро):</b> умные действия — сократить, причесать, расставить знаки — всегда с отменой в одно касание.</li></ul>
<h2>Статус</h2><p>Сейчас «Вспомнить» в закрытой бета-версии. Скоро появится в магазинах приложений.</p>
<p><a href="privacy/">Политика конфиденциальности бесплатной версии для RuStore и Google Play</a></p>
<p><a href="../privacy/">Политика для тестовой версии и сайта</a> · <a href="../support/">Поддержка</a></p></main>""",
     "Вспомнить — заметки голосом и напоминания, которые помнят за вас.")

# ---------- SUPPORT ----------
page("en", "support", "Support — Stone Flower Studio", """
<main class="wrap doc"><h1>Support</h1>
<p>Questions, bugs or ideas? We read every message.</p>
<ul class="feat"><li><b>In the app:</b> Settings → Feedback (you can attach a screenshot).</li>
<li><b>By email:</b> <a href="mailto:{EMAIL}">{EMAIL}</a></li></ul>
<h2>Reminders don’t arrive?</h2><p>Open the app → Settings → “To make reminders arrive”. It checks notifications, exact alarms, battery limits and autostart for your phone brand and opens the right settings screens.</p>
<h2>Delete your data</h2><p>Your notes are stored only on your phone: uninstalling the app deletes them. To delete the anonymous data on our server (statistics, feedback), email us with the installation ID from Settings → Statistics, and we will delete it within 30 days.</p>
</main>""", "Support for Stone Flower Studio apps.")

page("ru", "support", "Поддержка — Stone Flower Studio", """
<main class="wrap doc"><h1>Поддержка</h1>
<p>Вопросы, ошибки, идеи? Мы читаем каждое сообщение.</p>
<ul class="feat"><li><b>В приложении:</b> Настройки → Обратная связь (можно приложить скриншот).</li>
<li><b>По почте:</b> <a href="mailto:{EMAIL}">{EMAIL}</a></li></ul>
<h2>Не приходят напоминания?</h2><p>Откройте приложение → Настройки → «Чтобы напоминания приходили». Экран проверит уведомления, точное время, ограничения батареи и автозапуск для вашей марки телефона и откроет нужные настройки.</p>
<h2>Удалить свои данные</h2><p>Заметки хранятся только на вашем телефоне: при удалении приложения они удаляются. Чтобы удалить анонимные данные на нашем сервере (статистику, обратную связь), напишите нам и укажите номер установки из «Настройки → Статистика» — удалим в течение 30 дней.</p>
</main>""", "Поддержка приложений Stone Flower Studio.")

# ---------- PRIVACY ----------
page("en", "privacy", "Privacy policy — Vspomnit", """
<main class="wrap doc"><h1>Privacy policy</h1><p class="muted">Vspomnit app · Stone Flower Studio · updated UPDATED_EN</p>
<p>For the free version of Vspomnit on RuStore and Google Play, see the <a href="../vspomnit/privacy/">app privacy policy</a>. The terms below cover the test version and this website.</p>
<p>We built Vspomnit so that your notes stay yours. This policy explains, in plain words, what the app keeps on your phone, what it sends to us, and why.</p>
<h2>1. Who we are</h2><p>Stone Flower Studio is an independent developer. Contact: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>2. Your notes stay on your phone</h2><ul class="feat">
<li>Notes, tasks, photos, drawings, audio recordings, sections and reminders are stored only on your device. There is no account and no cloud sync.</li>
<li>Hidden notes open with your phone’s fingerprint or PIN (checked by Android) or your own code, which is kept on the phone only as a hash.</li>
<li>A backup is a file that you create and keep where you choose. We never receive it. The app is excluded from Android’s automatic cloud backup; moving to a new phone with the system’s phone-to-phone transfer copies the data directly between your phones.</li>
<li>Reminders, alarms and notifications work locally on your phone.</li></ul>
<h2>3. Microphone and dictation</h2><p>Dictation uses your phone’s built-in speech recognition service (for example Google or your phone maker); its processing is governed by that provider’s policy. If you download an offline language, recognition happens entirely on your phone. We do not receive your voice.</p>
<h2>4. What the app sends to our server</h2><p>Our server runs on Supabase (data centre in the European Union). Only the following is sent:</p><ul class="feat">
<li><b>Update check</b> — when you open the app (at most once every 10 minutes) it downloads small files with the latest version number and the app’s settings and compares them on the phone. Nothing about you is sent.</li>
<li><b>Anonymous statistics</b> (you can turn it off in Settings → Statistics) — a random installation ID, app version, phone brand and model, Android version and daily counts of actions (for example how many notes were created). Never the content of notes, titles or sections.</li>
<li><b>Feedback</b> — only when you send it: your message, an optional screenshot, app version, phone model, Android version, phone language and the installation ID. A screenshot may show your notes — attach it only if you are fine with that. So that we can answer quickly, the developer gets a notification in Telegram with the app version, phone model and the first line of your message (Telegram handles it under its own policy).</li>
<li><b>Offline language download</b> — only when you ask for it: a request for the speech model file from our server or, if it is unavailable, from the Vosk project site (alphacephei.com).</li>
<li><b>Smart actions (PRO)</b> — only when you use one: the text you chose is sent through our server to the AI provider (OpenAI, USA) to get the result. We do not store your text. The result is kept for up to 10 minutes so it is not lost if the connection drops, and then deleted. We keep a technical record without content (action, size, tokens, cost, time) and an anonymous user ID to count limits. The provider processes the text under its own policy.</li></ul>
<p>Like any internet service, our hosting technically processes your IP address to deliver requests; we do not store it in our records.</p>
<h2>5. What we don’t do</h2><p>No ads. No trackers. We don’t sell or share your data for marketing.</p>
<h2>6. How long we keep data</h2><p>Statistics and feedback are kept for up to 12 months, AI technical records — up to 24 months, then deleted or aggregated.</p>
<h2>7. Your choices</h2><ul class="feat"><li>Turn off statistics in Settings → Statistics.</li><li>Don’t use feedback or smart actions — then nothing else is sent.</li>
<li>Delete the app to delete all notes on the phone.</li><li>Ask us to delete server data: email us with the installation ID (Settings → Statistics). We’ll do it within 30 days.</li></ul>
<h2>8. Permissions</h2><ul class="feat"><li>Microphone — only while you dictate or record audio.</li><li>Notifications, exact alarms and full-screen alarms — for reminders, including over the lock screen.</li><li>Start after reboot — to restore reminders.</li><li>Fingerprint — to open hidden notes.</li><li>Internet — for the items in section 4 only.</li><li>Installing apps — only in the version from our website, to install its updates; not in store versions.</li></ul>
<h2>9. Children</h2><p>The app is not directed at children under 13, and we don’t knowingly collect their data.</p>
<h2 id="site">10. This website and the contact form</h2><p>The site has no ads, trackers or cookies. Your light or dark theme choice is kept only in your browser.</p><p>When you send the contact form, we receive your name, email, topic, app and message. They are stored on our server (Supabase, EU) for up to 12 months so we can reply, and the developer gets a Telegram notification with the topic and the first line. To limit spam we keep a one-way code made from your IP address and the date; it cannot be turned back into the address and is deleted after 2 days. The IP address itself is not stored. To have your message deleted, email us.</p><h2>11. Changes</h2><p>If this policy changes, we will update this page and the date above.</p>
</main>""".replace("UPDATED_EN", UPDATED_EN), "Privacy policy of the Vspomnit app by Stone Flower Studio.")

page("ru", "privacy", "Политика конфиденциальности — Вспомнить", """
<main class="wrap doc"><h1>Политика конфиденциальности</h1><p class="muted">Приложение «Вспомнить» · Stone Flower Studio · обновлено UPDATED_RU</p>
<p>Для бесплатной версии «Вспомнить» из RuStore и Google Play действует <a href="../vspomnit/privacy/">отдельная политика конфиденциальности</a>. Ниже приведены условия для тестовой версии и сайта.</p>
<p>Мы делали «Вспомнить» так, чтобы ваши заметки оставались вашими. Здесь простыми словами написано, что приложение хранит на телефоне, что отправляет нам и зачем.</p>
<h2>1. Кто мы</h2><p>Stone Flower Studio — независимый разработчик. Связь: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>2. Заметки остаются на телефоне</h2><ul class="feat">
<li>Заметки, задачи, фото, рисунки, аудиозаписи, разделы и напоминания хранятся только на вашем устройстве. Аккаунта и облачной синхронизации нет.</li>
<li>Скрытые заметки открываются отпечатком или PIN-кодом телефона (их проверяет Android) либо вашим кодом — он хранится на телефоне только в виде хеша.</li>
<li>Резервная копия — файл, который вы создаёте и храните где хотите. Мы его не получаем. Автоматическая облачная копия Android для приложения выключена; перенос на новый телефон системным переносом «с телефона на телефон» копирует данные напрямую между вашими телефонами.</li>
<li>Напоминания, будильники и уведомления работают на телефоне.</li></ul>
<h2>3. Микрофон и диктовка</h2><p>Диктовка использует встроенный сервис распознавания речи вашего телефона (например Google или производителя телефона); обработка регулируется политикой этого сервиса. Если вы скачали офлайн-язык, распознавание полностью идёт на телефоне. Ваш голос мы не получаем.</p>
<h2>4. Что приложение отправляет на наш сервер</h2><p>Сервер работает на Supabase (центр обработки данных в Европейском союзе). Отправляется только:</p><ul class="feat">
<li><b>Проверка обновлений</b> — при открытии приложения (не чаще раза в 10 минут) оно скачивает маленькие файлы с номером последней версии и настройками приложения и сравнивает их на телефоне. О вас ничего не отправляется.</li>
<li><b>Анонимная статистика</b> (выключается в «Настройки → Статистика») — случайный номер установки, версия приложения, марка и модель телефона, версия Android и счётчики действий за сутки (например, сколько создано заметок). Никогда — текст заметок, заголовки и разделы.</li>
<li><b>Обратная связь</b> — только когда вы её отправляете: ваше сообщение, скриншот (по желанию), версия приложения, модель телефона, версия Android, язык телефона и номер установки. На скриншоте могут быть видны заметки — прикладывайте, только если вы не против. Чтобы мы быстрее ответили, разработчику приходит уведомление в Telegram с версией приложения, моделью телефона и первой строкой сообщения (Telegram обрабатывает его по своей политике).</li>
<li><b>Скачивание офлайн-языка</b> — только по вашей кнопке: запрос файла модели распознавания с нашего сервера, а если он недоступен — с сайта проекта Vosk (alphacephei.com).</li>
<li><b>Умные действия (PRO)</b> — только когда вы их используете: выбранный текст через наш сервер передаётся поставщику ИИ (OpenAI, США), чтобы получить результат. Текст мы не храним. Результат хранится до 10 минут, чтобы не потеряться при обрыве связи, и удаляется. Мы храним техническую запись без содержания (действие, размер, токены, стоимость, время) и анонимный номер пользователя для подсчёта лимитов. Поставщик обрабатывает текст по своей политике.</li></ul>
<p>Как любой интернет-сервис, хостинг технически обрабатывает ваш IP-адрес, чтобы доставить запрос; в наших записях мы его не храним.</p>
<p>Данные, указанные в этом разделе, передаются на серверы за пределами России (ЕС, а для умных действий — США). Используя эти функции, вы соглашаетесь на такую передачу.</p>
<h2>5. Чего мы не делаем</h2><p>Никакой рекламы и трекеров. Мы не продаём и не передаём ваши данные для маркетинга.</p>
<h2>6. Сколько храним</h2><p>Статистику и обратную связь — до 12 месяцев, технические записи об умных действиях — до 24 месяцев, затем удаляем или обобщаем.</p>
<h2>7. Ваш выбор</h2><ul class="feat"><li>Выключить статистику — «Настройки → Статистика».</li><li>Не пользоваться обратной связью и умными действиями — тогда больше ничего не отправляется.</li>
<li>Удалить приложение — удалятся все заметки на телефоне.</li><li>Попросить удалить данные на сервере — напишите нам и укажите номер установки («Настройки → Статистика»). Удалим в течение 30 дней.</li></ul>
<h2>8. Разрешения</h2><ul class="feat"><li>Микрофон — только пока вы диктуете или записываете аудио.</li><li>Уведомления, точные будильники и будильник на весь экран — для напоминаний, в том числе поверх экрана блокировки.</li><li>Запуск после перезагрузки — чтобы вернуть напоминания.</li><li>Отпечаток — чтобы открыть скрытые заметки.</li><li>Интернет — только для того, что перечислено в разделе 4.</li><li>Установка приложений — только в версии с нашего сайта, чтобы ставить её обновления; в версиях из магазинов этого разрешения нет.</li></ul>
<h2>9. Дети</h2><p>Приложение не предназначено для детей младше 13 лет; мы сознательно не собираем их данные.</p>
<h2 id="site">10. Этот сайт и форма связи</h2><p>На сайте нет рекламы, трекеров и cookie. Выбор светлой или тёмной темы хранится только в вашем браузере.</p><p>Когда вы отправляете форму связи, мы получаем имя, почту, тему, приложение и текст сообщения. Они хранятся на нашем сервере (Supabase, ЕС) до 12 месяцев, чтобы мы могли ответить; разработчику приходит уведомление в Telegram с темой и первой строкой. Чтобы ограничить спам, мы храним необратимый код из вашего IP-адреса и даты — по нему нельзя восстановить адрес, он удаляется через 2 дня. Сам IP-адрес не хранится. Чтобы удалить своё сообщение, напишите нам на почту.</p><h2>11. Изменения</h2><p>Если политика изменится, мы обновим эту страницу и дату выше.</p>
</main>""".replace("UPDATED_RU", UPDATED_RU), "Политика конфиденциальности приложения «Вспомнить» от Stone Flower Studio.")

# ---------- ADMIN (кабинет Даника; вход по ссылке на почту, данные — только для адресов из public.admins) ----------
os.makedirs(os.path.join(ROOT, "admin"), exist_ok=True)
open(os.path.join(ROOT, "admin", "index.html"), "w", encoding="utf-8").write(f"""<!doctype html>
<html lang="ru" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Кабинет — Stone Flower Studio</title><meta name="robots" content="noindex,nofollow"><meta name="referrer" content="no-referrer">
<link rel="icon" href="../assets/favicon.png">
{HEAD_JS}
<link rel="stylesheet" href="../assets/site.css">
<style>
.cab{{max-width:860px;padding-top:32px;padding-bottom:40px}}
.tabs{{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:0 0 12px}}
.tabs button{{border:1px solid var(--line2);background:transparent;color:var(--muted);border-radius:999px;padding:8px 16px;cursor:pointer;font-weight:600}}
.tabs button.on{{background:var(--text);color:var(--bg);border-color:var(--text)}}
.tabs .n:not(:empty){{margin-left:6px;background:var(--amber);color:#0B0F0D;border-radius:999px;padding:0 7px;font-size:12px}}
.msg{{margin:0 0 12px}}.msg.is-new{{border-color:var(--acc)}}
.msg-head{{display:flex;flex-wrap:wrap;gap:4px 12px;align-items:baseline}}.msg-pills .pill{{margin:0 6px 0 0;background:var(--slot);color:var(--soft)}}
.msg-text{{white-space:pre-wrap;color:var(--text) !important;font-size:16px !important;margin:10px 0 14px !important}}
.msg-acts{{display:flex;flex-wrap:wrap;gap:8px}}.btn.small{{padding:7px 14px;font-size:14px;border-radius:10px}}.btn.danger:hover{{border-color:var(--amber);color:var(--amber-text)}}
.small{{font-size:13px}}.empty{{padding:24px 0}}
#note{{padding:12px 16px;border-radius:12px;border:1px solid var(--amber);background:var(--bg2)}}
.signin{{max-width:420px}}.signin input{{width:100%;background:var(--bg2);border:1px solid var(--field-line);border-radius:10px;padding:11px 12px;color:var(--text);margin:6px 0 12px}}
</style></head><body>
<header class="top"><div class="wrap"><a class="brand" href="../ru/"><img src="../assets/logo.svg" alt=""><span>Кабинет</span></a>
<nav class="main"></nav><button type="button" class="theme-btn" aria-label="Сменить тему: светлая или тёмная">{SUN}{MOON}</button></div></header>
<main class="wrap cab">
<p id="note" role="alert" hidden></p>
<section id="signin" class="signin" hidden><h1 style="font-size:32px">Вход в кабинет</h1>
<p class="muted">Пришлём на почту ссылку для входа. Пароль не нужен.</p>
<form id="signin-form"><label class="soft" for="email">Почта</label><input id="email" type="email" required autocomplete="email" value="{EMAIL}">
<button type="submit" class="btn acc">Прислать ссылку</button></form></section>
<section id="sent" hidden><h1 style="font-size:32px">Проверьте почту</h1><p class="muted">Ссылка для входа ушла на <b id="sent-to"></b>. Откройте её в этом же браузере.</p></section>
<section id="denied" hidden><h1 style="font-size:32px">Нет доступа</h1><p class="muted">Эта почта не в списке администраторов.</p><button type="button" id="signout2" class="btn line">Выйти</button></section>
<section id="cabinet" hidden>
<div class="tabs"><button type="button" data-tab="site">С сайта<span class="n"></span></button><button type="button" data-tab="app">Из «Вспомнить»<span class="n"></span></button>
<span style="flex:1"></span><button type="button" id="reload">Обновить</button><button type="button" id="signout">Выйти</button></div>
<div class="tabs"><button type="button" data-filter="new">Новые</button><button type="button" data-filter="open">Не закрытые</button><button type="button" data-filter="all">Все</button></div>
<div id="list"></div></section>
</main>
<script src="../assets/site.js"></script><script src="../assets/admin.js"></script>
</body></html>
""")

open(os.path.join(ROOT, ".nojekyll"), "w").close()
open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(
    '<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=/"><a href="/">Stone Flower Studio</a>')
print("built")
