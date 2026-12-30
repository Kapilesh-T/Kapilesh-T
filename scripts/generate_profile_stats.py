#!/usr/bin/env python3
"""Generate an evidence-based SVG dashboard from the GitHub REST API."""
import json
import os
import urllib.error
import urllib.request
from datetime import datetime, timezone
from html import escape

USER = "Kapilesh-T"
OUTPUT = "assets/github-stats.svg"
TOKEN = os.environ.get("GITHUB_TOKEN", "")

def get_json(url):
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "Kapilesh-T-profile-stats",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))

def svg_text(x, y, value, size=16, color="#e8eefc", weight=400):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
            f'font-weight="{weight}" font-family="Inter,Segoe UI,Arial,sans-serif">'
            f'{escape(str(value))}</text>')

def main():
    profile = get_json(f"https://api.github.com/users/{USER}")
    repos = get_json(f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner&sort=updated")
    repos = [r for r in repos if not r.get("fork", False)]
    stars = sum(int(r.get("stargazers_count", 0)) for r in repos)
    forks = sum(int(r.get("forks_count", 0)) for r in repos)

    language_counts = {}
    for repo in repos:
        language = repo.get("language")
        if language:
            language_counts[language] = language_counts.get(language, 0) + 1
    top_languages = sorted(language_counts.items(), key=lambda item: (-item[1], item[0]))[:5]
    max_count = max((count for _, count in top_languages), default=1)

    width, height = 1120, 430
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        '<title id="title">GitHub account and repository statistics</title>',
        '<desc id="desc">Public account metrics and primary languages across non-fork public repositories, refreshed by GitHub Actions.</desc>',
        '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#101a31"/><stop offset="1" stop-color="#172b46"/></linearGradient><linearGradient id="bar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#42d6c5"/><stop offset="1" stop-color="#5b8cff"/></linearGradient></defs>',
        '<rect width="1120" height="430" rx="24" fill="url(#bg)"/>',
        '<rect x="1" y="1" width="1118" height="428" rx="23" fill="none" stroke="#344866"/>',
        svg_text(38, 48, "GITHUB PROFILE ANALYTICS", 15, "#8da8cc", 700),
        svg_text(38, 82, "Public account & repository snapshot", 25, "#f3f7ff", 700),
    ]

    metrics = [
        ("PUBLIC REPOSITORIES", len(repos)),
        ("TOTAL STARS", stars),
        ("TOTAL FORKS", forks),
        ("FOLLOWERS", int(profile.get("followers", 0))),
    ]
    card_x = [38, 310, 582, 854]
    for (label, value), x in zip(metrics, card_x):
        parts.append(f'<rect x="{x}" y="112" width="236" height="100" rx="15" fill="#1d3554" stroke="#365274"/>')
        parts.append(svg_text(x + 18, 145, label, 11, "#9db4d4", 700))
        parts.append(svg_text(x + 18, 187, value, 31, "#ffffff", 700))

    parts.append(svg_text(38, 258, "PRIMARY LANGUAGES", 14, "#a9c1e2", 700))
    parts.append(svg_text(1080, 258, "Repository count · not code-size share", 11, "#829bbd", 400))
    if top_languages:
        for index, (language, count) in enumerate(top_languages):
            y = 298 + index * 25
            parts.append(svg_text(38, y, language, 13, "#e8eefc", 600))
            parts.append(f'<rect x="210" y="{y-13}" width="690" height="11" rx="5.5" fill="#263d5b"/>')
            bar_width = max(5, int(690 * count / max_count))
            parts.append(f'<rect x="210" y="{y-13}" width="{bar_width}" height="11" rx="5.5" fill="url(#bar)"/>')
            parts.append(svg_text(922, y, count, 12, "#dce8f8", 600))
    else:
        parts.append(svg_text(38, 302, "No primary-language metadata available yet.", 13, "#dce8f8"))

    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    parts.append(svg_text(38, 405, f"Source: GitHub REST API · Non-fork public repositories · Updated {updated}", 11, "#829bbd"))
    parts.append(svg_text(1080, 405, "AUTO-REFRESHED", 10, "#42d6c5", 700))
    parts.append("</svg>")

    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as file:
        file.write("\n".join(parts) + "\n")

if __name__ == "__main__":
    main()
