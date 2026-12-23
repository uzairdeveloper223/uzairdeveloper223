"""Half-width profile cards: stats, languages, projects, links."""

from __future__ import annotations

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


def _bar_half(w: int, p: dict, left: str, right: str = "") -> tuple[str, float]:
    h = 30
    pad = 12
    fs = 8.2
    parts = [
        hairline(0, 0.5, w, 0.5, p["line"]),
        hairline(0, h, w, h, p["line"]),
        f'<rect x="{pad}" y="{h / 2 - 2.5:.1f}" width="5" height="5" fill="{p["accent"]}"/>',
        text(pad + 11, h / 2 + fs * 0.36, left, "mm", fs, p["bone"], tracking=1.0),
    ]
    if right:
        parts.append(text(w - pad, h / 2 + fs * 0.36, right, "m", fs - 0.4, p["smoke"], anchor="end", tracking=0.4))
    return "".join(parts), h


def _foot_half(w: int, p: dict, left: str, right: str = "", mobile: bool = False) -> str:
    pad = 12 if mobile else 36
    fs = 7.6 if mobile else 10
    y = 254 if mobile else 254
    out = [hairline(pad, y, w - pad, y, p["line"])]
    out.append(text(pad, y + fs + 6, truncate(left, "mono", fs, (w - pad * 2) * 0.6), "m", fs, p["smoke"], tracking=0.5))
    if right:
        out.append(text(w - pad, y + fs + 6, truncate(right, "mono", fs, (w - pad * 2) * 0.38), "m", fs, p["smoke"], anchor="end", tracking=0.5))
    return "".join(out)


# ---------------------------------------------------------------------------
# Telemetry — stat tiles
# ---------------------------------------------------------------------------

STAT_DEFS = [
    ("contributions", "CONTRIBUTIONS · 1Y", "CONTRIBUTIONS"),
    ("stars", "STARS EARNED", "STARS"),
    ("prs", "PULL REQUESTS", "PRS"),
    ("issues", "ISSUES FILED", "ISSUES"),
    ("repos", "REPOSITORIES", "REPOS"),
    ("followers", "FOLLOWERS", "FOLLOWERS"),
]


