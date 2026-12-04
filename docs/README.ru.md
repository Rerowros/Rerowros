<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/header-dark.svg">
  <img alt="Rerowros — Iaroslav, software engineer" src="../assets/header-light.svg" width="100%">
</picture>

<p>
  <a href="https://t.me/rerowros"><img src="https://img.shields.io/badge/Telegram-@rerowros-171717?logo=telegram&logoColor=white&labelColor=000000&style=flat-square" alt="Telegram"></a>
  <a href="../README.md"><img src="https://img.shields.io/badge/README-in%20English-171717?labelColor=000000&style=flat-square" alt="README in English"></a>
</p>

Пишу продакшен-софт целиком: Android-приложение, Windows-приложение с привилегированным сервисом на Rust, бэкенд и серверы за ними и общее для обоих приложений сетевое ядро. В open source — core contributor ClashFest, в свободное время делаю инструменты для AI-агентов.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Rerowros/Rerowros/output/stats-dark.svg">
  <img alt="Activity over the last 12 months: contributions, streaks, merged PRs to other repos" src="https://raw.githubusercontent.com/Rerowros/Rerowros/output/stats-light.svg" width="100%">
</picture>

## Приложения

<a href="https://github.com/Rerowros/bpn-android-releases">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/banner-android-ru-dark.svg">
  <img alt="BadVPN for Android" src="../assets/banner-android-ru-light.svg" width="100%">
</picture>
</a>

<details>
<summary><b>Скриншоты · замер подключения против ClashFest и INCY</b></summary>
<br>

