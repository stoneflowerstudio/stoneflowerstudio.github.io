#!/usr/bin/env python3
"""Stone Flower Studio site: static pages in English (root) and Russian (/ru/).
Edit EMAIL / UPDATED below and run: python3 build.py  (writes the .html files next to it)."""
import os

EMAIL = "troshkindv61@gmail.com"          # публичная почта поддержки
UPDATED_EN = "December 5, 2026"
UPDATED_RU = "5 декабря 2026 г."
ROOT = os.path.dirname(os.path.abspath(__file__))

CSS = """
:root{--bg:#0B0F0D;--bg2:#121A17;--card:#16211D;--line:#22332D;--text:#EEF2EF;--muted:#9FB0A9;--green:#36C29A;--green2:#7FE0C2;--amber:#FFB400}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--text);font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}
a{color:var(--green2)}a:hover{color:var(--amber)}
.wrap{max-width:960px;margin:0 auto;padding:0 20px}
header.top{border-bottom:1px solid var(--line);background:rgba(11,15,13,.9);position:sticky;top:0;backdrop-filter:blur(8px);z-index:2}
header.top .wrap{display:flex;align-items:center;gap:12px;height:60px}
.brand{display:flex;align-items:center;gap:10px;color:var(--text);text-decoration:none;font-weight:800;letter-spacing:.2px}
.brand img{width:32px;height:32px;border-radius:8px}
nav{margin-left:auto;display:flex;gap:18px;font-size:15px}nav a{color:var(--muted);text-decoration:none}nav a:hover,nav a.on{color:var(--text)}
.lang{margin-left:8px;font-size:13px;border:1px solid var(--line);border-radius:999px;padding:3px 10px;text-decoration:none;color:var(--muted)}
.hero{max-width:1200px;margin:0 auto}.hero img{width:100%;height:auto;display:block;border-radius:0 0 24px 24px}
h1{font-size:36px;line-height:1.2;margin:40px 0 12px}h2{font-size:24px;margin:36px 0 10px}h3{font-size:18px;margin:24px 0 6px}
.lead{font-size:19px;color:var(--muted);max-width:640px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;margin:24px 0}
.card{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:22px;display:flex;gap:16px;align-items:flex-start;text-decoration:none;color:var(--text)}
.card img{width:64px;height:64px;border-radius:16px;flex:none}.card p{margin:4px 0 0;color:var(--muted);font-size:15px}
.card.soon{opacity:.6}
.pill{display:inline-block;font-size:12px;font-weight:700;border-radius:999px;padding:2px 10px;background:rgba(255,180,0,.15);color:var(--amber);margin-left:6px;vertical-align:2px}
ul.feat{padding-left:20px}ul.feat li{margin:6px 0}
.doc{max-width:760px}.doc p,.doc li{color:#D5DED9}.muted{color:var(--muted)}
footer{border-top:1px solid var(--line);margin-top:56px;padding:24px 0;color:var(--muted);font-size:14px}
footer .wrap{display:flex;flex-wrap:wrap;gap:16px;justify-content:space-between}
@media (max-width:640px){header.top .wrap{flex-wrap:wrap;height:auto;padding-top:10px;padding-bottom:8px;row-gap:6px}nav{order:3;width:100%;margin-left:0;gap:16px;font-size:14px;overflow-x:auto;white-space:nowrap}.lang{margin-left:auto}h1{font-size:28px}}
"""

T = {
 "en": dict(lang="en", home="Home", app="Vspomnit", privacy="Privacy", support="Support", other="Русский",
            foot="© 2026 Stone Flower Studio. Thoughtful apps and games, crafted like stone.", prefix=""),
 "ru": dict(lang="ru", home="Главная", app="Вспомнить", privacy="Конфиденциальность", support="Поддержка", other="English",
            foot="© 2026 Stone Flower Studio. Приложения и игры, сделанные как из камня.", prefix="ru/"),
}

