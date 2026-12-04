<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img alt="Rerowros — Iaroslav, software engineer" src="assets/header-light.svg" width="100%">
</picture>

<p>
  <a href="https://t.me/rerowros"><img src="https://img.shields.io/badge/Telegram-@rerowros-171717?logo=telegram&logoColor=white&labelColor=000000&style=flat-square" alt="Telegram"></a>
  <a href="docs/README.ru.md"><img src="https://img.shields.io/badge/README-по--русски-171717?labelColor=000000&style=flat-square" alt="README in Russian"></a>
</p>

I write production software end to end: an Android app, a Windows app with a privileged Rust service, the backend and servers behind them, and the network core both apps share. In open source I'm a core contributor to ClashFest; on the side I build tools for AI agents.


## Apps

<a href="https://github.com/Rerowros/bpn-android-releases">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-android-dark.svg">
  <img alt="VPN client for Android" src="assets/banner-android-light.svg" width="100%">
</picture>
</a>

<details>
<summary><b>Screenshots · connect-time benchmark vs ClashFest and INCY</b></summary>
<br>

[![Android release](https://img.shields.io/github/v/release/Rerowros/bpn-android-releases?label=APK&logo=android&logoColor=white&color=171717&labelColor=000000&style=flat-square)](https://github.com/Rerowros/bpn-android-releases/releases/latest)

A fork of [ClashFest](https://github.com/Nemu-x/ClashFest), where I'm a core contributor, running on [my mihomo fork](https://github.com/Rerowros/mihomo/tree/bpn/v1.19.32). One tap to connect, a separate mode for mobile networks that only allow whitelisted sites, and subscription import from Telegram or a QR code. Updates come from our own server; every APK is signed with the same key and its SHA-256 is published with the release.

<p>
  <img src="https://raw.githubusercontent.com/Rerowros/bpn-android-releases/main/screenshots/06-servers.png" width="32%" alt="Connection modes">
  <img src="https://raw.githubusercontent.com/Rerowros/bpn-android-releases/main/screenshots/07-servers-whitelist.png" width="32%" alt="Whitelist mode">
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/android-connect-dark.svg">
  <img alt="Tap to first request through the VPN: my app 1.1.5 0.85 s, my app 1.1.4 1.35 s, ClashFest 1.56 s, INCY 1.56 s" src="assets/android-connect-light.svg" width="100%">
</picture>

The 1.1.5 speed-up came from two changes: no fixed 500 ms wait before the first config load, and no second pass over a config that was already validated.

</details>

<a href="https://github.com/Rerowros/bpn-releases">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-windows-dark.svg">
  <img alt="VPN client for Windows" src="assets/banner-windows-light.svg" width="100%">
</picture>
</a>

<details>
<summary><b>How it's built</b></summary>
<br>

[![Windows release](https://img.shields.io/github/v/release/Rerowros/bpn-releases?label=installer&logo=windows&logoColor=white&color=171717&labelColor=000000&style=flat-square)](https://github.com/Rerowros/bpn-releases/releases/latest)

Windows 10/11. The Tauri UI runs unprivileged and talks over IPC to a Rust service that owns the TUN interface and runs Mihomo on [Veles, my core fork](https://github.com/Rerowros/veles). Optional zapret + WinDivert for YouTube, Discord and games. Third-party binaries (mihomo, zapret, WinDivert) are downloaded on first connect and checked by hash, and the app updates itself. About 26k lines of Rust, 163 tests. The source is private; installers are public.

</details>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-product-dark.svg">
  <img alt="The VPN service behind the apps" src="assets/banner-product-light.svg" width="100%">
</picture>

<details>
<summary><b>Architecture diagram · what's interesting in the backend</b></summary>
<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/service-architecture-dark.svg">
  <img alt="How the service fits together: Telegram bot and Mini App, backend, VPN panel, clients, front node, exit node" src="assets/service-architecture-light.svg" width="100%">
</picture>

The service behind both apps: a Next.js + Prisma/PostgreSQL backend, a Python Telegram bot with a Mini App, a VPN panel and the nodes. Several brands run on the same backend.

- Traffic is counted on a ledger with rollover. It went live behind shadow validation, a staged rollout and fail-closed gates.
- Payments are reconciled, not taken on trust from webhooks.
- Admin actions go through an outbox, so a retry never applies twice.
- Mobile networks that only allow whitelisted destinations get front-node → exit routing.

Public pieces: [routing rules](https://github.com/Rerowros/badvpn-routing) (Mihomo rulesets with source-checking CI) and [server-checker](https://github.com/Rerowros/server-checker) (VPS reachability and DPI checks).

</details>

## Network cores

<a href="https://github.com/Rerowros/veles">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-mihomo-dark.svg">
  <img alt="Rerowros/veles — my mihomo fork" src="assets/banner-mihomo-light.svg" width="100%">
</picture>
</a>

<details>
<summary><b>Numbered patches · REALITY matrix · XHTTP benchmark</b></summary>
<br>

[Veles](https://github.com/Rerowros/veles) is my fork of [MetaCubeX/mihomo](https://github.com/MetaCubeX/mihomo), the network core of the Windows app. It grew out of the five patches the Android app 1.1.x still runs on ([an older branch](https://github.com/Rerowros/mihomo/tree/bpn/v1.19.32)). 9 public releases from November 4 to December 1, 2026, now on v1.19.34. About 34k added lines of Go and around 116 new test files, some of them interop tests against real Xray binaries.

Every change is a numbered patch, and a registry keeps one row per patch: the problem, the files, where the code came from, the tests and the condition for removing it.

- **REALITY:** current Xray client version, fresh uTLS fingerprints, an ML-KEM client fingerprint. Without them current Xray servers reject the client. Upstream declined the version change ([#3132](https://github.com/MetaCubeX/mihomo/issues/3132)).
- **XHTTP:** packet-up uploads are pipelined the way Xray does it. On the reproducible netem bench single-stream upload on the good profile goes from 55.4 to 84.8 Mbit/s, and p50 ping drops from 51.5 to 30.5 ms, the same as the Xray client.
- **Server side:** an Xray-compatible gRPC API with users added at runtime and per-user limits.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/mihomo-reality-dark.svg">
  <img alt="REALITY compatibility: upstream mihomo fails on Xray 26.7.28 and 26.9.9, the fork connects on all three" src="assets/mihomo-reality-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/mihomo-xhttp-dark.svg">
  <img alt="XHTTP upload at 150 ms RTT: upstream 1.8–2.4 Mbit/s, fork 11.5–13.8 Mbit/s" src="assets/mihomo-xhttp-light.svg" width="100%">
</picture>

</details>


<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-upstream-dark.svg">
  <img alt="Upstream: fixes and reports in mihomo and Xray-core" src="assets/banner-upstream-light.svg" width="100%">
</picture>

<details>
<summary><b>mihomo and Xray-core</b></summary>
<br>

- [**MetaCubeX/mihomo**](https://github.com/MetaCubeX/mihomo), 36k stars. Two fixes, both merged on November 29, 2026: the hysteria defragger now resets when FragCount doesn't match ([#3537](https://github.com/MetaCubeX/mihomo/pull/3537)), and vmess validates the websocket upgrade and the Hijacker before writing 101 ([#3538](https://github.com/MetaCubeX/mihomo/pull/3538)).
- [**XTLS/Xray-core**](https://github.com/XTLS/Xray-core). A security report on the XMC finalmask: the RSA key was derived from the password with both primes reading one shared seed buffer, so for passwords of 33-40 bytes (a UUID included) the two primes were neighbours and the key factored at the first step of Fermat's method. Anyone who saw the server's public key could recover the private key and the shared secret. The maintainer credited the report ([#7455](https://github.com/XTLS/Xray-core/issues/7455#issuecomment-7240081698)), and the fix shipped in [#7456](https://github.com/XTLS/Xray-core/pull/7456), merged on November 30, 2026. Also two bug reports: the HTTPUpgrade server drops payload bytes buffered while reading the upgrade request ([#7509](https://github.com/XTLS/Xray-core/issues/7509)), and the VLESS inbound applies the handshake timeout after the decryption handshake ([#7508](https://github.com/XTLS/Xray-core/issues/7508)). My fix for a client panic and out-of-bounds read on a buffered 101 response ([#7513](https://github.com/XTLS/Xray-core/pull/7513)) was folded by a maintainer into [#7511](https://github.com/XTLS/Xray-core/pull/7511), which is still open.

</details>

## Open source

<a href="https://github.com/Nemu-x/ClashFest">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-clashfest-dark.svg">
  <img alt="Nemu-x/ClashFest — core contributor" src="assets/banner-clashfest-light.svg" width="100%">
</picture>
</a>

<details>
<summary><b>Highlights from 30 merged PRs</b></summary>
<br>

Open-source Android client on mihomo and the base of my own Android app. [30 merged PRs](https://github.com/Nemu-x/ClashFest/pulls?q=is%3Apr+author%3ARerowros+is%3Amerged), +19.6k lines, about 15% of today's codebase:

- Wi-Fi ↔ LTE failover that keeps DNS and the underlying network consistent ([#154](https://github.com/Nemu-x/ClashFest/pull/154))
- a mihomo config layer that preserves comments, with native Go validation ([#29](https://github.com/Nemu-x/ClashFest/pull/29)) and a YAML diff preview ([#13](https://github.com/Nemu-x/ClashFest/pull/13))
- trust-boundary hardening ([#171](https://github.com/Nemu-x/ClashFest/pull/171), [#172](https://github.com/Nemu-x/ClashFest/pull/172)) and APK update verification ([#158](https://github.com/Nemu-x/ClashFest/pull/158))
- the Material 3 redesign ([#3](https://github.com/Nemu-x/ClashFest/pull/3))

</details>

<a href="https://github.com/PasarGuard/panel">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-pasarguard-dark.svg">
  <img alt="PasarGuard — contributor" src="assets/banner-pasarguard-light.svg" width="100%">
</picture>
</a>

<details>
<summary><b>22 merged PRs, January to November 2026</b></summary>
<br>

Open-source VPN panel and node. [21 merged PRs](https://github.com/PasarGuard/panel/pulls?q=is%3Apr+author%3ARerowros+is%3Amerged) in the panel plus [node#47](https://github.com/PasarGuard/node/pull/47).

- with 40 parallel `/sub` requests on PostgreSQL the panel returned 500 for 5-25 seconds; the cause was a DB pool deadlock ([panel#1219](https://github.com/PasarGuard/panel/pull/1219))
- a dead KV handle after a NATS failure ([panel#1209](https://github.com/PasarGuard/panel/pull/1209))
- Mihomo xHTTP subscription options ([panel#509](https://github.com/PasarGuard/panel/pull/509)), UTC-correct API dates ([panel#208](https://github.com/PasarGuard/panel/pull/208)), share-link fix ([panel#880](https://github.com/PasarGuard/panel/pull/880))

</details>

Also in review in [ClashMetaForAndroid](https://github.com/MetaCubeX/ClashMetaForAndroid): local control hardening ([#798](https://github.com/MetaCubeX/ClashMetaForAndroid/pull/798)) and Gradle distribution verification ([#799](https://github.com/MetaCubeX/ClashMetaForAndroid/pull/799)).

## Projects

<a href="https://github.com/Rerowros/tg-recall">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-tg-recall-dark.svg">
  <img alt="tg-recall" src="assets/banner-tg-recall-light.svg" width="100%">
</picture>
</a>

<details>
<summary><b>How it works</b></summary>
<br>

Syncs allow-listed chats into SQLite FTS5, with hybrid retrieval and local transcription. A hand-rolled MCP server lets AI agents search the archive and answers with `tg://` links back to the source messages. Read-only by design: it cannot send, edit or mark anything as read.

</details>

- [**sre-agent-bench**](https://github.com/Rerowros/sre-agent-bench) — AI agents repair a deliberately broken Ubuntu server over SSH; an external verifier checks that the fix survives SIGKILL and a reboot.
- [**wiki-mcp**](https://github.com/Rerowros/wiki-mcp) — a research wiki that agents maintain through reviewed proposal branches, served as a remote MCP server on Cloudflare Workers.

<sub>Every image here is generated from code in [`scripts/`](scripts).</sub>
