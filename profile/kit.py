"""Shared SVG toolkit for the profile cards.

Everything here is dependency-light on purpose: fontTools for measurements and
WOFF2 subsetting, the rest is plain string building. Cards are written as
static SVG files so GitHub's camo proxy can serve them without any runtime.
"""

from __future__ import annotations

import base64
import io
import json
import re
from functools import lru_cache
from html import escape, unescape
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
FONT_DIR = HERE / "fonts"

# key -> (family, source file, css weight, css class)
FONTS = {
    "display": ("Bebas Neue", FONT_DIR / "BebasNeue.woff2", 400, "d"),
    "body": ("Barlow", FONT_DIR / "Barlow-400.woff2", 400, "b"),
    "body-med": ("Barlow", FONT_DIR / "Barlow-500.woff2", 500, "bm"),
    "mono": ("JetBrains Mono", FONT_DIR / "JetBrainsMono-400.woff2", 400, "m"),
    "mono-med": ("JetBrains Mono", FONT_DIR / "JetBrainsMono-500.woff2", 500, "mm"),
}

FONT_FALLBACK = {
    "display": "'Bebas Neue','Impact','Arial Narrow',sans-serif",
    "body": "'Barlow','Helvetica Neue',Arial,sans-serif",
    "body-med": "'Barlow','Helvetica Neue',Arial,sans-serif",
    "mono": "'JetBrains Mono','Courier New',monospace",
    "mono-med": "'JetBrains Mono','Courier New',monospace",
}

# Tokens mirror uzair-dev's styles.css: void / obsidian / carbon / iron /
# smoke / silver / bone / pure, with #33FF99 as the single signal accent.
PALETTES = {
    "dark": {
        "bg": "#050505",
        "surface": "#0b0b0b",
        "panel": "#101010",
        "panel2": "#151515",
        "line": "#1d1d1d",
        "line2": "#2b2b2b",
        "dim": "#3d3d3d",
        "smoke": "#666666",
        "muted": "#9a9a9a",
        "bone": "#d9d9d9",
        "text": "#f4f4f4",
        "pure": "#ffffff",
        "accent": "#33ff99",
        "accent_mid": "#1a8f5c",
        "accent_dim": "#123526",
        "on_accent": "#04130c",
        "warn": "#ff9900",
        "bar": "#262626",
    },
    "light": {
        "bg": "#f7f7f7",
        "surface": "#ffffff",
        "panel": "#efefef",
        "panel2": "#e6e6e6",
        "line": "#dedede",
        "line2": "#c9c9c9",
        "dim": "#b7b7b7",
        "smoke": "#8b8b8b",
        "muted": "#595959",
        "bone": "#2a2a2a",
        "text": "#101010",
        "pure": "#000000",
        "accent": "#0b8a52",
        "accent_mid": "#37b47c",
        "accent_dim": "#cdeede",
        "on_accent": "#ffffff",
        "warn": "#b36b00",
        "bar": "#e2e2e2",
    },
}

# ---------------------------------------------------------------------------
# Font subsetting (per card, cached) and metrics
# ---------------------------------------------------------------------------


@lru_cache(maxsize=None)
def _ttfont(key: str) -> TTFont:
    return TTFont(str(FONTS[key][1]))


@lru_cache(maxsize=None)
def _metrics(key: str):
    font = _ttfont(key)
    cmap = font.getBestCmap()
    hmtx = font["hmtx"]
    upm = font["head"].unitsPerEm
    return cmap, hmtx, upm


def char_width(ch: str, key: str, size: float) -> float:
    cmap, hmtx, upm = _metrics(key)
    glyph = cmap.get(ord(ch))
    if glyph is None:
        return size * (0.6 if key == "display" else 0.56)
    return hmtx[glyph][0] / upm * size


def text_width(s: str, key: str, size: float, tracking: float = 0.0) -> float:
    w = sum(char_width(ch, key, size) for ch in s)
    if tracking:
        w += tracking * max(len(s) - 1, 0)
    return w


def fit_size(
    s: str,
    key: str,
    max_w: float,
    max_size: float,
    min_size: float = 10,
    tracking: float = 0.0,
) -> float:
    size = max_size
    while size > min_size and text_width(s, key, size, tracking) > max_w:
        size -= 1
    return size


def truncate(s: str, key: str, size: float, max_w: float, tracking: float = 0.0) -> str:
    if text_width(s, key, size, tracking) <= max_w:
        return s
    lo, hi = 0, len(s)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if text_width(s[:mid].rstrip() + "…", key, size, tracking) <= max_w:
            lo = mid
        else:
            hi = mid - 1
    return s[:lo].rstrip() + "…"


