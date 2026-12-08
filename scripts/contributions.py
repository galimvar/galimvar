"""Draw the activity card (figures, calendar, languages) in the portfolio's colours (assets/contributions.svg).

Run daily by .github/workflows/contributions.yml. Standard library only.
"""

import json
import os
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONTS = json.loads((ROOT / "scripts" / "glyphs.json").read_text())

INK, BORDER, PARCH = "#17141f", "#3a3350", "#f3e9d2"
MUTED, GOLD, ARCANE = "#b9afc9", "#e0b04a", "#5cc8b5"
LEVELS = {
    "NONE": "#2b2539",
    "FIRST_QUARTILE": "#5c4a2a",
    "SECOND_QUARTILE": "#8d6b28",
    "THIRD_QUARTILE": "#c29432",
    "FOURTH_QUARTILE": "#f7d375",
}
COLORS = [GOLD, ARCANE, PARCH, "#c4704f", "#8f7fc4", "#6b6480"]
MONTHS = ["Janv.", "Févr.", "Mars", "Avr.", "Mai", "Juin",
          "Juil.", "Août", "Sept.", "Oct.", "Nov.", "Déc."]
QUERY = """query($login: String!) {
  user(login: $login) { contributionsCollection { totalPullRequestContributions contributionCalendar {
    totalContributions
    weeks { contributionDays { date weekday contributionLevel } }
  } }
  repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
    nodes { name languages(first: 10) { edges { size node { name } } } }
  } }
}"""


def text(value, x, y, font, size, fill, spacing=0, anchor="start"):
    """Text as outlines: an SVG shown by GitHub cannot load web fonts."""
    face = FONTS[font]
    value = "".join(c for c in value if c in face["g"])
    scale = size / face["em"]
    width = sum(face["g"][c][0] * scale + spacing for c in value) - spacing
    if anchor == "end":
        x -= width
    elif anchor == "middle":
        x -= width / 2
    paths = []
    for char in value:
        advance, outline = face["g"][char]
        if outline:
            paths.append(f'<path transform="translate({x:.1f} {y}) '
                         f'scale({scale:.5f} {-scale:.5f})" d="{outline}"/>')
        x += advance * scale + spacing
    return f'<g fill="{fill}">{"".join(paths)}</g>'


def square(x, y, level):
    return f'<rect x="{x}" y="{y}" width="12" height="12" rx="3" fill="{LEVELS[level]}"/>'


def language_shares(repositories, profile):
    """Share of each language in the public repositories, the five largest first."""
    sizes = {}
    for repository in repositories:
        if repository["name"].lower() == profile.lower():
            continue  # this README and its script are not a project
        for edge in repository["languages"]["edges"]:
            name = edge["node"]["name"]
            name = "SQL" if name in ("PLpgSQL", "PLSQL", "TSQL") else name
            sizes[name] = sizes.get(name, 0) + edge["size"]
    total = sum(sizes.values()) or 1
    ranked = sorted(sizes.items(), key=lambda item: item[1], reverse=True)
    shares = [(name, size / total) for name, size in ranked[:5]]
    if len(ranked) > 5:
        shares.append(("Autres", sum(size for _, size in ranked[5:]) / total))
    return shares


def render(calendar, pull_requests, languages):
    weeks = calendar["weeks"][-53:]
    active_days = sum(day["contributionLevel"] != "NONE"
                      for week in weeks for day in week["contributionDays"])
    left, top = 62, 196
    out = [f'<rect x="1" y="1" width="878" height="438" rx="12" fill="{INK}" '
           f'stroke="{BORDER}" stroke-width="2"/>',
           text("CONTRIBUTIONS", 26, 40, "display", 20, GOLD, 2),
           text("sur les douze derniers mois", 854, 40, "body", 17, MUTED, anchor="end")]
    for x, value, label in ((180, calendar["totalContributions"], "contributions"),
                            (440, active_days, "jours de code"),
                            (700, pull_requests, "pull requests")):
        out.append(f'<circle cx="{x}" cy="95" r="38" fill="none" stroke="{ARCANE}" stroke-width="2"/>')
        out.append(text(str(value), x, 105, "display", 27, PARCH, anchor="middle"))
        out.append(text(label, x, 155, "body", 17, ARCANE, anchor="middle"))
    previous, last_label = None, -3
    for column, week in enumerate(weeks):
        x = left + column * 15
        month = date.fromisoformat(week["contributionDays"][0]["date"]).month
        if month != previous and column - last_label >= 3 and column < 51:
            out.append(text(MONTHS[month - 1], x, top - 12, "body", 14, PARCH))
            last_label = column
        previous = month
        for day in week["contributionDays"]:
            out.append(square(x, top + day["weekday"] * 15, day["contributionLevel"]))
    for weekday, label in ((1, "Lun"), (3, "Mer"), (5, "Ven")):
        out.append(text(label, 26, top + weekday * 15 + 11, "body", 13, MUTED))
    out.append(text("Moins", 742, 324, "body", 13, MUTED, anchor="end"))
    out.extend(square(750 + i * 15, 314, level) for i, level in enumerate(LEVELS))
    out.append(text("Plus", 830, 324, "body", 13, MUTED))

    out.append(f'<path d="M26 342H854" stroke="{BORDER}"/>')
    out.append(text("LANGAGES", 26, 372, "display", 15, GOLD, 2))
    out.append('<clipPath id="bar"><rect x="26" y="386" width="828" height="12" rx="6"/></clipPath>')
    x = 26.0
    for (name, share), color in zip(languages, COLORS):
        out.append(f'<rect clip-path="url(#bar)" x="{x:.1f}" y="386" width="{share * 828:.1f}" height="12" fill="{color}"/>')
        x += share * 828
    for index, ((name, share), color) in enumerate(zip(languages, COLORS)):
        x = 26 + index * 138
        out.append(f'<circle cx="{x + 5}" cy="418" r="5" fill="{color}"/>')
        out.append(text(f"{name} {round(share * 100)} %", x + 16, 423, "body", 14, PARCH))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 440" width="880" '
            f'height="440" role="img" aria-label="Activité GitHub">{"".join(out)}</svg>\n')


def main():
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY,
                         "variables": {"login": os.environ["LOGIN"]}}).encode(),
        headers={"Authorization": f'Bearer {os.environ["GITHUB_TOKEN"]}'},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if "errors" in payload:
        raise SystemExit(payload["errors"])
    user = payload["data"]["user"]
    collection = user["contributionsCollection"]
    calendar = collection["contributionCalendar"]
    languages = language_shares(user["repositories"]["nodes"], os.environ["LOGIN"])
    (ROOT / "assets" / "contributions.svg").write_text(render(calendar, collection["totalPullRequestContributions"], languages), encoding="utf-8")


if __name__ == "__main__":
    main()
