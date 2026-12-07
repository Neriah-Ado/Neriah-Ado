#!/usr/bin/env python3
"""Generate public-only GitHub profile assets."""

import html
import json
import os
import subprocess
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
FONT = "Inter, Segoe UI, Arial, sans-serif"
LANG_COLORS = {
    "Python": "#3776AB", "TypeScript": "#3178C6", "JavaScript": "#F7DF1E",
    "Go": "#00ADD8", "HTML": "#E34F26", "Vue": "#41B883", "Java": "#ED8B00",
    "C++": "#00599C", "C": "#A8B9CC", "Rust": "#DEA584", "Shell": "#89E051",
}


def api(path):
    env = os.environ.copy()
    if not env.get("GH_TOKEN") and env.get("GITHUB_TOKEN"):
        env["GH_TOKEN"] = env["GITHUB_TOKEN"]
    return json.loads(subprocess.check_output(
        ["gh", "api", path], text=True, encoding="utf-8", env=env
    ))


def text(x, y, value, size=20, color="#cbd5e1", weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-family="{FONT}" '
            f'font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">'
            f'{html.escape(str(value))}</text>')


def card_shell(width, height, title, subtitle):
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{html.escape(title)}">',
        '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#0b1020"/><stop offset="1" stop-color="#14213d"/></linearGradient></defs>',
        f'<rect width="{width}" height="{height}" rx="24" fill="url(#bg)" stroke="#334155"/>',
        text(32, 48, title, 24, "#f8fafc", 700),
        text(32, 76, subtitle, 14, "#94a3b8"),
    ]


def write_stats(user, repos):
    stars = sum(repo.get("stargazers_count", 0) for repo in repos)
    cells = [
        ("PUBLIC REPOSITORIES", len(repos), "#67e8f9"),
        ("PUBLIC STARS", stars, "#fbbf24"),
        ("FOLLOWERS", user.get("followers", 0), "#c084fc"),
        ("FOLLOWING", user.get("following", 0), "#34d399"),
    ]
    svg = card_shell(1000, 210, "GitHub Snapshot", "Public repositories only · private work is excluded")
    for index, (label, value, color) in enumerate(cells):
        x = 32 + index * 240
        svg.append(f'<rect x="{x}" y="104" width="216" height="76" rx="14" fill="#0f172a" stroke="#1e293b"/>')
        svg.append(text(x + 18, 132, label, 12, "#94a3b8", 600))
        svg.append(text(x + 18, 165, value, 28, color, 750))
    svg.append('</svg>')
    (ASSETS / "github-stats.svg").write_text("\n".join(svg) + "\n", encoding="utf-8")


def write_languages(repos):
    counts = Counter(repo.get("language") for repo in repos if repo.get("language"))
    top = counts.most_common(6)
    total = sum(counts.values()) or 1
    svg = card_shell(1000, 330, "Primary Languages", "Distribution by public repository count")
    for index, (language, count) in enumerate(top):
        y = 112 + index * 34
        pct = count / total
        color = LANG_COLORS.get(language, "#818cf8")
        svg.append(text(32, y + 16, language, 15, "#e2e8f0", 600))
        svg.append(f'<rect x="190" y="{y}" width="650" height="18" rx="9" fill="#1e293b"/>')
        svg.append(f'<rect x="190" y="{y}" width="{650 * pct:.1f}" height="18" rx="9" fill="{color}"/>')
        svg.append(text(958, y + 16, f"{count} · {pct:.0%}", 14, "#94a3b8", 500, "end"))
    svg.append('</svg>')
    (ASSETS / "top-langs.svg").write_text("\n".join(svg) + "\n", encoding="utf-8")


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    user = api("users/Neriah-Ado")
    repos = [repo for repo in api("users/Neriah-Ado/repos?per_page=100&type=owner") if repo.get("visibility") == "public"]
    write_stats(user, repos)
    write_languages(repos)
    print(f"Generated assets from {len(repos)} public repositories.")


if __name__ == "__main__":
    main()
