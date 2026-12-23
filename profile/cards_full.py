"""Full-width profile cards: header, about, stack, activity, footer."""

from __future__ import annotations

import json
from html import escape

from kit import (
    PALETTES,
    bracket_frame,
    dot_grid,
    fit_size,
    hairline,
    icon,
    section_bar,
    svg_doc,
    text,
    text_width,
    truncate,
    wrap,
)

PAD_D = 44
PAD_M = 22


def _foot(w: int, h: int, p: dict, left: str, right: str, mobile: bool = False) -> str:
    pad = PAD_M if mobile else PAD_D
    fs = 9.5 if mobile else 11
    y = h - (24 if mobile else 30)
    parts = [hairline(pad, y, w - pad, y, p["line"])]
    l = truncate(left, "mono", fs, (w - pad * 2) * 0.55)
    r = truncate(right, "mono", fs, (w - pad * 2) * 0.43)
    parts.append(text(pad, y + fs + 6, l, "m", fs, p["smoke"], tracking=0.6))
    parts.append(text(w - pad, y + fs + 6, r, "m", fs, p["smoke"], anchor="end", tracking=0.6))
    return "".join(parts)


def _logo(x: float, y: float, color: str, accent: str, unit: float = 1.0) -> str:
    # Stencil U — two uprights and a foot, lifted from the site favicon.
    u = unit
    return (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{5 * u:.1f}" height="{22 * u:.1f}" fill="{color}"/>'
        f'<rect x="{x + 13 * u:.1f}" y="{y:.1f}" width="{5 * u:.1f}" height="{22 * u:.1f}" fill="{color}"/>'
        f'<rect x="{x + 5 * u:.1f}" y="{y + 17 * u:.1f}" width="{8 * u:.1f}" height="{5 * u:.1f}" fill="{accent}"/>'
    )


# ---------------------------------------------------------------------------
# Header
# ---------------------------------------------------------------------------


def build_header(cfg: dict, data: dict, theme: str, mobile: bool) -> str:
    p = PALETTES[theme]
    h = cfg["header"]
    if mobile:
        return _header_mobile(cfg, h, p)
    return _header_desktop(cfg, h, p)


