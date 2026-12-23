#!/usr/bin/env python3
"""Fetch live GitHub data for the profile cards (no token required).

Writes profile/data/github.json. If any endpoint fails, the previous data file
is kept so render.py always has something real to draw from.

Usage:
    python3 profile/fetch.py
"""

from __future__ import annotations

import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA_PATH = HERE / "data" / "github.json"
CONFIG_PATH = HERE / "config.json"

UA = {"User-Agent": "uzair-profile-card-fetch", "Accept": "application/vnd.github+json"}


def get_json(url: str, timeout: int = 30):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as res:
        return json.loads(res.read().decode("utf-8"))


def fetch_user(username: str) -> dict:
    return get_json(f"https://api.github.com/users/{username}")


def fetch_repos(username: str) -> list[dict]:
    repos: list[dict] = []
    for page in range(1, 5):
        batch = get_json(
            f"https://api.github.com/users/{username}/repos?per_page=100&page={page}"
        )
        if not isinstance(batch, list) or not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
    return repos


def fetch_search_count(query: str) -> int:
    payload = get_json(
        "https://api.github.com/search/issues?per_page=1&q="
        + urllib.parse.quote(query, safe=":+")
    )
    return int(payload.get("total_count", 0))


def fetch_contributions(username: str) -> dict:
    payload = get_json(
        f"https://github-contributions-api.jogruber.de/v4/{username}?y=last"
    )
    raw = payload.get("contributions", [])
    days = [
        {"date": d["date"], "count": int(d.get("count", 0)), "level": int(d.get("level", 0))}
        for d in raw
    ]
    total = payload.get("total", {}).get("lastYear")
    if total is None:
        total = sum(d["count"] for d in days)

    current = 0
    for day in reversed(days):
        if day["count"] > 0:
            current += 1
        else:
            break

    longest = 0
    longest_start = longest_end = None
    run = 0
    start = None
    for day in days:
        if day["count"] > 0:
            if run == 0:
                start = day["date"]
            run += 1
            if run > longest:
                longest = run
                longest_start, longest_end = start, day["date"]
        else:
            run = 0

    return {
        "total": int(total),
        "currentStreak": current,
        "longestStreak": longest,
        "longestStart": longest_start,
        "longestEnd": longest_end,
        "days": days,
    }


def build_languages(repos: list[dict], limit: int = 6) -> list[dict]:
    counts: dict[str, int] = {}
    for repo in repos:
        if repo.get("fork") or repo.get("archived"):
            continue
        lang = repo.get("language")
        if not lang:
            continue
        counts[lang] = counts.get(lang, 0) + 1
    total = sum(counts.values()) or 1
    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:limit]
    return [{"name": name, "percent": round(count * 100 / total, 1)} for name, count in ranked]


def build_repos(repos: list[dict]) -> list[dict]:
    out = []
    for repo in repos:
        if repo.get("fork"):
            continue
        out.append(
            {
                "name": repo.get("name"),
                "description": repo.get("description"),
                "language": repo.get("language"),
                "stars": repo.get("stargazers_count", 0),
                "pushedAt": repo.get("pushed_at"),
            }
        )
    out.sort(key=lambda r: (-r["stars"], r["name"] or ""))
    return out


def sample_data(username: str) -> dict:
    """Offline fallback so the cards still render before the first fetch."""
    today = date.today()
    days = []
    for i in range(365, -1, -1):
        d = today - timedelta(days=i)
        count = 0 if i % 3 else (i % 7) + 1
        level = 0 if count == 0 else min(4, count // 3 + 1)
        days.append({"date": d.isoformat(), "count": count, "level": level})
    return {
        "fetchedAt": None,
        "sample": True,
        "username": username,
        "createdYear": 2023,
        "stats": {
            "contributions": sum(d["count"] for d in days),
            "stars": 65,
            "prs": 46,
            "issues": 3,
            "repos": 103,
            "followers": 26,
        },
        "calendar": {
            "total": sum(d["count"] for d in days),
            "currentStreak": 2,
            "longestStreak": 10,
            "longestStart": None,
            "longestEnd": None,
            "days": days,
        },
        "languages": [
            {"name": "Python", "percent": 23.3},
            {"name": "JavaScript", "percent": 18.3},
            {"name": "HTML", "percent": 16.7},
            {"name": "TypeScript", "percent": 11.7},
            {"name": "Kotlin", "percent": 10.0},
            {"name": "C", "percent": 8.3},
        ],
        "repos": [],
    }


def main() -> int:
    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    username = config["username"]

    try:
        user = fetch_user(username)
        repos = fetch_repos(username)
        prs = fetch_search_count(f"author:{username}+type:pr")
        issues = fetch_search_count(f"author:{username}+type:issue")
        calendar = fetch_contributions(username)
    except (urllib.error.URLError, TimeoutError, ValueError, KeyError) as exc:
        print(f"fetch failed ({exc}); keeping existing data", file=sys.stderr)
        if DATA_PATH.exists():
            return 0
        DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
        DATA_PATH.write_text(json.dumps(sample_data(username), indent=2), encoding="utf-8")
        return 0

    stars = sum(int(r.get("stargazers_count", 0)) for r in repos if not r.get("fork"))
    data = {
        "fetchedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "sample": False,
        "username": user.get("login", username),
        "name": user.get("name"),
        "createdYear": int(str(user.get("created_at", "2023"))[:4]),
        "stats": {
            "contributions": calendar["total"],
            "stars": stars,
            "prs": prs,
            "issues": issues,
            "repos": int(user.get("public_repos", len(repos))),
            "followers": int(user.get("followers", 0)),
        },
        "calendar": calendar,
        "languages": build_languages(repos),
        "repos": build_repos(repos)[:20],
    }

    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    DATA_PATH.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(
        "saved profile/data/github.json:",
        data["stats"],
        "| langs:", [l["name"] for l in data["languages"]],
        "| streak:", calendar["currentStreak"], "/", calendar["longestStreak"],
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
