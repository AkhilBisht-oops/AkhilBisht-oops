"""Render the last 14 days of public GitHub activity as a profile SVG."""
import datetime as dt, json, os, sys, urllib.request

USER = "AkhilBisht-oops"
DAYS = 14                       # how many recent days to plot
OUT = "contribution-graph.svg"


def fetch_counts():
    today = dt.datetime.now(dt.timezone.utc).date()
    start = today - dt.timedelta(days=DAYS - 1)
    q = """query($u:String!,$f:DateTime!,$t:DateTime!){user(login:$u){contributionsCollection(from:$f,to:$t){
      contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"""
    body = json.dumps({"query": q, "variables": {
        "u": USER, "f": f"{start}T00:00:00Z", "t": f"{today}T23:59:59Z"}}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", data=body, headers={
        "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "profile-graph"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if "errors" in data:
        raise SystemExit(f"GraphQL error: {data['errors']}")
    per = {}
    for w in data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]:
        for d in w["contributionDays"]:
            per[d["date"]] = d["contributionCount"]
    days = [start + dt.timedelta(days=i) for i in range(DAYS)]
    return [(d, per.get(d.isoformat(), 0)) for d in days]


def render(points):
    """Draw a two-week summary. Each point is a (date, contribution count) pair."""
    total = sum(count for _, count in points)
    peak = max(1, max(count for _, count in points))
    start, end = (d.strftime("%b %d").replace(" 0", " ") for d in (points[0][0], points[-1][0]))
    label = "contribution" if total == 1 else "contributions"
    positions = [(292 + 44 * i, round(109 - 79 * n / peak, 1)) for i, (_, n) in enumerate(points)]
    line = " ".join(f"{x},{y}" for x, y in positions)
    dots, days = [], []
    for (date, count), (x, y) in zip(points, positions):
        dots.append(
            f'<circle cx="{x}" cy="{y}" r="4.5" fill="#c1ff62" stroke="#101c29" stroke-width="1.5">'
            f'<title>{date.isoformat()} · {count}</title></circle>'
        )
        days.append(f'<text x="{x}" y="136" text-anchor="middle">{date.day}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="156" viewBox="0 0 900 156" role="img">
<title>{total} GitHub {label} from {start} to {end}</title>
<defs>
  <linearGradient id="fade" x2="0" y2="1">
    <stop stop-color="#72cbff" stop-opacity=".55"/>
    <stop offset="1" stop-color="#278af5" stop-opacity=".08"/>
  </linearGradient>
</defs>
<rect width="900" height="156" rx="16" fill="#070e19"/>
<g font-family="Arial,Helvetica,sans-serif">
  <text x="32" y="40" fill="#c1ff62" font-size="15" font-weight="bold" letter-spacing="2.5">GITHUB ACTIVITY</text>
  <text x="32" y="84" fill="#f5f9ff" font-size="24" font-weight="bold">{total} {label}</text>
  <text x="32" y="120" fill="#b9d6f4" font-size="18">{start} – {end}</text>
</g>
<path d="M251 26V130 M292 30H864 M292 69.5H864 M292 109H864" fill="none" stroke="#243955"/>
<polygon points="292,109 {line} 864,109" fill="url(#fade)"/>
<polyline points="{line}" fill="none" stroke="#78cfff" stroke-width="3" stroke-linejoin="round"/>
{"".join(dots)}
<g fill="#b9d6f4" font-family="Consolas,monospace" font-size="14">{"".join(days)}</g>
</svg>
'''


if __name__ == "__main__":
    if "--sample" in sys.argv:
        start = dt.date(2026, 11, 24)
        pts = [(start + dt.timedelta(days=i), n) for i, n in enumerate(
            [13, 6, 3, 1, 1, 2, 3, 1, 1, 1, 1, 16, 4, 2])]
    else:
        pts = fetch_counts()
    with open(OUT, "w", encoding="utf-8") as svg:
        svg.write(render(pts))
    print("Wrote", OUT, pts)
