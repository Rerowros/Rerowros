"""Renders the static profile SVGs (dark + light) into assets/. Run: python scripts/render_assets.py

Same look as rerowros.com: numbers and small labels in the site's own dot font, icons made of dots,
Byte in the header, lime only where something is "on". No frames or boxes: images are transparent
and sit straight on the GitHub page.

GitHub shows README images through <img>, which cannot load web fonts, so every dot is drawn as a
circle from scripts/dot_glyphs.json (a copy of src/lib/dots/glyphs.json from the site repo).
Everything is drawn at 880 px wide, the width of the profile README column.
"""
import json
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "assets"
W = 880

SANS = "'Geologica','Segoe UI',-apple-system,BlinkMacSystemFont,'Noto Sans',Helvetica,Arial,sans-serif"

# Site tokens (src/styles/global.css, dots.css). off/dim are ink at low alpha, like --dot-off/--dot-dim.
THEMES = {
    "dark": dict(ink="#f7f7f7", soft="#cacaca", muted="#a4a4a4", faint="#8a8a8a", line="#353535",
                 off="rgba(247,247,247,.11)", dim="rgba(247,247,247,.38)", bar="#3a3a3a", bar2="#5c5c5c",
                 acc="#b4fc25", acc_line="#426003", acc_soft="#5f8a12", alarm="#ff7f73",
                 head="#0e0e0e", strip="#353535", rgb="247,247,247"),
    "light": dict(ink="#0e0e0e", soft="#353535", muted="#444444", faint="#555555", line="#d6d6d6",
                  off="rgba(14,14,14,.09)", dim="rgba(14,14,14,.48)", bar="#cfcfcf", bar2="#a9a9a9",
                  acc="#4d7002", acc_line="#4d7002", acc_soft="#9cc25a", alarm="#a91518",
                  head="#ffffff", strip="#d6d6d6", rgb="14,14,14"),
}
LAMP = "#b4fc25"  # Byte's eyes and antenna lamp stay lime in both themes, his screen is always dark


def t(x, y, s, size=14, fill="", weight=400, anchor="start", extra=""):
    return (f'<text x="{x:g}" y="{y:g}" font-family="{SANS}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{escape(s)}</text>')


def svg(w, h, body, title, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(title)}"><title>{escape(title)}</title>'
            f'{f"<style>{style}</style>" if style else ""}{body}</svg>\n')


def hline(x1, x2, y, color):
    return f'<line x1="{x1:g}" y1="{y:g}" x2="{x2:g}" y2="{y:g}" stroke="{color}"/>'


def dotted(d, color, gap=5, width=2):
    """A connector drawn as a row of dots (round caps on zero-length dashes)."""
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" '
            f'stroke-dasharray="0 {gap}"/>')


# ---------------------------------------------------------------- dot font
GLYPHS = json.loads((HERE / "dot_glyphs.json").read_text(encoding="utf-8"))
CAP = GLYPHS["meta"]["capHeight"]
GAP = GLYPHS["meta"]["gap"]
DOT = GLYPHS["meta"]["dot"]  # dot diameter as a share of the grid step


def layout(s):
    """Port of src/lib/dots/layout.ts: returns (cells, width) in grid steps, rows from the capital top."""
    items, x = [], 0
    for raw in s:
        ch = GLYPHS["aliases"].get(raw, raw)
        if ch in GLYPHS["spaces"]:
            x += GLYPHS["spaces"][ch] + GAP
            continue
        g = GLYPHS["glyphs"].get(ch) or GLYPHS["glyphs"].get(ch.upper()) or GLYPHS["glyphs"]["?"]
        items.append((x, g))
        x += len(g["rows"][0]) + GAP
    cells = [(ix + col, g["y"] + r) for ix, g in items for r, row in enumerate(g["rows"])
             for col, on in enumerate(row) if on == "#"]
    return cells, max(x - GAP, 0)


def dotset(points, r, color, cls=""):
    """Many dots as one path: zero-length segments with round caps, ~12 bytes per dot."""
    if not points:
        return ""
    d = "".join(f"M{x:.1f} {y:.1f}h0" for x, y in points)
    c = f' class="{cls}"' if cls else ""
    return f'<path{c} stroke="{color}" stroke-width="{2 * r:.2f}" stroke-linecap="round" fill="none" d="{d}"/>'


def dots_width(s, step):
    return layout(s)[1] * step


