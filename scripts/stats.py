"""Renders the activity card (dark + light) from the GitHub GraphQL API.

Run by .github/workflows/profile.yml every day; the result goes to the `output` branch.
Locally: GITHUB_TOKEN=... python scripts/stats.py dist
"""
import json
import os
import sys
import urllib.request
from datetime import date, datetime, timezone
from pathlib import Path

from render_assets import THEMES, W, dots, dotset, hline, label, svg

LOGIN = os.environ.get("LOGIN", "Rerowros")
QUERY = """
query($login: String!, $prs: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar { totalContributions weeks { contributionDays { date contributionCount } } }
    }
  }
  upstream: search(query: $prs, type: ISSUE) { issueCount }
}
"""


def fetch():
    body = json.dumps({"query": QUERY, "variables": {
        "login": LOGIN, "prs": f"is:pr is:merged author:{LOGIN} -user:{LOGIN}"}}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", data=body, headers={
        "Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)
    if "errors" in data:
        sys.exit(f"GraphQL errors: {data['errors']}")
    return data["data"]


def streaks(days):
    counts = [d["contributionCount"] for d in days]
    longest = run = 0
    for n in counts:
        run = run + 1 if n else 0
        longest = max(longest, run)
    # today is not over yet, so an empty today does not break the current streak
    i = len(counts) - 1
    if counts and counts[i] == 0:
        i -= 1
    current = 0
    while i >= 0 and counts[i]:
        current += 1
        i -= 1
    return current, longest


def months(days):
    """Contributions per calendar month, the last 12 months (the current one is partial)."""
    totals = {}
    for d in days:
        key = d["date"][:7]
        totals[key] = totals.get(key, 0) + d["contributionCount"]
    return list(totals.items())[-12:]


def card(cal, upstream, theme):
    c = THEMES[theme]
    days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    current, longest = streaks(days)
    H = 300
    b = []
    stats = [(f"{cal['totalContributions']:,}", "contributions, 1 year"),
             (f"{current} d", "current streak"), (f"{longest} d", "longest streak"),
             (str(upstream), "PRs merged upstream")]
    cw = W / 4
    for k, (num, lab) in enumerate(stats):
        x = k * cw + (16 if k else 0)
        if k:
            b.append(f'<line x1="{k * cw:g}" y1="4" x2="{k * cw:g}" y2="62" stroke="{c["line"]}"/>')
        b.append(dots(x, 6, num, 3.6, c["acc"] if k == 0 else c["ink"]))
        b.append(label(x, 44, lab, c["faint"], max_w=cw - 28))
    b.append(hline(0, W, 82.5, c["line"]))

    # Months as dot columns, like the site's DotChart: lit dots up to the value, the rest of the grid off
    data = months(days)
    peak = max(n for _, n in data) or 1
    rows, cols, pitch = 14, 4, 6.5
    base = 238
    step = W / len(data)
    for i, (key, n) in enumerate(data):
        last = i == len(data) - 1
        x0 = i * step + (step - cols * pitch) / 2
        lit = max(1, round(rows * n / peak)) if n else 0
        on, off = [], []
        for r in range(rows):
            for col in range(cols):
                pt = (x0 + (col + .5) * pitch, base - (r + .5) * pitch)
                (on if r < lit else off).append(pt)
        b.append(dotset(off, 2.2, c["off"]))
        if on:
            b.append(dotset(on, 2.2, c["acc_soft"] if last else c["acc"]))
        b.append(label(x0 + cols * pitch / 2, base - rows * pitch - 20, f"{n:,}", c["muted"], "middle"))
        month = date.fromisoformat(key + "-01")
        b.append(label(x0 + cols * pitch / 2, base + 10, f"{month:%b}" + ("*" if last else ""), c["faint"], "middle"))
    b.append(label(0, 280, "per month, private work counted (not shown) · * month so far · "
                           f"updated {datetime.now(timezone.utc):%Y-%m-%d}", c["faint"], max_w=W))
    return svg(W, H, "".join(b), f"{cal['totalContributions']} contributions in the last year, "
                                 f"current streak {current} days, longest {longest} days")


def main():
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
    out.mkdir(parents=True, exist_ok=True)
    data = fetch()
    cal = data["user"]["contributionsCollection"]["contributionCalendar"]
    for theme in THEMES:
        (out / f"stats-{theme}.svg").write_text(card(cal, data["upstream"]["issueCount"], theme), encoding="utf-8")
    print(f"{cal['totalContributions']} contributions -> {out}")


if __name__ == "__main__":
    main()