[![Android release](https://img.shields.io/github/v/release/Rerowros/bpn-android-releases?label=APK&logo=android&logoColor=white&color=171717&labelColor=000000&style=flat-square)](https://github.com/Rerowros/bpn-android-releases/releases/latest)

Форк [ClashFest](https://github.com/Nemu-x/ClashFest), где я core contributor, на [моём форке mihomo](https://github.com/Rerowros/mihomo/tree/bpn/v1.19.32). Подключение в одно нажатие, отдельный режим для мобильного интернета на белых списках, подписка из Telegram или по QR-коду. Обновления приходят с нашего сервера; все APK подписаны одним ключом, SHA-256 публикуется в релизе.

<p>
  <img src="https://raw.githubusercontent.com/Rerowros/bpn-android-releases/main/screenshots/01-home-on.png" width="23%" alt="Главная, VPN включён">
  <img src="https://raw.githubusercontent.com/Rerowros/bpn-android-releases/main/screenshots/06-servers.png" width="23%" alt="Как подключаться">
  <img src="https://raw.githubusercontent.com/Rerowros/bpn-android-releases/main/screenshots/07-servers-whitelist.png" width="23%" alt="Белые списки">
  <img src="https://raw.githubusercontent.com/Rerowros/bpn-android-releases/main/screenshots/05-home-light.png" width="23%" alt="Светлая тема">
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/android-connect-dark.svg">
  <img alt="Tap to first request through the VPN: BadVPN 1.1.5 0.85 s, BadVPN 1.1.4 1.35 s, ClashFest 1.56 s, INCY 1.56 s" src="../assets/android-connect-light.svg" width="100%">
</picture>

Ускорение в 1.1.5 дали две правки: убрано фиксированное ожидание 500 мс перед первой загрузкой конфига и повторная обработка уже проверенного конфига.

</details>

<a href="https://github.com/Rerowros/bpn-releases">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/banner-windows-ru-dark.svg">
  <img alt="BPN for Windows" src="../assets/banner-windows-ru-light.svg" width="100%">
</picture>
</a>

<details>
<summary><b>Как устроено</b></summary>
<br>

[![Windows release](https://img.shields.io/github/v/release/Rerowros/bpn-releases?label=installer&logo=windows&logoColor=white&color=171717&labelColor=000000&style=flat-square)](https://github.com/Rerowros/bpn-releases/releases/latest)

Windows 10/11. Интерфейс на Tauri работает без прав и через IPC управляет сервисом на Rust, который держит TUN и запускает Mihomo на [Veles, моём форке ядра](https://github.com/Rerowros/veles). Опционально zapret + WinDivert для YouTube, Discord и игр. Сторонние бинарники (mihomo, zapret, WinDivert) скачиваются при первом подключении и сверяются по хешу, приложение обновляется само. Около 26k строк Rust, 163 теста. Код приватный, установщики публичные.

</details>

## Под капотом

<a href="https://github.com/Rerowros/veles">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/banner-mihomo-ru-dark.svg">
  <img alt="Rerowros/veles — мой форк mihomo" src="../assets/banner-mihomo-ru-light.svg" width="100%">
</picture>
</a>

<details>
<summary><b>Нумерованные патчи · матрица REALITY · замер XHTTP</b></summary>
<br>

[Veles](https://github.com/Rerowros/veles) это мой форк [MetaCubeX/mihomo](https://github.com/MetaCubeX/mihomo), сетевое ядро Windows-приложения. Он вырос из пяти патчей, на которых до сих пор работает Android-приложение 1.1.x ([bpn/v1.19.32](https://github.com/Rerowros/mihomo/tree/bpn/v1.19.32)). 9 публичных релизов с 4 ноября по 1 декабря 2026, сейчас на v1.19.34. Около 34k добавленных строк Go и примерно 116 новых файлов с тестами, часть из них проверяет совместимость с настоящими бинарями Xray.

Каждая правка это нумерованный патч. В реестре по строке на патч: проблема, файлы, откуда код, тесты и условие, при котором патч можно убрать.

- **REALITY:** актуальная версия клиента Xray, свежие отпечатки uTLS, клиентский отпечаток с ML-KEM. Без них свежие серверы Xray не пускают клиента. Upstream отказался менять версию ([#3132](https://github.com/MetaCubeX/mihomo/issues/3132)).
- **XHTTP:** отправка в режиме packet-up идёт конвейером, как в Xray. На воспроизводимом стенде netem отправка одним потоком на профиле good выросла с 55.4 до 84.8 Мбит/с, а p50 пинга упал с 51.5 до 30.5 мс, как у клиента Xray.
- **Серверная часть:** gRPC API в формате Xray с добавлением пользователей на лету и лимитами на каждого.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/mihomo-reality-dark.svg">
  <img alt="REALITY compatibility: upstream mihomo fails on Xray 26.7.28 and 26.9.9, the fork connects on all three" src="../assets/mihomo-reality-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/mihomo-xhttp-dark.svg">
  <img alt="XHTTP upload at 150 ms RTT: upstream 1.8–2.4 Mbit/s, fork 11.5–13.8 Mbit/s" src="../assets/mihomo-xhttp-light.svg" width="100%">
</picture>

</details>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/banner-product-ru-dark.svg">
  <img alt="BPN — the service behind the apps" src="../assets/banner-product-ru-light.svg" width="100%">
</picture>

<details>
<summary><b>Схема · что интересного в бэкенде</b></summary>
<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/bpn-architecture-dark.svg">
  <img alt="How BPN fits together: Telegram bot and Mini App, backend, VPN panel, clients, front node, exit node" src="../assets/bpn-architecture-light.svg" width="100%">
</picture>

Сервис за обоими приложениями: бэкенд на Next.js + Prisma/PostgreSQL, Telegram-бот на Python с Mini App, VPN-панель и ноды. На одном бэкенде работают несколько брендов.

- Трафик считается на леджере с переносом остатка. Включали через shadow-валидацию, выкатку волнами и fail-closed гейты.
- Платежи сверяются, а не принимаются на веру по вебхукам.
- Админ-действия идут через outbox, поэтому повтор никогда не применится дважды.
- Для мобильных сетей, где открыты только сайты из белого списка, — маршрут front-нода → exit.

Публичные части: [badvpn-routing](https://github.com/Rerowros/badvpn-routing) (правила Mihomo с CI-проверкой источников) и [server-checker](https://github.com/Rerowros/server-checker) (проверка доступности VPS и DPI).

</details>

## Open source

<a href="https://github.com/Nemu-x/ClashFest">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/banner-clashfest-ru-dark.svg">
  <img alt="Nemu-x/ClashFest — core contributor" src="../assets/banner-clashfest-ru-light.svg" width="100%">
</picture>
</a>

<details>
<summary><b>Главное из 30 смёрженных PR</b></summary>
<br>

Open-source Android-клиент на mihomo и основа моего Android-приложения. [30 смёрженных PR](https://github.com/Nemu-x/ClashFest/pulls?q=is%3Apr+author%3ARerowros+is%3Amerged), +19.6k строк, около 15% текущего кода:

- переключение Wi-Fi ↔ LTE с согласованными DNS и underlying network ([#154](https://github.com/Nemu-x/ClashFest/pull/154))
- слой конфига mihomo, который сохраняет комментарии, с валидацией через Go ([#29](https://github.com/Nemu-x/ClashFest/pull/29)) и превью YAML-диффа ([#13](https://github.com/Nemu-x/ClashFest/pull/13))
- усиление границ доверия ([#171](https://github.com/Nemu-x/ClashFest/pull/171), [#172](https://github.com/Nemu-x/ClashFest/pull/172)) и проверка APK-обновлений ([#158](https://github.com/Nemu-x/ClashFest/pull/158))
- редизайн на Material 3 ([#3](https://github.com/Nemu-x/ClashFest/pull/3))

</details>

<a href="https://github.com/PasarGuard/panel">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/banner-pasarguard-ru-dark.svg">
  <img alt="PasarGuard — contributor" src="../assets/banner-pasarguard-ru-light.svg" width="100%">
</picture>
</a>

<details>
<summary><b>22 смёрженных PR, с января по ноябрь 2026</b></summary>
<br>

Open-source VPN-панель и нода. [21 смёрженный PR](https://github.com/PasarGuard/panel/pulls?q=is%3Apr+author%3ARerowros+is%3Amerged) в панель и [node#47](https://github.com/PasarGuard/node/pull/47).

- при 40 параллельных запросах `/sub` на PostgreSQL панель 5-25 секунд отдавала 500, причина была в deadlock пула БД ([panel#1219](https://github.com/PasarGuard/panel/pull/1219))
- мёртвый KV-хэндл после отказа NATS ([panel#1209](https://github.com/PasarGuard/panel/pull/1209))
- xHTTP-опции в подписках Mihomo ([panel#509](https://github.com/PasarGuard/panel/pull/509)), даты API в UTC ([panel#208](https://github.com/PasarGuard/panel/pull/208)), share-link ([panel#880](https://github.com/PasarGuard/panel/pull/880))

</details>

Ещё в upstream: два фикса в [MetaCubeX/mihomo](https://github.com/MetaCubeX/mihomo) (36k★), оба смёржены 29 ноября 2026: паника в hysteria defragger ([#3537](https://github.com/MetaCubeX/mihomo/pull/3537)) и vmess, который отвечал 101 до проверки Hijacker ([#3538](https://github.com/MetaCubeX/mihomo/pull/3538)). На ревью в [ClashMetaForAndroid](https://github.com/MetaCubeX/ClashMetaForAndroid): граница локального управления ([#798](https://github.com/MetaCubeX/ClashMetaForAndroid/pull/798)) и проверка Gradle-дистрибутива ([#799](https://github.com/MetaCubeX/ClashMetaForAndroid/pull/799)).

## Проекты

<a href="https://github.com/Rerowros/tg-recall">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/banner-tg-recall-ru-dark.svg">
  <img alt="tg-recall" src="../assets/banner-tg-recall-ru-light.svg" width="100%">
</picture>
</a>

<details>
<summary><b>Как устроено</b></summary>
<br>

Синхронизирует разрешённые чаты в SQLite FTS5, гибридный поиск, локальная транскрипция. Свой MCP-сервер даёт AI-агентам искать по архиву и отвечает ссылками `tg://` на исходные сообщения. Только чтение: ничего не отправляет, не редактирует и не помечает прочитанным.

</details>

- [**sre-agent-bench**](https://github.com/Rerowros/sre-agent-bench) — AI-агенты по SSH чинят специально сломанный Ubuntu-сервер; внешний верификатор проверяет, что починка переживает SIGKILL и перезагрузку.
- [**wiki-mcp**](https://github.com/Rerowros/wiki-mcp) — исследовательская вики, которую агенты ведут через proposal-ветки с проверкой, как удалённый MCP-сервер на Cloudflare Workers.

<sub>Все картинки здесь генерируются кодом из [`scripts/`](../scripts); карточка активности перерисовывается каждый день через GitHub Actions.</sub>