def dots(x, y, s, step, fill, anchor="start"):
    """Dot text; y is the top of the capital letters."""
    cells, width = layout(s)
    w = width * step
    x0 = x - w if anchor == "end" else x - w / 2 if anchor == "middle" else x
    pts = [(x0 + (cx + .5) * step, y + (cy + .5) * step) for cx, cy in cells]
    return dotset(pts, step * DOT / 2, fill)


def label(x, y, s, fill, anchor="start", step=1.75, max_w=None):
    """Small dot-font label (cap height ~12 px), shrinks to fit max_w."""
    if max_w:
        step = min(step, max_w / max(dots_width(s, 1), 1))
    return dots(x, y, s, step, fill, anchor)


# ---------------------------------------------------------------- dot icons (7×7, '+' is the lamp)
ICONS = {
    "phone": [".#####.", ".#...#.", ".#...#.", ".#...#.", ".#...#.", ".#.+.#.", ".#####."],
    "laptop": [".......", ".#####.", ".#.+.#.", ".#...#.", ".#####.", "#######", "......."],
    "stack": ["#######", "#...+.#", "#######", ".......", "#######", "#...+.#", "#######"],
    "fork": ["+.....+", "#.....#", ".#...#.", "..#.#..", "...#...", "...#...", "...#..."],
    "pr": ["+..#...", "#.####.", "#..#..#", "#.....#", "#.....#", "#.....#", "#.....+"],
    "chat": [".....##", "...##.#", ".##..#.", "#...#..", ".##.#..", "...##..", "....+.."],
    "panel": ["#######", "#.....#", "#...+.#", "#.#.#.#", "#.#.#.#", "#.#.#.#", "#######"],
    "globe": ["..###..", ".#.#.#.", "#..#..#", "#######", "#..#..#", ".#.#.#.", "..###.."],
    "check": [".......", "......#", ".....#.", "#...#..", ".#.#...", "..#....", "......."],
    "close": ["#.....#", ".#...#.", "..#.#..", "...#...", "..#.#..", ".#...#.", "#.....#"],
}


def icon(name, x, y, step, c, fill=None, acc=None):
    on, lamp = [], []
    for r, row in enumerate(ICONS[name]):
        for col, ch in enumerate(row):
            if ch in "#+":
                (lamp if ch == "+" else on).append((x + (col + .5) * step, y + (r + .5) * step))
    rad = step * .34 * 1.25
    out = dotset(on, rad, fill or c["ink"])
    if lamp:
        out += dotset(lamp, rad, acc or c["acc"])
    return out


# ---------------------------------------------------------------- Byte (src/components/ui/ByteMark.astro)
BYTE_STYLE = ("@keyframes blink{0%,92%,100%{opacity:1}94%,97%{opacity:0}}"
              "@keyframes lamp{0%,80%,86%,100%{opacity:1}83%,89%{opacity:.25}}"
              ".lids{animation:blink 5.6s steps(1,end) infinite}.lamp{animation:lamp 7s steps(1,end) infinite}"
              "@media (prefers-reduced-motion:reduce){.lids,.lamp{animation:none}}")