def build_stats(cfg: dict, data: dict, theme: str, mobile: bool) -> str:
    p = PALETTES[theme]
    stats = data["stats"]
    synced = (data.get("fetchedAt") or "")[:10] or "local"

    if not mobile:
        W, H = 630, 280
        body = [f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>', dot_grid(W, H, p, opacity=0.4)]
        bar, top = section_bar(W, p, "03 — TELEMETRY", "stats --live")
        body.append(bar)
        pad = 36
        colw = (W - pad * 2) / 3
        rows_y = [106, 200]
        for idx, (key, label, _short) in enumerate(STAT_DEFS):
            col = idx % 3
            row = idx // 3
            x = pad + col * colw
            y = rows_y[row]
            value = f"{stats.get(key, 0):,}"
            d = 0.12 + idx * 0.07
            if col == 0:
                body.append(f'<rect x="{x - 12}" y="{y - 42}" width="2" height="50" fill="{p["accent"] if idx == 0 else p["line2"]}"/>')
            body.append(text(x, y, value, "d rise", 54, p["accent"] if idx == 0 else p["pure"], tracking=0.6, extra=f'style="--d:{d:.2f}s"'))
            body.append(text(x, y + 22, label, "mm rise", 10.5, p["muted"], tracking=1.5, extra=f'style="--d:{d + 0.06:.2f}s"'))
        # separators
        body.append(hairline(pad, 148, W - pad, 148, p["line"]))
        for col in (1, 2):
            x = pad + col * colw - 14
            body.append(hairline(x, 68, x, 132, p["line"]))
            body.append(hairline(x, 160, x, 226, p["line"]))
        body.append(_foot_half(W, p, f"synced {synced}", "public profile data"))
        return svg_doc(W, H, "GitHub telemetry: contributions, stars, pull requests, issues, repositories, followers", "".join(body), {"display", "mono", "mono-med"})

    W, H = 175, 280
    body = [f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>']
    bar, top = _bar_half(W, p, "03 / STATS")
    body.append(bar)
    for idx, (key, _label, short) in enumerate(STAT_DEFS):
        y = 52 + idx * 32
        value = f"{stats.get(key, 0):,}"
        d = 0.08 + idx * 0.06
        body.append(text(12, y, short, "m rise", 9.2, p["smoke"], tracking=0.8, extra=f'style="--d:{d:.2f}s"'))
        body.append(text(W - 12, y + 4, value, "d rise", 26, p["accent"] if idx == 0 else p["pure"], anchor="end", tracking=0.4, extra=f'style="--d:{d + 0.04:.2f}s"'))
        if idx < 5:
            body.append(hairline(12, y + 11, W - 12, y + 11, p["line"]))
    body.append(_foot_half(W, p, f"SYNCED {synced}", "", mobile=True))
    return svg_doc(W, H, "GitHub telemetry", "".join(body), {"display", "mono", "mono-med"})


# ---------------------------------------------------------------------------
# Languages
# ---------------------------------------------------------------------------


def _langs(data: dict) -> list[dict]:
    langs = data.get("languages") or []
    if not langs:
        langs = [{"name": "—", "percent": 0}]
    return langs[:6]


def build_languages(cfg: dict, data: dict, theme: str, mobile: bool) -> str:
    p = PALETTES[theme]
    langs = _langs(data)
    peak = max(l["percent"] for l in langs) or 1

    if not mobile:
        W, H = 630, 280
        body = [f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>', dot_grid(W, H, p, opacity=0.4)]
        bar, top = section_bar(W, p, "04 — LANGUAGES", "wc -l ~/langs")
        body.append(bar)
        x0, x1 = 36, 594
        span = x1 - x0
        for i, lang in enumerate(langs):
            y = 78 + i * 27
            d = 0.12 + i * 0.07
            body.append(text(x0, y, lang["name"], "mm rise", 13.5, p["bone"], tracking=0.6, extra=f'style="--d:{d:.2f}s"'))
            body.append(text(x1, y, f'{lang["percent"]:.1f}%', "m rise", 11, p["muted"], anchor="end", tracking=0.6, extra=f'style="--d:{d:.2f}s"'))
            body.append(f'<rect x="{x0}" y="{y + 6}" width="{span}" height="5" fill="{p["bar"]}"/>')
            fw = max(12, lang["percent"] / peak * span)
            fill = p["accent"] if i == 0 else p["accent_mid"]
            body.append(f'<rect class="grow" x="{x0}" y="{y + 6}" width="{fw:.1f}" height="5" fill="{fill}" style="--d:{d + 0.1:.2f}s"/>')
        body.append(_foot_half(W, p, "share of public repositories", "top 6"))
        return svg_doc(W, H, "Most used languages: " + ", ".join(l["name"] for l in langs), "".join(body), {"display", "mono", "mono-med"})

    W, H = 175, 280
    body = [f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>']
    bar, top = _bar_half(W, p, "04 / LANGS")
    body.append(bar)
    x0, x1 = 12, W - 12
    span = x1 - x0
    for i, lang in enumerate(langs):
        y = 50 + i * 31
        d = 0.08 + i * 0.06
        body.append(text(x0, y, truncate(lang["name"], "mono", 10, 88), "mm rise", 10, p["bone"], tracking=0.3, extra=f'style="--d:{d:.2f}s"'))
        body.append(text(x1, y, f'{lang["percent"]:.1f}%', "m rise", 8.8, p["muted"], anchor="end", tracking=0.3, extra=f'style="--d:{d:.2f}s"'))
        body.append(f'<rect x="{x0}" y="{y + 6}" width="{span}" height="4" fill="{p["bar"]}"/>')
        fw = max(8, lang["percent"] / peak * span)
        body.append(f'<rect class="grow" x="{x0}" y="{y + 6}" width="{fw:.1f}" height="4" fill="{p["accent"] if i == 0 else p["accent_mid"]}" style="--d:{d + 0.08:.2f}s"/>')
    body.append(_foot_half(W, p, "share of repos", "", mobile=True))
    return svg_doc(W, H, "Most used languages: " + ", ".join(l["name"] for l in langs), "".join(body), {"display", "mono", "mono-med"})


# ---------------------------------------------------------------------------
# Projects
# ---------------------------------------------------------------------------


def _short_repo(url: str) -> str:
    return url.replace("https://github.com/", "").replace("https://", "").rstrip("/")


def build_project(cfg: dict, data: dict, index: int, theme: str, mobile: bool) -> str:
    p = PALETTES[theme]
    item = cfg["projects"]["items"][index]
    num = f"{index + 1:02d}"
    lang = item.get("language", "").upper()
    tags = "  /  ".join(item.get("tags", []))

    if not mobile:
        W, H = 630, 210
        body = [
            f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>',
            f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" fill="none" stroke="{p["line"]}" stroke-width="1"/>',
            dot_grid(W, H, p, opacity=0.35),
            f'<rect x="0" y="0" width="9" height="9" fill="{p["accent"]}"/>',
            text(30, 36, f"06.{num} / PROJECT", "mm", 10.5, p["muted"], tracking=1.8),
        ]
        if lang:
            body.append(text(W - 30, 36, lang, "m", 10.5, p["smoke"], anchor="end", tracking=1.6))
        body.append(hairline(30, 48, W - 30, 48, p["line"]))

        name = item["name"]
        size = fit_size(name, "display", 480, 52, tracking=1.4)
        body.append(text(28, 96, name, "d rise", size, p["pure"], tracking=1.4, extra='style="--d:.08s"'))
        body.append(text(W - 30, 92, "↗", "mm fade", 24, p["accent"], anchor="end", extra='style="--d:.5s"'))

        desc_lines = wrap(item.get("description", ""), "body", 15, W - 64, max_lines=2)
        for i, line in enumerate(desc_lines):
            body.append(text(30, 128 + i * 21, line, "b rise", 15, p["muted"], extra=f'style="--d:{0.18 + i * 0.06:.2f}s"'))

        body.append(text(30, 184, tags, "m rise", 10.5, p["smoke"], tracking=0.7, extra='style="--d:.3s"'))
        body.append(text(W - 30, 184, _short_repo(item["url"]), "m rise", 9.5, p["smoke"], anchor="end", tracking=0.3, extra='style="--d:.3s"'))
        body.append(f'<rect x="0" y="{H - 2}" width="96" height="2" fill="{p["accent"]}" class="grow" style="--d:.35s"/>')
        return svg_doc(W, H, f'{item["name"]} — {item.get("description", "")}', "".join(body), {"display", "mono", "mono-med", "body"})

    W, H = 175, 180
    body = [
        f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>',
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" fill="none" stroke="{p["line"]}" stroke-width="1"/>',
        f'<rect x="0" y="0" width="6" height="6" fill="{p["accent"]}"/>',
        text(11, 20, f"06.{num}", "mm", 8.4, p["muted"], tracking=1.0),
    ]
    if lang:
        body.append(text(W - 11, 20, truncate(lang, "mono", 7.4, 78), "m", 7.4, p["smoke"], anchor="end", tracking=0.8))
    body.append(hairline(11, 28, W - 11, 28, p["line"]))
    name = item["name"]
    size = fit_size(name, "display", 128, 30, tracking=0.8)
    body.append(text(10, 62, name, "d rise", size, p["pure"], tracking=0.8, extra='style="--d:.06s"'))
    body.append(text(W - 11, 60, "↗", "mm fade", 12, p["accent"], anchor="end", extra='style="--d:.4s"'))

    desc_lines = wrap(item.get("description", ""), "body", 10.4, W - 22, max_lines=5)
    for i, line in enumerate(desc_lines):
        body.append(text(11, 82 + i * 14, line, "b rise", 10.4, p["muted"], extra=f'style="--d:{0.14 + i * 0.05:.2f}s"'))

    body.append(text(11, 164, truncate(tags, "mono", 8.2, W - 22), "m", 8.2, p["smoke"], tracking=0.3))
    body.append(f'<rect x="0" y="{H - 2}" width="60" height="2" fill="{p["accent"]}" class="grow" style="--d:.3s"/>')
    return svg_doc(W, H, f'{name} — {item.get("description", "")}', "".join(body), {"display", "mono", "mono-med", "body"})


# ---------------------------------------------------------------------------
# Links
# ---------------------------------------------------------------------------


def build_link(cfg: dict, data: dict, index: int, theme: str, mobile: bool) -> str:
    p = PALETTES[theme]
    item = cfg["links"][index]
    label = item["label"]
    handle = item["handle"]
    slug = item["icon"]

    if not mobile:
        W, H = 300, 88
        body = [
            f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>',
            f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" fill="{p["surface"]}" stroke="{p["line"]}" stroke-width="1"/>',
            bracket_frame(W, H, p, inset=7, arm=8, color=p["line2"]),
            f'<rect x="0" y="0" width="2.5" height="{H}" fill="{p["accent"]}" class="flip" style="--d:.1s;transform-origin:50% 0"/>',
            icon(slug, 22, 24, 22, p["bone"]),
            text(56, 38, label, "mm rise", 13.5, p["bone"], tracking=1.0, extra='style="--d:.06s"'),
            text(56, 58, truncate(handle, "mono", 10.2, W - 100), "m rise", 10.2, p["smoke"], tracking=0.2, extra='style="--d:.12s"'),
            text(W - 20, 48, "↗", "mm fade", 16, p["accent"], anchor="end", extra='style="--d:.3s"'),
        ]
        return svg_doc(W, H, f"{label}: {handle}", "".join(body), {"display", "mono", "mono-med"})

    W, H = 175, 70
    body = [
        f'<rect width="{W}" height="{H}" fill="{p["bg"]}"/>',
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" fill="{p["surface"]}" stroke="{p["line"]}" stroke-width="1"/>',
        f'<rect x="0" y="0" width="2" height="{H}" fill="{p["accent"]}" class="flip" style="--d:.1s;transform-origin:50% 0"/>',
        icon(slug, 11, 25, 15, p["bone"]),
        text(32, 32, label, "mm rise", 11.4, p["bone"], tracking=0.5, extra='style="--d:.06s"'),
        text(32, 48, truncate(handle, "mono", 8.6, W - 48), "m rise", 8.6, p["smoke"], tracking=0.1, extra='style="--d:.12s"'),
        text(W - 11, 31, "↗", "mm fade", 10, p["accent"], anchor="end", extra='style="--d:.25s"'),
    ]
    return svg_doc(W, H, f"{label}: {handle}", "".join(body), {"display", "mono", "mono-med"})
