#!/usr/bin/env python3
"""Auto-update Pranav-Vinodh's profile README with live GitHub OSS metrics."""

from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

USERNAME = os.environ.get("PROFILE_USERNAME", "Pranav-Vinodh")
README_PATH = Path(__file__).resolve().parents[2] / "README.md"
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
SNAKE_DARK_URL = (
    f"https://raw.githubusercontent.com/{USERNAME}/{USERNAME}/output/"
    "github-contribution-grid-snake-dark.svg"
)
SNAKE_LIGHT_URL = (
    f"https://raw.githubusercontent.com/{USERNAME}/{USERNAME}/output/"
    "github-contribution-grid-snake.svg"
)

# Optional highlight notes for repositories where releases credited the author.
RELEASE_NOTES: dict[str, str] = {
    "roboflow/supervision": "Credited in `v0.34.1`–`v0.34.4`",
}


def github_get(url: str) -> Any:
    """Fetch JSON from the GitHub REST API with optional bearer auth."""
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-profile-updater",
    }
    if GITHUB_TOKEN:
        headers["Authorization"] = f"Bearer {GITHUB_TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def url_exists(url: str) -> bool:
    """Return True if an external asset URL currently returns HTTP 200."""
    req = urllib.request.Request(
        url, method="HEAD", headers={"User-Agent": f"{USERNAME}-profile-updater"}
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.status == 200
    except Exception:
        return False


def format_stars(count: int) -> str:
    """Format a star count compactly (e.g., 42.1k, 850)."""
    if count >= 1000:
        return f"{count / 1000:.1f}k"
    return str(count)


def escape_md(text: str) -> str:
    """Escape characters that could break Markdown tables or headings."""
    return text.replace("|", "\\|").replace("\r", " ").replace("\n", " ").strip()


def fetch_merged_external_prs() -> list[dict[str, Any]]:
    """Return all merged PRs authored by USERNAME outside USERNAME's own repos."""
    items: list[dict[str, Any]] = []
    query = urllib.parse.quote(
        f"author:{USERNAME} is:pr is:merged -user:{USERNAME}", safe=""
    )
    page = 1
    while page <= 5:
        url = (
            f"https://api.github.com/search/issues?q={query}"
            f"&per_page=100&page={page}&sort=updated&order=desc"
        )
        data = github_get(url)
        batch = data.get("items", [])
        if not batch:
            break
        items.extend(batch)
        if len(items) >= data.get("total_count", 0) or len(batch) < 100:
            break
        page += 1
    # Deduplicate and sort newest merged/closed first.
    seen: set[str] = set()
    unique: list[dict[str, Any]] = []
    for item in items:
        key = item["html_url"]
        if key in seen:
            continue
        seen.add(key)
        unique.append(item)
    unique.sort(
        key=lambda it: (
            it.get("pull_request", {}).get("merged_at")
            or it.get("closed_at")
            or it.get("updated_at")
            or ""
        ),
        reverse=True,
    )
    return unique


def fetch_repo_info(repo_full: str) -> dict[str, Any]:
    """Fetch basic metadata (stars) for one repository."""
    try:
        return github_get(f"https://api.github.com/repos/{repo_full}")
    except Exception:
        return {"stargazers_count": 0}


def fetch_user_followers_and_stars() -> tuple[int, int]:
    """Return (followers, total_public_stars_on_own_repos)."""
    try:
        user = github_get(f"https://api.github.com/users/{USERNAME}")
        followers = int(user.get("followers", 0))
    except Exception:
        followers = 0
    total_stars = 0
    try:
        repos = github_get(
            f"https://api.github.com/users/{USERNAME}/repos?type=owner&per_page=100"
        )
        total_stars = sum(
            int(r.get("stargazers_count", 0)) for r in repos if not r.get("fork")
        )
    except Exception:
        pass
    return followers, total_stars


def build_badges(
    total_prs: int, repo_count: int, followers: int, own_stars: int
) -> str:
    """Render dynamic flat-square Shields.io badges."""
    parts = [
        f"[![Profile Views](https://komarev.com/ghpvc/?username={USERNAME}"
        f"&label=Views&color=0EA5E9&style=flat-square)](https://github.com/{USERNAME})",
        f"[![Merged PRs](https://img.shields.io/badge/Merged%20PRs-{total_prs}"
        f"-10B981?style=flat-square&logo=git&logoColor=white)](https://github.com/pulls?q=is%3Apr+author%3A{USERNAME}+is%3Amerged+-user%3A{USERNAME})",
        f"[![OSS Repos](https://img.shields.io/badge/OSS%20Repos-{repo_count}"
        f"-6366F1?style=flat-square&logo=github&logoColor=white)](https://github.com/{USERNAME})",
    ]
    if own_stars >= 25:
        parts.append(
            f"[![Stars](https://img.shields.io/badge/Stars-{own_stars}"
            f"-F59E0B?style=flat-square&logo=starship&logoColor=white)](https://github.com/{USERNAME}?tab=repositories)"
        )
    if followers >= 25:
        parts.append(
            f"[![Followers](https://img.shields.io/badge/Followers-{followers}"
            f"-0EA5E9?style=flat-square&logo=github&logoColor=white)](https://github.com/{USERNAME}?tab=followers)"
        )
    return "\n".join(parts)


def build_oss_table(
    grouped: dict[str, list[dict[str, Any]]],
    repo_meta: dict[str, dict[str, Any]],
) -> str:
    """Render the live Open Source merged-PR summary table."""
    total_prs = sum(len(v) for v in grouped.values())
    lines = [
        f"**{total_prs} merged pull requests** across **{len(grouped)} open-source "
        f"repositories** *(auto-updated every 6h via GitHub Actions)*:",
        "",
        "| Repository | Stars | Merged | Recent Highlights |",
        "|---|---:|---:|---|",
    ]
    for repo, prs in sorted(grouped.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        stars = format_stars(int(repo_meta[repo].get("stargazers_count", 0)))
        latest_links = " · ".join(
            f"[#{p['number']}]({p['html_url']})" for p in prs[:5]
        )
        note = RELEASE_NOTES.get(repo, "")
        highlights = f"{note} — {latest_links}" if note else latest_links
        lines.append(
            f"| **[{repo}](https://github.com/{repo})** | `{stars}` | **{len(prs)}** | {highlights} |"
        )
    return "\n".join(lines)


def build_oss_archive(grouped: dict[str, list[dict[str, Any]]]) -> str:
    """Render a collapsible archive listing every merged PR grouped by repo."""
    total_prs = sum(len(v) for v in grouped.values())
    lines = [
        "<details>",
        f"<summary><b>Browse all {total_prs} merged PRs</b></summary>",
        "",
    ]
    for repo, prs in sorted(grouped.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        lines.append(f"**[{repo}](https://github.com/{repo})** ({len(prs)})")
        for pr in prs:
            date = (
                pr.get("pull_request", {}).get("merged_at")
                or pr.get("closed_at")
                or ""
            )[:10]
            title = escape_md(pr["title"])
            lines.append(f"- [#{pr['number']}]({pr['html_url']}) `{date}` — {title}")
        lines.append("")
    lines.append("</details>")
    return "\n".join(lines)


def build_contrib_graph() -> str:
    """Use the animated dark/light snake SVG if published, else ghchart fallback."""
    if url_exists(SNAKE_DARK_URL):
        return (
            "<p align=\"center\">\n"
            "  <picture>\n"
            f'    <source media="(prefers-color-scheme: dark)" srcset="{SNAKE_DARK_URL}" />\n'
            f'    <source media="(prefers-color-scheme: light)" srcset="{SNAKE_LIGHT_URL}" />\n'
            f'    <img alt="GitHub Contribution Snake" src="{SNAKE_LIGHT_URL}" width="100%" />\n'
            "  </picture>\n"
            "</p>"
        )
    return (
        "<p align=\"center\">\n"
        f'  <img src="https://ghchart.rshah.org/0ea5e9/{USERNAME}" '
        f'alt="{USERNAME}\'s GitHub Contribution Chart" width="95%" />\n'
        "</p>"
    )


def replace_block(content: str, marker: str, body: str) -> str:
    """Replace content between <!-- MARKER:START --> and <!-- MARKER:END -->."""
    pattern = re.compile(
        rf"(<!-- {marker}:START -->)(.*?)(<!-- {marker}:END -->)",
        re.DOTALL,
    )
    if not pattern.search(content):
        raise ValueError(f"Missing marker block: {marker}")
    return pattern.sub(rf"\1\n{body}\n\3", content)


def main() -> None:
    """Fetch latest GitHub data and update dynamic sections of README.md."""
    prs = fetch_merged_external_prs()
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for pr in prs:
        repo = pr["repository_url"].split("/repos/")[1]
        grouped[repo].append(pr)

    repo_meta = {repo: fetch_repo_info(repo) for repo in grouped}
    followers, own_stars = fetch_user_followers_and_stars()
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    readme = README_PATH.read_text(encoding="utf-8")
    readme = replace_block(
        readme,
        "STATS_BADGES",
        build_badges(len(prs), len(grouped), followers, own_stars),
    )
    readme = replace_block(readme, "OSS_TABLE", build_oss_table(grouped, repo_meta))
    readme = replace_block(readme, "OSS_ARCHIVE", build_oss_archive(grouped))
    readme = replace_block(readme, "CONTRIB_GRAPH", build_contrib_graph())
    readme = replace_block(
        readme,
        "LAST_UPDATED",
        f"<sub>Auto-updated every 6 hours by GitHub Actions · Last synced: **{now}**</sub>",
    )
    README_PATH.write_text(readme, encoding="utf-8")
    print(
        f"Updated README.md: {len(prs)} merged PRs across {len(grouped)} repos ({now})"
    )


if __name__ == "__main__":
    main()