def _header_desktop(cfg: dict, h: dict, p: dict) -> str:
    W, H = 1280, 440
    body: list[str] = [f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>', dot_grid(W, H, p)]
    body.append(bracket_frame(W, H, p))

    # top bar
    body.append(
        _logo(42, 17, p["text"], p["accent"])
        + text(84, 35, "uzair.is-a.dev", "m", 14, p["muted"], tracking=1.2)
        + f'<circle class="pulse" cx="1010" cy="29" r="4" fill="{p["accent"]}"/>'
        + text(1024, 34, "SYSTEM ONLINE", "mm", 12, p["muted"], tracking=2)
        + text(1236, 34, "AJK, PK", "m", 12, p["smoke"], anchor="end", tracking=2)
        + hairline(0, 52.5, W, 52.5, p["line"])
    )

    # moving scan band
    body.append(
        '<defs><linearGradient id="scanGrad" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0" stop-color="{p["text"]}" stop-opacity="0"/>'
        f'<stop offset="0.5" stop-color="{p["text"]}" stop-opacity="0.055"/>'
        f'<stop offset="1" stop-color="{p["text"]}" stop-opacity="0"/>'
        "</linearGradient></defs>"
        '<rect class="scan" x="0" y="54" width="240" height="340" fill="url(#scanGrad)" opacity="0.8"/>'
    )

    # overline
    body.append(f'<rect x="{PAD_D}" y="96" width="28" height="2" fill="{p["accent"]}"/>')
    body.append(text(PAD_D + 40, 103, h["overline"], "mm rise", 14, p["muted"], tracking=2.6))

    # name
    size = min(
        fit_size(h["word1"], "display", 600, 140, tracking=3),
        fit_size(h["word2"], "display", 640, 140, tracking=3),
    )
    base1 = 226
    base2 = base1 + size * 0.82
    body.append(
        text(PAD_D - 4, base1, h["word1"], "d type", size, p["pure"], tracking=3, extra='style="--d:.15s"')
    )
    body.append(
        f'<text x="{PAD_D + 6:.1f}" y="{base2:.1f}" class="d rise" font-size="{size:.1f}" fill="none" '
        f'stroke="{p["text"]}" stroke-opacity="0.62" stroke-width="2" letter-spacing="3" '
        f'style="--d:.35s">{escape(h["word2"])}</text>'
    )
    # accent full stop after the outlined word
    w2 = text_width(h["word2"], "display", size, 3)
    body.append(
        f'<rect x="{PAD_D + 6 + w2 + 14:.1f}" y="{base2 - 14:.1f}" width="14" height="14" fill="{p["accent"]}" '
        'class="fade" style="--d:.9s"/>'
    )

    # tagline
    tag_lines = wrap(h["tagline"], "body", 19, 660, max_lines=2)
    ty = base2 + 32
    for i, line in enumerate(tag_lines):
        body.append(
            text(PAD_D, ty + i * 26, line, "b rise", 19, p["bone"], extra=f'style="--d:{0.55 + i * 0.08:.2f}s"')
        )

    # spec panel
    px, py, pw, ph = 780, 86, 456, 278
    body.append(
        f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="{p["surface"]}" stroke="{p["line"]}" stroke-width="1"/>'
    )
    body.append(
        f'<rect x="{px}" y="{py}" width="3" height="{ph}" fill="{p["accent"]}" class="flip" style="--d:.3s;transform-origin:50% 0"/>'
    )
    rows = [
        ("LOCATION", cfg["location"].upper()),
        ("FOCUS", "LOW-LEVEL SYSTEMS · SECURITY"),
        ("STACK", "RUST · C · NEXT.JS · ANDROID"),
        ("UPSTREAM", "LINUX KERNEL · GNU COREUTILS"),
        ("STATUS", "ONLINE"),
    ]
    for i, (label, value) in enumerate(rows):
        ry = py + 38 + i * 40
        if i:
            body.append(hairline(px + 24, ry - 26, px + pw - 24, ry - 26, p["line"]))
        cls_v = "mm rise"
        vfill = p["bone"]
        if label == "STATUS":
            vfill = p["accent"]
            body.append(f'<circle class="pulse" cx="{px + 128}" cy="{ry - 4}" r="4" fill="{p["accent"]}"/>')
        body.append(text(px + 24, ry, label, "m rise", 11, p["smoke"], tracking=1.8, extra=f'style="--d:{0.45 + i * 0.07:.2f}s"'))
        body.append(
            text(px + 140, ry, value, f"{cls_v}", 14, vfill, tracking=0.8, extra=f'style="--d:{0.5 + i * 0.07:.2f}s"')
        )

    # waveform strip inside the bottom of the panel
    wave = "M0 18 " + " ".join(
        f"L{x} {18 + (8 if i % 2 == 0 else -7) * ((i % 5) + 1) / 4:.1f}"
        for i, x in enumerate(range(16, 409, 16))
    )
    body.append(
        f'<g transform="translate({px + 22} {py + ph - 42})" opacity="0.75">'
        f'<path d="{wave}" fill="none" stroke="{p["accent_dim"]}" stroke-width="1.2"/>'
        f'<path d="{wave}" fill="none" stroke="{p["accent"]}" stroke-width="1.2" class="draw" style="--len:520;--d:.9s" opacity="0.85"/>'
        "</g>"
    )

    body.append(_foot(W, H, p, "EST. 2023 · AJK, PAKISTAN", "SECURE BY DESIGN · OPEN BY DEFAULT"))
    title = f'{cfg["name"]} — {cfg["role"]}, {cfg["location"]}'
    return svg_doc(W, H, title, "".join(body), {"display", "mono", "mono-med", "body", "body-med"})


def _header_mobile(cfg: dict, h: dict, p: dict) -> str:
    W, H = 360, 500
    body: list[str] = [f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>', dot_grid(W, H, p, step=18)]
    body.append(bracket_frame(W, H, p, inset=10, arm=12))

    body.append(
        _logo(20, 12, p["text"], p["accent"], 0.8)
        + text(50, 28, "uzair.is-a.dev", "m", 11, p["muted"], tracking=0.8)
        + f'<circle class="pulse" cx="321" cy="23" r="3.5" fill="{p["accent"]}"/>'
        + text(311, 28, "ONLINE", "mm", 9.5, p["muted"], anchor="end", tracking=1.6)
        + hairline(0, 40.5, W, 40.5, p["line"])
    )

    # overline (two short lines keeps it legible at 360)
    body.append(f'<rect x="{PAD_M}" y="64" width="18" height="2" fill="{p["accent"]}"/>')
    body.append(text(PAD_M + 26, 69, "SYSTEMS ARCHITECT", "mm rise", 10.5, p["muted"], tracking=1.6))
    body.append(text(PAD_M, 88, "SECURITY RESEARCHER", "mm rise", 10.5, p["muted"], tracking=1.6, extra='style="--d:.1s"'))

    size = min(
        fit_size(h["word1"], "display", W - PAD_M * 2 - 4, 104, tracking=2),
        fit_size(h["word2"], "display", W - PAD_M * 2 - 4, 104, tracking=2),
    )
    base1 = 190
    base2 = base1 + size * 0.82
    body.append(text(PAD_M - 2, base1, h["word1"], "d type", size, p["pure"], tracking=2, extra='style="--d:.1s"'))
    body.append(
        f'<text x="{PAD_M + 2:.1f}" y="{base2:.1f}" class="d rise" font-size="{size:.1f}" fill="none" '
        f'stroke="{p["text"]}" stroke-opacity="0.62" stroke-width="1.8" letter-spacing="2" '
        f'style="--d:.3s">{escape(h["word2"])}</text>'
    )
    w2 = text_width(h["word2"], "display", size, 2)
    body.append(
        f'<rect x="{PAD_M + 2 + w2 + 8:.1f}" y="{base2 - 10:.1f}" width="10" height="10" fill="{p["accent"]}" class="fade" style="--d:.8s"/>'
    )

    tag_y = base2 + 34
    for i, line in enumerate(h.get("tagline_mobile") or wrap(h["tagline"], "body", 14.5, W - PAD_M * 2, 3)):
        body.append(
            text(PAD_M, tag_y + i * 21, line, "b rise", 14.5, p["bone"], extra=f'style="--d:{0.45 + i * 0.07:.2f}s"')
        )

    # condensed spec panel
    px, py, pw = PAD_M, 368, W - PAD_M * 2
    rows = [
        ("LOCATION", cfg["location"].upper(), False),
        ("UPSTREAM", "LINUX · COREUTILS", False),
        ("STATUS", "ONLINE", True),
    ]
    ph = 22 + len(rows) * 19
    body.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="{p["surface"]}" stroke="{p["line"]}"/>')
    body.append(f'<rect x="{px}" y="{py}" width="2.5" height="{ph}" fill="{p["accent"]}" class="flip" style="--d:.3s;transform-origin:50% 0"/>')
    for i, (label, value, hot) in enumerate(rows):
        ry = py + 25 + i * 19
        if hot:
            body.append(f'<circle class="pulse" cx="{px + 86}" cy="{ry - 3.5}" r="3" fill="{p["accent"]}"/>')
        body.append(text(px + 14, ry, label, "m", 9.2, p["smoke"], tracking=1.0))
        body.append(text(px + 98, ry, value, "mm", 11.2, p["accent"] if hot else p["bone"], tracking=0.5))

    body.append(_foot(W, H, p, "AJK, PK · EST. 2023", "OPEN BY DEFAULT", mobile=True))
    title = f'{cfg["name"]} — {cfg["role"]}, {cfg["location"]}'
    return svg_doc(W, H, title, "".join(body), {"display", "mono", "mono-med", "body"}, extra_css=".none{}")


# ---------------------------------------------------------------------------
# About
# ---------------------------------------------------------------------------


def build_about(cfg: dict, data: dict, theme: str, mobile: bool) -> str:
    p = PALETTES[theme]
    a = cfg["about"]
    if not mobile:
        W, H = 1280, 360
        body: list[str] = [f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>']
        bar, top = section_bar(W, p, "01 — ABOUT", a["command"])
        body.append(bar)
        for i, line in enumerate(a["lines"]):
            y = 100 + i * 38
            d = 0.15 + i * 0.1
            body.append(text(PAD_D, y, "›", "mm rise", 17, p["accent"], extra=f'style="--d:{d:.2f}s"'))
            body.append(text(PAD_D + 22, y, line["key"], "mm rise", 14, p["smoke"], tracking=1.4, extra=f'style="--d:{d + 0.03:.2f}s"'))
            body.append(text(PAD_D + 146, y, line["text"], "m rise", 16.5, p["bone"], extra=f'style="--d:{d + 0.06:.2f}s"'))

        # mission panel
        px, py, pw, ph = 936, 74, 300, 230
        body.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="{p["surface"]}" stroke="{p["line"]}"/>')
        body.append(f'<rect x="{px}" y="{py}" width="{pw}" height="2" fill="{p["accent"]}" class="grow" style="--d:.4s"/>')
        body.append(text(px + 22, py + 34, "MISSION", "mm rise", 11, p["smoke"], tracking=2.4, extra='style="--d:.35s"'))
        words = ["SECURE", "BY DESIGN", "OPEN BY", "DEFAULT"]
        for i, word in enumerate(words):
            y = py + 84 + i * 39
            cls = "d rise"
            fill = p["pure"]
            if i >= 2:
                fill = "none"
                body.append(
                    f'<text x="{px + 22}" y="{y}" class="{cls}" font-size="46" fill="none" stroke="{p["text"]}" '
                    f'stroke-opacity="0.6" stroke-width="1.6" letter-spacing="1.4" style="--d:{0.5 + i * 0.1:.2f}s">{escape(word)}</text>'
                )
            else:
                body.append(text(px + 22, y, word, cls, 46, fill, tracking=1.4, extra=f'style="--d:{0.5 + i * 0.1:.2f}s"'))

        # left column accent rule
        body.append(f'<rect x="{PAD_D}" y="306" width="{px - PAD_D - 20}" height="1" fill="{p["line"]}"/>')
        body.append(text(PAD_D, 328, cfg["footer"]["host"], "m", 11, p["smoke"], tracking=0.8))
        body.append(text(PAD_D + 84, 328, "~ %", "m", 11, p["accent"], tracking=0.8))
        body.append(f'<rect class="blink" x="{PAD_D + 122}" y="318" width="7" height="11" fill="{p["accent"]}"/>')
        body.append(text(W - PAD_D, 328, "SECURE BY DESIGN · OPEN BY DEFAULT", "m", 10.5, p["smoke"], anchor="end", tracking=1.2))
        title = "About Uzair Mughal"
        return svg_doc(W, H, title, "".join(body), {"display", "mono", "mono-med"})

    # mobile
    W, H = 360, 330
    body = [f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>']
    bar, top = section_bar(W, p, "01 — ABOUT", a["command"], mobile=True)
    body.append(bar)
    for i, line in enumerate(a["lines"]):
        y = 66 + i * 27
        d = 0.12 + i * 0.09
        body.append(text(PAD_M, y, "›", "mm rise", 12, p["accent"], extra=f'style="--d:{d:.2f}s"'))
        body.append(text(PAD_M + 12, y, line["key"], "mm rise", 10, p["smoke"], tracking=1.0, extra=f'style="--d:{d + 0.03:.2f}s"'))
        body.append(text(PAD_M + 84, y, line["short"], "m rise", 11, p["bone"], extra=f'style="--d:{d + 0.06:.2f}s"'))
    body.append(hairline(PAD_M, 196, W - PAD_M, 196, p["line"]))
    body.append(f'<rect x="{PAD_M}" y="196" width="46" height="1.5" fill="{p["accent"]}"/>')
    body.append(text(PAD_M, 228, "SECURE BY DESIGN", "d rise", 29, p["pure"], tracking=1.2, extra='style="--d:.45s"'))
    body.append(
        f'<text x="{PAD_M}" y="260" class="d rise" font-size="29" fill="none" stroke="{p["text"]}" stroke-opacity="0.6" '
        f'stroke-width="1.4" letter-spacing="1.2" style="--d:.55s">OPEN BY DEFAULT</text>'
    )
    body.append(_foot(W, H, p, cfg["footer"]["host"] + " ~ %", "ABOUT", mobile=True))
    return svg_doc(W, H, "About Uzair Mughal", "".join(body), {"display", "mono", "mono-med"})


# ---------------------------------------------------------------------------
# Stack
# ---------------------------------------------------------------------------


def _pill(x: float, y: float, p: dict, slug: str, label: str, mobile: bool = True) -> tuple[str, float]:
    fs = 10.5
    h = 24
    tw = text_width(label, "mono", fs)
    w = 10 + 13 + 6 + tw + 10
    out = [
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" fill="{p["surface"]}" stroke="{p["line2"]}"/>',
        icon(slug, x + 9, y + (h - 12) / 2, 12, p["bone"]),
        text(x + 27, y + 16, label, "m", fs, p["bone"]),
    ]
    return "".join(out), w


def build_stack(cfg: dict, data: dict, theme: str, mobile: bool) -> str:
    p = PALETTES[theme]
    s = cfg["stack"]
    if not mobile:
        W, H = 1280, 330
        body: list[str] = [f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>']
        bar, top = section_bar(W, p, "02 — STACK", s["command"])
        body.append(bar)
        body.append(dot_grid(W, H, p, opacity=0.5))
        col_x = [PAD_D, 456, 868]
        for ci, group in enumerate(s["groups"]):
            x = col_x[ci]
            if ci:
                body.append(hairline(x - 26, 72, x - 26, 268, p["line"]))
            body.append(f'<rect x="{x}" y="78" width="7" height="7" fill="{p["accent"]}"/>')
            body.append(text(x + 16, 86, group["title"], "mm rise", 13, p["bone"], tracking=2.0, extra=f'style="--d:{0.1 + ci * 0.08:.2f}s"'))
            body.append(text(x + 348, 86, f"{len(group['items']):02d}", "m rise", 11, p["smoke"], anchor="end", tracking=1.2, extra=f'style="--d:{0.14 + ci * 0.08:.2f}s"'))
            body.append(hairline(x, 100, x + 348, 100, p["line"]))
            for ii, item in enumerate(group["items"]):
                y = 134 + ii * 31
                d = 0.2 + ci * 0.08 + ii * 0.05
                body.append(
                    f'<g class="rise" style="--d:{d:.2f}s">'
                    + icon(item["icon"], x, y - 15, 18, p["muted"] if ii else p["accent"])
                    + text(x + 30, y, item["label"], "bm", 16.5, p["bone"])
                    + "</g>"
                )
                body.append(hairline(x, y + 13, x + 348, y + 13, p["line"], opacity=0.6))
        body.append(_foot(W, H, p, "TOOLCHAIN", "DAILY DRIVERS · 2026"))
        return svg_doc(W, H, "Stack: low-level, web, security and mobile", "".join(body), {"mono", "mono-med", "body-med"})

    # mobile
    W, H = 360, 366
    body = [f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>']
    bar, top = section_bar(W, p, "02 — STACK", s["command"], mobile=True)
    body.append(bar)
    y = 56
    for gi, group in enumerate(s["groups"]):
        body.append(f'<rect x="{PAD_M}" y="{y + 2}" width="5" height="5" fill="{p["accent"]}"/>')
        body.append(text(PAD_M + 12, y + 8, group["title"], "mm", 9.5, p["bone"], tracking=1.5))
        y += 18
        cx = PAD_M
        for item in group["items"]:
            pill, w = _pill(cx, y, p, item["icon"], item["label"])
            if cx + w > W - PAD_M:
                cx = PAD_M
                y += 28
                pill, w = _pill(cx, y, p, item["icon"], item["label"])
            body.append(pill)
            cx += w + 6
        y += 36
    body.append(_foot(W, H, p, "TOOLCHAIN", "DAILY DRIVERS", mobile=True))
    return svg_doc(W, H, "Stack: low-level, web, security and mobile", "".join(body), {"mono", "mono-med"})


# ---------------------------------------------------------------------------
# Activity (contribution bars + streak tiles)
# ---------------------------------------------------------------------------


def build_activity(cfg: dict, data: dict, theme: str, mobile: bool) -> str:
    p = PALETTES[theme]
    a = cfg["activity"]
    cal = data["calendar"]
    days = [d for d in cal["days"]]
    # bucket into 26 weeks (desktop) / 13 weeks (mobile), oldest -> newest
    buckets_n = 13 if mobile else 26
    buckets = []
    chunk = max(1, len(days) // buckets_n)
    for i in range(0, len(days), chunk):
        part = days[i : i + chunk]
        if part:
            buckets.append(sum(d["count"] for d in part))
    buckets = buckets[-buckets_n:]
    peak = max(buckets) or 1

    if not mobile:
        W, H = 1280, 300
        body: list[str] = [f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>']
        bar, top = section_bar(W, p, "05 — ACTIVITY", a["command"])
        body.append(bar)
        # streak tiles on the left
        tiles = [
            ("TOTAL · 1Y", f"{cal['total']:,}"),
            ("CURRENT STREAK", f"{cal['currentStreak']}d"),
            ("LONGEST STREAK", f"{cal['longestStreak']}d"),
        ]
        for i, (label, value) in enumerate(tiles):
            y = 104 + i * 58
            body.append(text(PAD_D, y, label, "mm rise", 11, p["smoke"], tracking=1.8, extra=f'style="--d:{0.1 + i * 0.08:.2f}s"'))
            body.append(text(PAD_D, y + 34, value, "d rise", 38, p["pure"] if i == 0 else p["bone"], tracking=1, extra=f'style="--d:{0.14 + i * 0.08:.2f}s"'))
            if i < 2:
                body.append(hairline(PAD_D, y + 44, PAD_D + 190, y + 44, p["line"]))
        # accent tick by total
        body.append(f'<rect x="{PAD_D - 14}" y="86" width="2" height="40" fill="{p["accent"]}"/>')

        # bar chart
        gx, gy, gw, gh = 300, 88, 936, 140
        body.append(hairline(300, 74, 1236, 74, p["line"]))
        body.append(text(gx, 64, "CONTRIBUTIONS / WEEK", "m", 10.5, p["smoke"], tracking=1.4))
        slot = gw / len(buckets)
        bw = slot * 0.56
        for frac in (0.33, 0.66):
            gy_line = gy + gh * (1 - frac) + 0.5
            body.append(hairline(gx, gy_line, gx + gw, gy_line, p["line"]))
        for i, count in enumerate(buckets):
            x = gx + i * slot + (slot - bw) / 2
            is_last = i == len(buckets) - 1
            d = 0.2 + i * 0.025
            if count <= 0:
                body.append(f'<rect x="{x:.1f}" y="{gy + gh - 3:.1f}" width="{bw:.1f}" height="3" fill="{p["line2"]}"/>')
                continue
            ratio = count / peak
            bh = max(5, ratio ** 0.72 * gh)
            y = gy + gh - bh
            fill = p["accent"] if is_last else (p["accent_mid"] if ratio >= 0.5 else p["smoke"])
            body.append(
                f'<rect class="flip" x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{fill}" '
                f'style="--d:{d:.2f}s;transform-origin:50% 100%"/>'
            )
        body.append(hairline(gx, gy + gh + 0.5, gx + gw, gy + gh + 0.5, p["line2"]))
        # axis labels
        if days:
            first = days[0]["date"][:7]
            last = days[-1]["date"][:7]
            body.append(text(gx, gy + gh + 24, first, "m", 10.5, p["smoke"], tracking=1))
            body.append(text(gx + gw, gy + gh + 24, last, "m", 10.5, p["smoke"], anchor="end", tracking=1))
            body.append(text(gx + gw / 2, gy + gh + 24, "peak " + str(peak) + " / week", "m", 10.5, p["smoke"], anchor="middle", tracking=1))

        left = f"sync {data.get('fetchedAt','')[:10] or 'local'}"
        body.append(_foot(W, H, p, left, "github.com/uzairdeveloper223"))
        return svg_doc(W, H, "Contribution activity over the last year", "".join(body), {"display", "mono", "mono-med"})

    # mobile 360x300
    W, H = 360, 310
    body = [f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>']
    bar, top = section_bar(W, p, "05 — ACTIVITY", "git log", mobile=True)
    body.append(bar)
    # stat row
    cells = [
        ("1Y TOTAL", f"{cal['total']:,}"),
        ("STREAK", f"{cal['currentStreak']}d"),
        ("BEST", f"{cal['longestStreak']}d"),
    ]
    cw = (W - PAD_M * 2) / 3
    for i, (label, value) in enumerate(cells):
        x = PAD_M + i * cw
        body.append(text(x, 62, label, "m", 9.4, p["smoke"], tracking=0.9))
        body.append(text(x, 96, value, "d rise", 36, p["accent"] if i == 0 else p["pure"], tracking=0.6, extra=f'style="--d:{0.1 + i * 0.08:.2f}s"'))
        if i:
            body.append(hairline(x - 8, 46, x - 8, 102, p["line"]))
    # bars
    gx, gy, gw, gh = PAD_M, 132, W - PAD_M * 2, 104
    slot = gw / len(buckets)
    bw = slot * 0.58
    for frac in (0.33, 0.66):
        gy_line = gy + gh * (1 - frac) + 0.5
        body.append(hairline(gx, gy_line, gx + gw, gy_line, p["line"]))
    for i, count in enumerate(buckets):
        x = gx + i * slot + (slot - bw) / 2
        is_last = i == len(buckets) - 1
        if count <= 0:
            body.append(f'<rect x="{x:.1f}" y="{gy + gh - 2.5:.1f}" width="{bw:.1f}" height="2.5" fill="{p["line2"]}"/>')
            continue
        ratio = count / peak
        bh = max(4, ratio ** 0.72 * gh)
        y = gy + gh - bh
        fill = p["accent"] if is_last else (p["accent_mid"] if ratio >= 0.5 else p["smoke"])
        body.append(f'<rect class="flip" x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{fill}" style="--d:{0.15 + i * 0.04:.2f}s;transform-origin:50% 100%"/>')
    body.append(hairline(gx, gy + gh + 0.5, gx + gw, gy + gh + 0.5, p["line2"]))
    if days:
        body.append(text(gx, gy + gh + 21, days[0]["date"][:7], "m", 9.8, p["smoke"]))
        body.append(text(gx + gw, gy + gh + 21, days[-1]["date"][:7], "m", 9.8, p["smoke"], anchor="end"))
    body.append(_foot(W, H, p, "synced", "ACTIVITY", mobile=True))
    return svg_doc(W, H, "Contribution activity over the last year", "".join(body), {"display", "mono", "mono-med"})


# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------


def build_footer(cfg: dict, data: dict, theme: str, mobile: bool) -> str:
    p = PALETTES[theme]
    f = cfg["footer"]
    if not mobile:
        W, H = 1280, 110
        body = [
            f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>',
            hairline(0, 1, W, 1, p["line2"], width=2),
            _logo(PAD_D, 36, p["text"], p["accent"], 1.05),
            text(PAD_D + 42, 72, cfg["name"].upper(), "d", 44, p["pure"], tracking=2),
            text(PAD_D + 42 + text_width(cfg["name"].upper(), "display", 44, 2) + 22, 72, "//", "d", 44, p["accent"], tracking=1),
            text(PAD_D + 42 + text_width(cfg["name"].upper(), "display", 44, 2) + 62, 72, f["line"].upper(), "d", 44, p["smoke"], tracking=1.4),
            text(W - PAD_D, 58, f["host"], "mm", 15, p["bone"], anchor="end", tracking=1.2),
            text(W - PAD_D, 86, f["right"], "m", 13, p["muted"], anchor="end", tracking=1.4),
        ]
        # fit the right side so nothing collides: if the tagline runs long, shrink it
        return svg_doc(W, H, f'{cfg["name"]} — {f["right"]}', "".join(body), {"display", "mono", "mono-med"})

    W, H = 360, 118
    body = [
        f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>',
        hairline(0, 1, W, 1, p["line2"], width=2),
        _logo(PAD_M, 18, p["text"], p["accent"], 0.9),
        text(PAD_M + 32, 48, cfg["name"].upper(), "d", 36, p["pure"], tracking=1.6),
        text(PAD_M + 32 + text_width(cfg["name"].upper(), "display", 36, 1.6) + 10, 48, "//", "d", 36, p["accent"], tracking=1),
        hairline(PAD_M, 62, W - PAD_M, 62, p["line"]),
        text(PAD_M, 82, f["line"].upper(), "m", 9.6, p["smoke"], tracking=0.8),
        text(PAD_M, 102, f["host"], "mm", 10.5, p["bone"], tracking=0.8),
        text(W - PAD_M, 102, f["right"], "m", 9.8, p["muted"], anchor="end", tracking=0.6),
    ]
    return svg_doc(W, H, f'{cfg["name"]} — {f["right"]}', "".join(body), {"display", "mono", "mono-med"})
