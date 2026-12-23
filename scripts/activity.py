"""Draw the contribution graph and latest commits as assets/activity.svg."""
import json
import os
import urllib.request
from html import escape

from art import BG, CREAM, ORANGE, PINK, PLUM, RED, art, svg

USER = "ethandezilva882-svg"
LEVELS = {"NONE": "#1d1426", "FIRST_QUARTILE": PLUM, "SECOND_QUARTILE": PINK,
          "THIRD_QUARTILE": RED, "FOURTH_QUARTILE": ORANGE}


def api(url, body=None):
    req = urllib.request.Request(
        url,
        data=json.dumps(body).encode() if body else None,
        headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
                 "Accept": "application/vnd.github+json"},
    )
    with urllib.request.urlopen(req, timeout=30) as res:
        return json.load(res)


def fetch():
    query = """query($u:String!){user(login:$u){contributionsCollection{contributionCalendar{
      totalContributions weeks{contributionDays{contributionLevel weekday}}}}}}"""
    data = api("https://api.github.com/graphql", {"query": query, "variables": {"u": USER}})
    calendar = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    found = api(f"https://api.github.com/search/commits?q=author:{USER}+is:public"
                "&sort=author-date&order=desc&per_page=30")["items"]
    commits = [
        (c["repository"]["name"], c["commit"]["message"].splitlines()[0],
         c["commit"]["author"]["date"][:10])
        for c in found if c["repository"]["name"] != USER
    ]
    commits = list(dict.fromkeys(commits))[:5]
    return calendar, commits


def draw(calendar, commits):
    w, h = 900, 392
    font = "font-family=\"-apple-system,Segoe UI,Helvetica,Arial,sans-serif\""

    def text(x, y, s, size=15, fill=CREAM, extra=""):
        return f'<text x="{x}" y="{y}" {font} font-size="{size}" fill="{fill}" {extra}>{escape(s)}</text>'

    out = art(w, h, [(.95, 0, .22, .4, RED), (.05, 1, .25, .3, PLUM), (.75, 1.05, .2, .2, PINK)])
    out += f'<rect x="16" y="16" width="{w-32}" height="{h-32}" rx="10" fill="{BG}" opacity=".88"/>'
    out += text(36, 52, f"{calendar['totalContributions']} contributions in the last year", 20, extra='font-weight="700"')
    for i, week in enumerate(calendar["weeks"][-53:]):
        for day in week["contributionDays"]:
            out += (f'<rect x="{36 + i*15.6:.1f}" y="{72 + day["weekday"]*15.6:.1f}" width="12" height="12" '
                    f'rx="2.5" fill="{LEVELS[day["contributionLevel"]]}"/>')
    out += text(36, 218, "Latest commits", 17, ORANGE, 'font-weight="700"')
    for i, (repo, message, date) in enumerate(commits):
        y = 248 + i*27
        message = message if len(message) <= 62 else message[:61] + "…"
        out += text(36, y, repo[:28], 14, PINK) + text(270, y, message) + text(864, y, date, 13, extra='text-anchor="end" opacity=".65"')
    return svg(w, h, "Contribution graph and latest commits", out)


if __name__ == "__main__":
    with open("assets/activity.svg", "w", encoding="utf-8") as f:
        f.write(draw(*fetch()))