def wrap(s: str, key: str, size: float, max_w: float, max_lines: int = 2) -> list[str]:
    words = s.split()
    lines: list[str] = []
    cur = ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if text_width(trial, key, size) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = truncate(lines[-1] + " …", key, size, max_w)
    return lines


@lru_cache(maxsize=None)
def _subset_b64(key: str, chars: str) -> str:
    family, src, weight, _ = FONTS[key]
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.no_hinting = True
    opts.desubroutinize = True
    opts.notdef_outline = True
    opts.layout_features = ["kern"] if family == "Barlow" else []
    font = subset.load_font(str(src), opts)
    sub = subset.Subsetter(opts)
    sub.populate(text=chars)
    sub.subset(font)
    buf = io.BytesIO()
    subset.save_font(font, buf, opts)
    return base64.b64encode(buf.getvalue()).decode("ascii")


def _chars_in(markup: str) -> str:
    chunks = re.findall(r"<text[^>]*>(.*?)</text>", markup, re.S)
    chunks += re.findall(r"<title>(.*?)</title>", markup, re.S)
    chunks += re.findall(r'aria-label="([^"]*)"', markup)
    raw = "".join(re.sub(r"<[^>]+>", "", c) for c in chunks)
    chars = set(unescape(raw))
    chars.update(" 0123456789.,:;!?/-")
    return "".join(sorted(c for c in chars if c >= " " and c != "\u00a0"))


def font_css(markup: str, keys: set[str]) -> str:
    chars = _chars_in(markup)
    rules = []
    for key in sorted(keys):
        family, _, weight, cls = FONTS[key]
        b64 = _subset_b64(key, chars)
        rules.append(
            f"@font-face{{font-family:'{family}';font-weight:{weight};font-style:normal;"
            f"src:url(data:font/woff2;base64,{b64}) format('woff2')}}"
        )
    for key in sorted(keys):
        _, _, weight, cls = FONTS[key]
        rules.append(f".{cls}{{font-family:{FONT_FALLBACK[key]};font-weight:{weight}}}")
    return "".join(rules)


# ---------------------------------------------------------------------------
# Animation layer — everything is hidden only inside no-preference so static
# renderers (and reduced-motion users) still see the final artwork.
# ---------------------------------------------------------------------------

MOTION_CSS = """
@media (prefers-reduced-motion: no-preference){
.rise{opacity:0;animation:rise .7s cubic-bezier(.2,.75,.2,1) forwards;animation-delay:var(--d,0s)}
@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:translateY(0)}}
.fade{opacity:0;animation:fade .9s ease forwards;animation-delay:var(--d,0s)}
@keyframes fade{to{opacity:1}}
.type{animation:type 1s cubic-bezier(.35,0,.2,1) both;animation-delay:var(--d,.1s)}
@keyframes type{from{clip-path:inset(-20% 100% -20% 0)}to{clip-path:inset(-20% 0 -20% 0)}}
.grow{transform-box:fill-box;transform-origin:0 50%;animation:grow 1.1s cubic-bezier(.3,.8,.2,1) both;animation-delay:var(--d,.15s)}
@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.draw{stroke-dasharray:var(--len,600);stroke-dashoffset:var(--len,600);animation:draw 1.6s ease-out forwards;animation-delay:var(--d,.2s)}
@keyframes draw{to{stroke-dashoffset:0}}
.blink{animation:blink 1.1s steps(1) infinite}
@keyframes blink{0%,55%{opacity:1}56%,100%{opacity:0}}
.pulse{transform-box:fill-box;transform-origin:50% 50%;animation:pulse 2.6s ease-in-out infinite}
@keyframes pulse{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.3;transform:scale(.72)}}
.scan{animation:scan 8s linear infinite}
@keyframes scan{from{transform:translateX(-260px)}to{transform:translateX(1400px)}}
.spin{transform-box:fill-box;transform-origin:50% 50%;animation:spin 24s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.flip{transform-box:fill-box;transform-origin:50% 50%;animation:flip 1.1s cubic-bezier(.3,.8,.2,1) both;animation-delay:var(--d,0s)}
@keyframes flip{from{opacity:0;transform:scaleY(.1)}to{opacity:1;transform:scaleY(1)}}
}
"""


# ---------------------------------------------------------------------------
# Small builders
# ---------------------------------------------------------------------------

_ICONS: dict | None = None


def icon_path(slug: str) -> str:
    global _ICONS
    if _ICONS is None:
        _ICONS = json.loads((HERE / "icons.json").read_text(encoding="utf-8"))
    if slug in _ICONS:
        return _ICONS[slug]["path"]
    raise KeyError(f"icon not found in icons.json: {slug}")


