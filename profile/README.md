# Profile card system

Every visual on the profile page is a static SVG in `cards/`, generated from
`config.json` + `data/github.json`. `README.md` is generated too — edit the
config, not the README.

```bash
python3 profile/fetch.py    # refresh GitHub stats, languages and contributions
python3 profile/render.py   # rebuild cards + README.md
```

Needs Python 3.10+ and `fonttools` (`pip install fonttools`). No token is
required; unauthenticated GitHub API limits are enough for a single profile.

## Files

- `config.json` — name, roles, stack groups, selected projects, links, footer.
- `fetch.py` — pulls stats, languages, repos and the contribution calendar into
  `data/github.json`. Falls back to the previous data file on any failure.
- `kit.py` — palettes (matching `uzair-dev`), font subsetting, text measuring,
  fitting/truncation and the CSS animation layer.
- `cards_full.py` — full-width cards: header, about, stack, activity, footer.
- `cards_half.py` — half-width cards: stats, languages, projects, links.
- `render.py` — writes every dark/light × desktop/mobile variant and the README.
- `fonts/` — Bebas Neue, Barlow and JetBrains Mono (SIL Open Font License 1.1),
  subset per card as WOFF2 data URIs so GitHub's image proxy renders them.
- `icons.json` — Simple Icons paths (CC0) used by the stack and link cards.
