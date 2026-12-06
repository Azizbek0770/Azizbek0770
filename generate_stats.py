#!/usr/bin/env python3
"""Generate self-hosted GitHub profile cards (SVG) using only GitHub's own API.

Outputs:  assets/stats.svg  and  assets/languages.svg
Run by .github/workflows/profile-stats.yml (no third-party services involved).

Local preview with fake data:  python scripts/generate_stats.py --demo
"""
import json
import os
import re
import sys
import urllib.request
from html import escape

USER = os.environ.get("GH_USER", "Azizbek0770")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
DEMO = "--demo" in sys.argv
OUT = os.environ.get("OUT_DIR", "/tmp/demo" if DEMO else "assets")

QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      restrictedContributionsCount
    }
    repositories(ownerAffiliations: OWNER, isFork: false, first: 100,
                 orderBy: {field: PUSHED_AT, direction: DESC}) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
  }
}
"""

FONT = "'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif"
STYLE = f"""
<style>
  .title  {{ font: 600 18px {FONT}; fill: #0369A1; }}
  .label  {{ font: 400 14px {FONT}; fill: #475569; }}
  .value  {{ font: 600 14px {FONT}; fill: #0F172A; }}
  .card   {{ fill: none; stroke: #CBD5E1; }}
  @media (prefers-color-scheme: dark) {{
    .title {{ fill: #38BDF8; }}
    .label {{ fill: #94A3B8; }}
    .value {{ fill: #F1F5F9; }}
    .card  {{ stroke: #334155; }}
  }}
</style>
"""


def fetch():
    if DEMO:
        langs = [("TypeScript", "#3178c6", 42000), ("Python", "#3572A5", 31000),
                 ("JavaScript", "#f1e05a", 18000), ("HTML", "#e34c26", 9000),
                 ("CSS", "#563d7c", 7000), ("C++", "#f34b7d", 4000),
                 ("Dockerfile", "#384d54", 1500), ("PLpgSQL", "#336790", 1200),
                 ("Shell", "#89e051", 800)]
        return {
            "followers": {"totalCount": 12},
            "contributionsCollection": {
                "totalCommitContributions": 480, "totalPullRequestContributions": 14,
                "totalIssueContributions": 6, "restrictedContributionsCount": 0},
            "repositories": {"totalCount": 18, "nodes": [{
                "stargazerCount": 7,
                "languages": {"edges": [
                    {"size": s, "node": {"name": n, "color": c}} for n, c, s in langs]}}]},
        }
    body = json.dumps({"query": QUERY, "variables": {"login": USER}}).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql", data=body,
        headers={"Authorization": f"bearer {TOKEN}", "Content-Type": "application/json",
                 "User-Agent": "profile-stats-generator"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)
    if data.get("errors") or not data.get("data", {}).get("user"):
        raise SystemExit(f"GitHub API error: {data.get('errors') or 'user not found'}")
    return data["data"]["user"]


def summarize(u):
    repos = u["repositories"]["nodes"]
    cc = u["contributionsCollection"]
    langs, colors = {}, {}
    for r in repos:
        for e in r["languages"]["edges"]:
            name = e["node"]["name"]
            langs[name] = langs.get(name, 0) + e["size"]
            colors[name] = e["node"]["color"] or "#8B949E"
    return {
        "repos": u["repositories"]["totalCount"],
        "stars": sum(r["stargazerCount"] for r in repos),
        "followers": u["followers"]["totalCount"],
        "commits": cc["totalCommitContributions"] + cc["restrictedContributionsCount"],
        "prs": cc["totalPullRequestContributions"],
        "issues": cc["totalIssueContributions"],
        "langs": sorted(langs.items(), key=lambda kv: kv[1], reverse=True),
        "colors": colors,
    }


def safe_color(c):
    return c if re.fullmatch(r"#[0-9a-fA-F]{6}", c or "") else "#8B949E"


def stats_svg(s):
    rows = [("Repositories", s["repos"]), ("Stars earned", s["stars"]),
            ("Followers", s["followers"]), ("Commits (past year)", s["commits"]),
            ("Pull requests (past year)", s["prs"]), ("Issues (past year)", s["issues"])]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="495" height="215" '
           f'viewBox="0 0 495 215" role="img" aria-label="GitHub stats for {escape(USER)}">',
           f"<title>GitHub stats for {escape(USER)}</title>", STYLE,
           '<rect class="card" x="0.5" y="0.5" width="494" height="214" rx="8"/>',
           '<text class="title" x="25" y="36">GitHub Stats</text>']
    for i, (label, value) in enumerate(rows):
        y = 74 + i * 24
        out.append(f'<circle cx="30" cy="{y - 5}" r="4" fill="#38BDF8"/>')
        out.append(f'<text class="label" x="44" y="{y}">{escape(label)}</text>')
        out.append(f'<text class="value" x="470" y="{y}" text-anchor="end">{value:,}</text>')
    out.append("</svg>")
    return "\n".join(out)


def languages_svg(s, top=8):
    total = sum(size for _, size in s["langs"]) or 1
    shown = s["langs"][:top]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="495" height="215" '
           f'viewBox="0 0 495 215" role="img" aria-label="Top languages for {escape(USER)}">',
           f"<title>Top languages for {escape(USER)}</title>", STYLE,
           '<defs><clipPath id="bar"><rect x="25" y="58" width="445" height="12" rx="6"/></clipPath></defs>',
           '<rect class="card" x="0.5" y="0.5" width="494" height="214" rx="8"/>',
           '<text class="title" x="25" y="36">Top Languages</text>',
           '<g clip-path="url(#bar)">',
           '<rect x="25" y="58" width="445" height="12" fill="#94A3B8" fill-opacity="0.3"/>']
    x = 25.0
    for name, size in shown:
        w = 445 * size / total
        out.append(f'<rect x="{x:.2f}" y="58" width="{w:.2f}" height="12" '
                   f'fill="{safe_color(s["colors"].get(name))}"/>')
        x += w
    out.append("</g>")
    for i, (name, size) in enumerate(shown):
        col, row = divmod(i, 4)
        cx = 25 + col * 230
        y = 112 + row * 24
        out.append(f'<circle cx="{cx + 5}" cy="{y - 5}" r="5" fill="{safe_color(s["colors"].get(name))}"/>')
        out.append(f'<text class="label" x="{cx + 18}" y="{y}">{escape(name)}</text>')
        out.append(f'<text class="value" x="{cx + 205}" y="{y}" text-anchor="end">{100 * size / total:.1f}%</text>')
    out.append("</svg>")
    return "\n".join(out)


def main():
    summary = summarize(fetch())
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "stats.svg"), "w", encoding="utf-8") as f:
        f.write(stats_svg(summary))
    with open(os.path.join(OUT, "languages.svg"), "w", encoding="utf-8") as f:
        f.write(languages_svg(summary))
    print(f"Wrote stats.svg and languages.svg to {OUT}")


if __name__ == "__main__":
    main()