def icon(slug: str, x: float, y: float, size: float, fill: str, opacity: float = 1.0) -> str:
    scale = size / 24
    op = f' opacity="{opacity}"' if opacity != 1 else ""
    return (
        f'<g transform="translate({x:.2f} {y:.2f}) scale({scale:.4f})"{op}>'
        f'<path d="{icon_path(slug)}" fill="{fill}"/></g>'
    )


def text(
    x: float,
    y: float,
    s: str,
    cls: str,
    size: float,
    fill: str,
    *,
    anchor: str = "start",
    tracking: float | None = None,
    opacity: float = 1.0,
    extra: str = "",
) -> str:
    attrs = [f'x="{x:.1f}"', f'y="{y:.1f}"', f'class="{cls}"', f'font-size="{size:.1f}"', f'fill="{fill}"']
    if anchor != "start":
        attrs.append(f'text-anchor="{anchor}"')
    if tracking is not None:
        attrs.append(f'letter-spacing="{tracking}"')
    if opacity != 1:
        attrs.append(f'opacity="{opacity}"')
    if extra:
        attrs.append(extra)
    return f"<text {' '.join(attrs)}>{escape(s)}</text>"


def hairline(x1: float, y1: float, x2: float, y2: float, color: str, opacity: float = 1.0, width: float = 1.0) -> str:
    op = f' stroke-opacity="{opacity}"' if opacity != 1 else ""
    return (
        f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
        f'stroke="{color}" stroke-width="{width}"{op}/>'
    )


def bracket_frame(w: float, h: float, p: dict, inset: float = 12, arm: float = 16, color: str | None = None) -> str:
    """Corner ticks instead of a rounded border — the card reads as a panel."""
    c = color or p["line2"]
    paths = [
        f"M{inset} {inset + arm}V{inset}H{inset + arm}",
        f"M{w - inset - arm} {inset}H{w - inset}V{inset + arm}",
        f"M{inset} {h - inset - arm}V{h - inset}H{inset + arm}",
        f"M{w - inset - arm} {h - inset}H{w - inset}V{h - inset - arm}",
    ]
    return "".join(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="1.5"/>' for d in paths)


def dot_grid(w: float, h: float, p: dict, step: int = 22, opacity: float = 0.55) -> str:
    return f"""<defs>
  <pattern id="dots" width="{step}" height="{step}" patternUnits="userSpaceOnUse">
    <circle cx="1.5" cy="1.5" r="1.1" fill="{p['line2']}"/>
  </pattern>
  <linearGradient id="dotFade" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/>
    <stop offset="0.55" stop-color="#fff" stop-opacity="0.7"/>
    <stop offset="1" stop-color="#fff" stop-opacity="1"/>
  </linearGradient>
  <mask id="dotMask"><rect width="{w}" height="{h}" fill="url(#dotFade)"/></mask>
</defs>
<rect width="{w}" height="{h}" fill="url(#dots)" mask="url(#dotMask)" opacity="{opacity * 0.55:.2f}"/>"""


def section_bar(w: float, p: dict, left: str, right: str, mobile: bool = False) -> tuple[str, float]:
    """Top title bar shared by every card. Returns (markup, baseline_y)."""
    h = 38 if mobile else 44
    pad = 22 if mobile else 40
    fs = 12 if mobile else 13
    parts = [
        hairline(0, 0.5, w, 0.5, p["line"]),
        hairline(0, h, w, h, p["line"]),
        f'<rect x="{pad}" y="{h / 2 - 3:.1f}" width="6" height="6" fill="{p["accent"]}"/>',
        text(pad + 14, h / 2 + fs * 0.36, left, "mm", fs, p["bone"], tracking=1.6 if not mobile else 1.1),
    ]
    if right:
        fs_r = fs - 1
        fitted = truncate(right, "mono", fs_r, w - pad * 2 - 220 if not mobile else w - pad * 2 - 150)
        parts.append(text(w - pad, h / 2 + fs_r * 0.36, fitted, "m", fs_r, p["smoke"], anchor="end", tracking=0.4))
    return "".join(parts), h


def card_css(extra: str = "") -> str:
    return (
        "text{font-kerning:normal}"
        ".none{display:none}"
        + MOTION_CSS
        + extra
    )


def svg_doc(w: int, h: int, title: str, body: str, fonts: set[str], extra_css: str = "") -> str:
    css = font_css(body + title, fonts) + card_css(extra_css)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{escape(title)}">\n'
        f"<title>{escape(title)}</title>\n"
        f"<style>{css}</style>\n{body}\n</svg>\n"
    )


def corners(w: float, h: float, fill: str) -> str:
    return f'<rect width="{w}" height="{h}" fill="{fill}"/>'
