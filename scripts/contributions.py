"""Draw the contribution calendar in the portfolio's colours (assets/contributions.svg).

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
MONTHS = ["Janv.", "Févr.", "Mars", "Avr.", "Mai", "Juin",
          "Juil.", "Août", "Sept.", "Oct.", "Nov.", "Déc."]
QUERY = """query($login: String!) {
  user(login: $login) { contributionsCollection { contributionCalendar {
    totalContributions
    weeks { contributionDays { date weekday contributionLevel } }
  } } }
}"""


def text(value, x, y, font, size, fill, spacing=0, anchor="start"):
    """Text as outlines: an SVG shown by GitHub cannot load web fonts."""
    face = FONTS[font]
    scale = size / face["em"]
    width = sum(face["g"][c][0] * scale + spacing for c in value) - spacing
    if anchor == "end":
        x -= width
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


def render(calendar):
    weeks = calendar["weeks"][-53:]
    left, top = 62, 90
    out = [f'<rect x="1" y="1" width="878" height="238" rx="12" fill="{INK}" '
           f'stroke="{BORDER}" stroke-width="2"/>',
           text("CONTRIBUTIONS", 26, 40, "display", 20, GOLD, 2),
           text(f'{calendar["totalContributions"]} sur les douze derniers mois',
                854, 40, "body", 18, ARCANE, anchor="end")]
    previous, last_label = None, -3
    for column, week in enumerate(weeks):
        x = left + column * 15
        month = date.fromisoformat(week["contributionDays"][0]["date"]).month
        if month != previous and column - last_label >= 3 and column < 51:
            out.append(text(MONTHS[month - 1], x, 78, "body", 14, PARCH))
            last_label = column
        previous = month
        for day in week["contributionDays"]:
            out.append(square(x, top + day["weekday"] * 15, day["contributionLevel"]))
    for weekday, label in ((1, "Lun"), (3, "Mer"), (5, "Ven")):
        out.append(text(label, 26, top + weekday * 15 + 11, "body", 13, MUTED))
    out.append(text("Moins", 742, 218, "body", 13, MUTED, anchor="end"))
    out.extend(square(750 + i * 15, 208, level) for i, level in enumerate(LEVELS))
    out.append(text("Plus", 830, 218, "body", 13, MUTED))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 240" width="880" '
            f'height="240" role="img" aria-label="Contributions GitHub">{"".join(out)}</svg>\n')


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
    calendar = payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    (ROOT / "assets" / "contributions.svg").write_text(render(calendar), encoding="utf-8")


if __name__ == "__main__":
    main()