def page(lang, slug, title, body, desc):
    t = T[lang]
    depth = slug.count("/") + (1 if slug else 0) + (1 if lang == "ru" else 0)
    up = "../" * depth
    def link(s): return up + t["prefix"] + (s + "/" if s else "")
    other_lang = "ru" if lang == "en" else "en"
    other = up + T[other_lang]["prefix"] + (slug + "/" if slug else "")
    navs = "".join(f'<a href="{link(s)}"{" class=on" if s == slug else ""}>{t[k]}</a>'
                   for s, k in (("", "home"), ("vspomnit", "app"), ("privacy", "privacy"), ("support", "support")))
    html = f"""<!doctype html>
<html lang="{t['lang']}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="icon" href="{up}assets/favicon.png"><link rel="apple-touch-icon" href="{up}assets/apple-touch-icon.png">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{up}assets/header.jpg">
<link rel="alternate" hreflang="{other_lang}" href="{other}">
<style>{CSS}</style></head><body>
<header class="top"><div class="wrap"><a class="brand" href="{link('')}"><img src="{up}assets/logo.svg" alt=""><span>Stone Flower Studio</span></a>
<nav>{navs}</nav><a class="lang" href="{other}">{t['other']}</a></div></header>
{body.replace('{UP}', up).replace('{EMAIL}', EMAIL)}
<footer><div class="wrap"><span>{t['foot']}</span><span><a href="mailto:{EMAIL}">{EMAIL}</a></span></div></footer>
</body></html>
"""
    path = os.path.join(ROOT, t["prefix"], slug, "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(html)

# ---------- HOME ----------
page("en", "", "Stone Flower Studio", """
<div class="hero"><img src="{UP}assets/header.jpg" alt="Stone Flower Studio"></div>
<main class="wrap"><h1>Thoughtful apps and games, crafted like stone</h1>
<p class="lead">We are a small independent studio. We make calm, reliable apps that are simple to start and made to last.</p>
<h2>Our apps</h2><div class="cards">
<a class="card" href="vspomnit/"><img src="{UP}assets/vspomnit.svg" alt=""><div><b>Vspomnit</b><span class="pill">beta</span><p>Voice notes that remember for you: dictate, and it reminds you at the right time.</p></div></a>
<div class="card soon"><img src="{UP}assets/logo.svg" alt=""><div><b>More to come</b><p>New apps and games are on the way.</p></div></div>
</div></main>""", "Stone Flower Studio — thoughtful apps and games, crafted like stone.")

page("ru", "", "Stone Flower Studio", """
<div class="hero"><img src="{UP}assets/header.jpg" alt="Stone Flower Studio"></div>
<main class="wrap"><h1>Приложения и игры, сделанные как из камня</h1>
<p class="lead">Мы — небольшая независимая студия. Делаем спокойные и надёжные приложения: просто начать, служат долго.</p>
<h2>Наши приложения</h2><div class="cards">
<a class="card" href="vspomnit/"><img src="{UP}assets/vspomnit.svg" alt=""><div><b>Вспомнить</b><span class="pill">бета</span><p>Заметки голосом, которые помнят за вас: надиктовали — и напомнит вовремя.</p></div></a>
<div class="card soon"><img src="{UP}assets/logo.svg" alt=""><div><b>Скоро ещё</b><p>Новые приложения и игры уже в работе.</p></div></div>
</div></main>""", "Stone Flower Studio — приложения и игры, сделанные как из камня.")

# ---------- APP ----------
page("en", "vspomnit", "Vspomnit — voice notes that remember", """
<main class="wrap"><div style="display:flex;gap:18px;align-items:center;margin-top:40px"><img src="{UP}assets/vspomnit.svg" alt="" width="88" height="88" style="border-radius:22px">
<div><h1 style="margin:0">Vspomnit</h1><p class="muted" style="margin:4px 0 0">Speak — it writes it down and reminds you on time.</p></div></div>
<h2>What it does</h2><ul class="feat">
<li><b>Notes by voice.</b> Tap the microphone and talk — the app tidies up the text for you.</li>
<li><b>Reminders that understand time.</b> Say “tomorrow at 9 call mum” and the reminder is set — as a notification or a full alarm.</li>
<li><b>“Didn’t forget?”</b> In the evening it gently brings back what you put aside.</li>
<li><b>Sections, tiles, themes and note backgrounds</b> — keep things your way.</li>
<li><b>Your notes stay on your phone.</b> No account, no cloud. Backups are files you keep yourself.</li>
<li><b>PRO (coming):</b> smart actions — shorten, tidy up, add punctuation — always with one-tap undo.</li></ul>
<h2>Status</h2><p>Vspomnit is in a closed beta. It will appear in app stores soon.</p>
<p><a href="../privacy/">Privacy policy</a> · <a href="../support/">Support</a></p></main>""",
     "Vspomnit — voice notes and reminders that remember for you.")

page("ru", "vspomnit", "Вспомнить — заметки голосом, которые помнят за вас", """
<main class="wrap"><div style="display:flex;gap:18px;align-items:center;margin-top:40px"><img src="{UP}assets/vspomnit.svg" alt="" width="88" height="88" style="border-radius:22px">
<div><h1 style="margin:0">Вспомнить</h1><p class="muted" style="margin:4px 0 0">Говорите — запишу и напомню вовремя.</p></div></div>
<h2>Что умеет</h2><ul class="feat">
<li><b>Заметки голосом.</b> Нажмите микрофон и говорите — приложение само приведёт текст в порядок.</li>
<li><b>Напоминания, которые понимают время.</b> Скажите «завтра в 9 позвонить маме» — напоминание поставится само: уведомлением или будильником.</li>
<li><b>«Не забыл?»</b> Вечером мягко напомнит о том, что вы отложили.</li>
<li><b>Разделы, плитки, темы и фоны заметок</b> — всё под себя.</li>
<li><b>Заметки остаются на телефоне.</b> Без аккаунта и облака. Резервная копия — файл, который храните вы.</li>
<li><b>PRO (скоро):</b> умные действия — сократить, причесать, расставить знаки — всегда с отменой в одно касание.</li></ul>
<h2>Статус</h2><p>Сейчас «Вспомнить» в закрытой бета-версии. Скоро появится в магазинах приложений.</p>
<p><a href="../privacy/">Политика конфиденциальности</a> · <a href="../support/">Поддержка</a></p></main>""",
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
<h2>10. Changes</h2><p>If this policy changes, we will update this page and the date above.</p>
</main>""".replace("UPDATED_EN", UPDATED_EN), "Privacy policy of the Vspomnit app by Stone Flower Studio.")

page("ru", "privacy", "Политика конфиденциальности — Вспомнить", """
<main class="wrap doc"><h1>Политика конфиденциальности</h1><p class="muted">Приложение «Вспомнить» · Stone Flower Studio · обновлено UPDATED_RU</p>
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
<h2>10. Изменения</h2><p>Если политика изменится, мы обновим эту страницу и дату выше.</p>
</main>""".replace("UPDATED_RU", UPDATED_RU), "Политика конфиденциальности приложения «Вспомнить» от Stone Flower Studio.")

open(os.path.join(ROOT, ".nojekyll"), "w").close()
open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(
    '<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=/"><a href="/">Stone Flower Studio</a>')
print("built")