def byte(x, y, size, c):
    s = size / 64
    dot = lambda col, row: (16 + col * 4, 27 + row * 4)
    grid = [dot(i % 9, i // 9) for i in range(45)]
    eyes = [dot(cc, 2) for cc in (2, 3, 5, 6)]
    lids = [dot(cc, rr) for cc in (2, 3, 5, 6) for rr in (1, 3)]
    return (f'<g transform="translate({x:g} {y:g}) scale({s:.4f})">'
            f'<path d="M32 12.5V7" stroke="{c["ink"]}" stroke-width="2.5" stroke-linecap="round"/>'
            f'<circle class="lamp" cx="32" cy="5" r="3.2" fill="{LAMP}" stroke="#426003"/>'
            f'<rect x="0.6" y="27" width="2.6" height="16" rx="1.3" fill="{c["strip"]}"/>'
            f'<rect x="60.8" y="27" width="2.6" height="16" rx="1.3" fill="{c["strip"]}"/>'
            f'<rect x="5.5" y="12.5" width="53" height="45" rx="16.5" fill="{c["head"]}" stroke="{c["ink"]}" stroke-width="2.5"/>'
            f'<rect x="12" y="21" width="40" height="28" rx="8.5" fill="#0b0b0b"/>'
            + dotset(grid, 1.25, "#262626")
            + dotset(eyes, 1.45, LAMP)
            + dotset(lids, 1.45, LAMP, "lids") + "</g>")


# ---------------------------------------------------------------- header
def header(c):
    H = 150
    b = []
    bx, by, bs = W - 132, 22, 112  # Byte
    cx, cy = bx + bs / 2, by + bs / 2
    # Dot field: brightest around Byte, fading out to the left, like the field behind him on the site
    rings = {}
    for gy in range(7, H, 14):
        for gx in range(7, W, 14):
            d = ((gx - cx) ** 2 + ((gy - cy) * 1.4) ** 2) ** .5
            a = round(max(0.0, 0.26 - d / 1900), 2)
            if a >= .04:
                rings.setdefault(a, []).append((gx, gy))
    for a, pts in sorted(rings.items()):
        b.append(dotset(pts, 1.1, f"rgba({c['rgb']},{a})"))
    b.append(byte(bx, by, bs, c))
    b.append(label(2, 22, "Iaroslav · software engineer", c["faint"]))
    b.append(t(0, 86, "Rerowros", 56, c["ink"], 700, extra='letter-spacing="-2"'))
    b.append(label(2, 108, "Android · Windows · backend · network core", c["soft"]))
    b.append(label(2, 128, "Rust · Kotlin · Go · Python · TypeScript", c["faint"]))
    return svg(W, H, "".join(b), "Rerowros — Iaroslav, software engineer: Rust, Kotlin, Go, Python, TypeScript",
               BYTE_STYLE)


# ---------------------------------------------------------------- one-line section banners
def banner(kind, title, subtitle, stats, c):
    H = 80
    b = [hline(0, W, .5, c["line"])]
    b.append(icon(kind, 0, 26, 4, c))
    b.append(t(46, 38, title, 18, c["ink"], 650, extra='letter-spacing="-0.3"'))
    b.append(t(46, 60, subtitle, 13, c["muted"]))
    cw = 132
    x0 = W - len(stats) * cw
    for k, (num, lab) in enumerate(stats):
        x = x0 + k * cw + 14
        b.append(f'<line x1="{x - 14}" y1="20" x2="{x - 14}" y2="{H - 14}" stroke="{c["line"]}"/>')
        b.append(dots(x, 20, num, 3, c["acc"] if k == 0 else c["ink"]))
        b.append(label(x, 51, lab, c["faint"], max_w=cw - 22))
    return svg(W, H, "".join(b), f"{title} — {subtitle}")


BANNERS = {
    "android": ("phone", {
        "en": ("VPN client for Android", "ClashFest fork on my mihomo core · Android 6+",
               [("0.85 s", "tap → VPN up"), ("0.2 s", "cold start"), ("599", "my commits")]),
        "ru": ("VPN-клиент для Android", "Форк ClashFest на моём ядре mihomo · Android 6+",
               [("0.85 с", "нажатие → VPN"), ("0.2 с", "холодный старт"), ("599", "моих коммитов")]),
    }),
    "windows": ("laptop", {
        "en": ("VPN client for Windows", "Tauri UI → IPC → privileged Rust service",
               [("26k", "lines of Rust"), ("163", "tests"), ("10/11", "Windows, x64")]),
        "ru": ("VPN-клиент для Windows", "Tauri → IPC → привилегированный сервис на Rust",
               [("26k", "строк Rust"), ("163", "теста"), ("10/11", "Windows, x64")]),
    }),
    "product": ("stack", {
        "en": ("The VPN service", "Backend behind both apps · private",
               [("~220k", "lines of code"), ("1.5k", "commits"), ("530+", "test files")]),
        "ru": ("VPN-сервис", "Бэкенд за обоими приложениями · приватный",
               [("~220k", "строк кода"), ("1.5k", "коммитов"), ("530+", "файлов тестов")]),
    }),
    "mihomo": ("fork", {
        "en": ("Rerowros/veles", "My mihomo fork · core of the Windows app · v1.19.34",
               [("9", "releases"), ("~34k", "lines of Go"), ("2", "upstream PRs")]),
        "ru": ("Rerowros/veles", "Мой форк mihomo · ядро Windows-приложения · v1.19.34",
               [("9", "релизов"), ("~34k", "строк Go"), ("2", "PR в upstream")]),
    }),
    "upstream": ("pr", {
        "en": ("Upstream cores", "Fixes and reports in mihomo and Xray-core",
               [("2", "merged, mihomo"), ("1", "Xray vuln fixed"), ("2", "Xray bugs")]),
        "ru": ("Upstream-ядра", "Фиксы и отчёты в mihomo и Xray-core",
               [("2", "в mihomo"), ("1", "уязвимость Xray"), ("2", "бага в Xray")]),
    }),
    "clashfest": ("pr", {
        "en": ("Nemu-x/ClashFest", "Core contributor · open-source Android client · 265 stars",
               [("30", "merged PRs"), ("+19.6k", "lines"), ("~15%", "of codebase")]),
        "ru": ("Nemu-x/ClashFest", "Core contributor · open-source Android-клиент · 265 звёзд",
               [("30", "PR смёржено"), ("+19.6k", "строк"), ("~15%", "всего кода")]),
    }),
    "tg-recall": ("chat", {
        "en": ("tg-recall", "Local-first Telegram archive for AI agents · Python",
               [("149", "tests"), ("11k", "lines"), ("MCP", "tg:// links")]),
        "ru": ("tg-recall", "Локальный архив Telegram для AI-агентов · Python",
               [("149", "тестов"), ("11k", "строк"), ("MCP", "ссылки tg://")]),
    }),
    "pasarguard": ("panel", {
        "en": ("PasarGuard", "Contributor · open-source VPN panel and node · 2.9k stars",
               [("22", "merged PRs"), ("+3.9k", "lines"), ("2", "repos")]),
        "ru": ("PasarGuard", "Контрибьютор · open-source VPN-панель и нода · 2.9k звёзд",
               [("22", "смёржено"), ("+3.9k", "строк"), ("2", "репо")]),
    }),
}


# ---------------------------------------------------------------- shared chart pieces
def heading(c, title, subtitle):
    return (t(0, 26, title, 20, c["ink"], 650, extra='letter-spacing="-0.4"')
            + label(1, 40, subtitle, c["faint"], max_w=W - 2))


def hbar(x, y, w, h, fill):
    return f'<rect x="{x:g}" y="{y:g}" width="{max(w, h):.1f}" height="{h}" rx="{h / 2:g}" fill="{fill}"/>'


# ---------------------------------------------------------------- architecture
def box(x, y, w, h, title, lines, c, sub=None, hl=False):
    out = [f'<rect x="{x + .75}" y="{y}" width="{w - 1.5}" height="{h}" rx="16" fill="none" '
           f'stroke="{c["acc"] if hl else c["line"]}" stroke-width="{1.5 if hl else 1}"/>',
           t(x + 16, y + 28, title, 15, c["ink"], 650)]
    yy = y + 40
    if sub:
        out.append(label(x + 17, yy, sub, c["acc"] if hl else c["faint"], max_w=w - 30))
        yy += 32
    else:
        yy += 18
    for ln in lines:
        out.append(t(x + 16, yy, ln, 13, c["muted"]))
        yy += 19
    return "".join(out)


def arrow(x1, y1, x2, y2, c, strong=False):
    """Dotted connector with a small dot arrowhead pointing right/left/down."""
    col = c["acc"] if strong else c["faint"]
    out = dotted(f"M{x1} {y1}L{x2} {y2}", col, 5, 2.2 if strong else 1.8)
    dx, dy = (x2 > x1) - (x2 < x1), (y2 > y1) - (y2 < y1)
    head = [(x2, y2), (x2 - 4 * dx - 4 * dy, y2 - 4 * dy - 4 * dx), (x2 - 4 * dx + 4 * dy, y2 - 4 * dy + 4 * dx)]
    out += dotset(head, 1.5 if strong else 1.3, col)
    return out


def architecture(c):
    H = 440
    b = [heading(c, "How the service fits together", "Private code · ~220k lines · 1.5k commits")]
    b.append(box(0, 78, 220, 156, "Telegram bot · Mini App", ["sign-up, payments", "support, referrals",
                                                               "several brands"], c, sub="Python · aiogram"))
    b.append(box(280, 78, 320, 156, "Backend", ["traffic ledger with rollover", "payments reconciled, not trusted",
                                                "idempotent admin via outbox"], c, sub="Next.js · Prisma · Postgres"))
    b.append(box(660, 78, 220, 156, "VPN panel", ["users, limits, traffic", "node configs, rollout"], c,
                 sub="Xray · REALITY · XHTTP"))
    b.append(arrow(228, 152, 272, 152, c) + label(250, 136, "orders", c["faint"], "middle", 1.5))
    b.append(arrow(608, 140, 652, 140, c) + label(630, 124, "users", c["faint"], "middle", 1.5))
    b.append(arrow(652, 176, 608, 176, c) + label(630, 186, "traffic", c["faint"], "middle", 1.5))

    b.append(dotted("M440 240V262H110V288", c["faint"], 5, 1.8))
    b.append(arrow(110, 288, 110, 300, c))
    b.append(label(275, 270, "subscription link", c["faint"], "middle", 1.5))
    b.append(dotted("M770 240V278H365", c["faint"], 5, 1.8))
    for x in (365, 595):
        b.append(arrow(x, 280, x, 300, c))
    b.append(label(760, 286, "node configs", c["faint"], "end", 1.5))

    b.append(box(0, 308, 220, 116, "Clients", ["Windows · Tauri + Rust", "Android · Kotlin"], c,
                 sub="mihomo core, my fork", hl=True))
    b.append(box(280, 308, 170, 116, "Front node", ["entry for mobile", "whitelist networks"], c))
    b.append(box(510, 308, 170, 116, "Exit node", ["abroad, clean IP"], c))
    b.append(f'<rect x="741" y="309" width="138" height="114" rx="16" fill="none" stroke="{c["faint"]}" '
             f'stroke-width="1.8" stroke-linecap="round" stroke-dasharray="0 6"/>')
    b.append(icon("globe", 796, 338, 4, c))
    b.append(t(810, 394, "Internet", 15, c["ink"], 650, "middle"))
    for x1, x2 in ((228, 272), (458, 502), (688, 732)):
        b.append(arrow(x1, 366, x2, 366, c, strong=True))
    return svg(W, H, "".join(b), "How the service fits together: Telegram bot, backend, VPN panel, clients, front and exit nodes")


# ---------------------------------------------------------------- REALITY matrix
def reality(c):
    H = 292
    b = [heading(c, "REALITY that still connects to current Xray",
                 "mihomo → real Xray REALITY server on 127.0.0.1 · VLESS over TCP · interop test")]
    cols, cx0, cw, rh, top = ["Xray 26.3.27", "26.7.28", "26.9.9"], 470, 136, 44, 76
    for i, col in enumerate(cols):
        b.append(label(cx0 + i * cw + cw / 2, top, col, c["faint"], "middle"))
    b.append(hline(0, W, top + 22, c["line"]))
    rows = [("upstream · chrome", "", "ynn", False), ("upstream · firefox", "ML-KEM on", "ynn", False),
            ("upstream · no fingerprint", "", "nnn", False), ("my fork · chrome/firefox/safari", "ML-KEM on", "yyy", True)]
    for r, (name, note, res, hl) in enumerate(rows):
        y = top + 22 + r * rh
        if hl:
            b.append(f'<circle cx="5" cy="{y + rh / 2:g}" r="3.2" fill="{c["acc"]}"/>')
        b.append(t(18 if hl else 0, y + 27, name, 14, c["ink"], 650 if hl else 400))
        if note:
            b.append(label(290, y + 16, note, c["faint"]))
        for i, ch in enumerate(res):
            ok = ch == "y"
            col = c["acc"] if ok else c["alarm"]
            x = cx0 + i * cw + cw / 2 - 40
            b.append(icon("check" if ok else "close", x, y + 14, 2.4, c, fill=col))
            b.append(label(x + 24, y + 16, "connects" if ok else "fails", col))
        b.append(hline(0, W, y + rh, c["line"]))
    b.append(label(1, 278, "Patches: current Xray client version, Firefox 148 / Safari 26.3 uTLS fingerprints, "
                           "opt-in X25519MLKEM768", c["faint"], max_w=W - 2))
    return svg(W, H, "".join(b), "REALITY compatibility: upstream mihomo vs my fork across Xray versions")


# ---------------------------------------------------------------- XHTTP upload chart
def xhttp(c):
    H = 330
    b = [heading(c, "Parallel XHTTP uploads: 5–8× faster upload",
                 "Upload, Mbit/s · 150 ms RTT · mihomo → real Xray 26.3.27 · packet-up (CDN lines)")]
    b.append(hbar(0, 70, 22, 8, c["bar2"]) + label(30, 68, "upstream: 1 request in flight", c["muted"]))
    b.append(hbar(330, 70, 22, 8, c["acc"]) + label(360, 68, "my fork: up to 8 in flight", c["muted"]))
    x0, scale, top = 200, 36.0, 104
    for v in (0, 5, 10, 15):
        x = x0 + v * scale
        b.append(dotted(f"M{x} {top - 6}V{top + 4 * 46 - 8}", c["line"], 6, 1.4))
        b.append(label(x, top + 4 * 46, str(v), c["faint"], "middle"))
    rows = [("POST · HTTP/2", 2.3, 12.3), ("GET + headers · HTTP/2", 1.8, 12.9),
            ("POST · HTTP/1.1", 1.8, 13.8), ("GET + headers · HTTP/1.1", 2.4, 11.5)]
    for i, (name, a, n8) in enumerate(rows):
        y = top + i * 46
        b.append(t(x0 - 14, y + 18, name, 13, c["soft"], 400, "end"))
        b.append(hbar(x0, y, a * scale, 12, c["bar2"]))
        b.append(label(x0 + a * scale + 8, y, f"{a}", c["faint"]))
        b.append(hbar(x0, y + 16, n8 * scale, 12, c["acc"]))
        b.append(label(x0 + n8 * scale + 8, y + 16, f"{n8}", c["ink"]))
        b.append(dots(W, y + 4, f"×{n8 / a:.1f}", 2.6, c["acc"], "end"))
    b.append(label(1, 312, "16 MiB transfers sha256-checked both ways on Xray 26.3.27, 26.7.28, 26.9.9", c["faint"]))
    return svg(W, H, "".join(b), "XHTTP packet-up upload throughput: upstream mihomo vs my fork")


# ---------------------------------------------------------------- Android: tap to first request
def android_connect(c):
    H = 300
    b = [heading(c, "Tap “connect” → first request through the VPN",
                 "Seconds, lower is better · realme RMX8899, Android 16, Wi-Fi · measured over adb")]
    rows = [("My app 1.1.5", 0.85, "median of 5", c["acc"]), ("My app 1.1.4", 1.35, "3 runs", c["acc_soft"]),
            ("ClashFest", 1.56, "3 runs", c["bar2"]), ("INCY 3.7.0", 1.56, "3 runs", c["bar2"])]
    x0, scale, top = 130, 330.0, 74
    for v in (0, 0.5, 1.0, 1.5):
        x = x0 + v * scale
        b.append(dotted(f"M{x} {top - 4}V{top + 4 * 36 - 4}", c["line"], 6, 1.4))
        b.append(label(x, top + 4 * 36 + 4, f"{v:g} s", c["faint"], "middle"))
    for i, (name, v, note, fill) in enumerate(rows):
        y = top + i * 36
        b.append(t(x0 - 14, y + 19, name, 13, c["ink"] if i == 0 else c["soft"], 650 if i == 0 else 400, "end"))
        b.append(hbar(x0, y + 6, v * scale, 18, fill))
        b.append(dots(x0 + v * scale + 10, y + 8, f"{v:.2f} s", 2, c["ink"] if i == 0 else c["muted"]))
        b.append(label(x0 + v * scale + 80, y + 9, note, c["faint"]))
    b.append(label(1, 256, "1.1.4 vs ClashFest vs INCY: one rough session on 29.09.2026, 3 runs each, different exits.",
                   c["faint"], max_w=W - 2))
    b.append(label(1, 276, "1.1.5 drops a 500 ms wait and a second config pass: separate session, 5 runs, "
                           "1.1.4 median 1.41 s.", c["faint"], max_w=W - 2))
    return svg(W, H, "".join(b), "Time from tap to first request through the VPN: my app 1.1.5 0.85 s, ClashFest and INCY 1.56 s")


def main():
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.svg"):
        old.unlink()
    for name, fn in (("header", header), ("service-architecture", architecture), ("mihomo-reality", reality),
                     ("mihomo-xhttp", xhttp), ("android-connect", android_connect)):
        for theme, c in THEMES.items():
            (OUT / f"{name}-{theme}.svg").write_text(fn(c), encoding="utf-8")
    for name, (kind, langs) in BANNERS.items():
        for lang, args in langs.items():
            suffix = "" if lang == "en" else "-ru"
            for theme, c in THEMES.items():
                (OUT / f"banner-{name}{suffix}-{theme}.svg").write_text(banner(kind, *args, c), encoding="utf-8")
    print(len(list(OUT.iterdir())), "files in", OUT)


if __name__ == "__main__":
    main()
