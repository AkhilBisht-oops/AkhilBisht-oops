"""Draws the dark 'Contribution Graph' (smooth white line + soft area) from your real GitHub activity
and saves it as contribution-graph.svg. Runs inside GitHub Actions; no extra libraries needed."""
import datetime as dt, json, os, sys, urllib.request

USER = "AkhilBisht-oops"
TITLE = "Akhil's Contribution Graph"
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
    return [(d.day, per.get(d.isoformat(), 0)) for d in days]


def nice_ticks(m):
    top = max(m, 4)
    step = 1
    for s in (1, 2, 5, 10, 20, 50, 100, 200, 500):
        if top / s <= 7:
            step = s
            break
    n = -(-top // step)
    return step, n * step


def render(points):
    W, H = 900, 420
    L, R, T, B = 80, 40, 80, 70
    pw, ph = W - L - R, H - T - B
    step, ymax = nice_ticks(max(c for _, c in points))
    xs = [L + pw * i / (len(points) - 1) for i in range(len(points))]
    ys = [T + ph - ph * c / ymax for _, c in points]
    path = f"M{xs[0]:.1f},{ys[0]:.1f}"
    for i in range(1, len(xs)):
        mx = (xs[i - 1] + xs[i]) / 2
        path += f" C{mx:.1f},{ys[i-1]:.1f} {mx:.1f},{ys[i]:.1f} {xs[i]:.1f},{ys[i]:.1f}"
    area = path + f" L{xs[-1]:.1f},{T+ph} L{xs[0]:.1f},{T+ph} Z"
    grid = ""
    for v in range(0, ymax + 1, step):
        y = T + ph - ph * v / ymax
        grid += f'<line x1="{L}" x2="{L+pw}" y1="{y:.1f}" y2="{y:.1f}" stroke="#ffffff" stroke-opacity=".08"/>'
        grid += f'<text x="{L-12}" y="{y+4:.1f}" text-anchor="end" class="t">{v}</text>'
    xl = "".join(f'<text x="{x:.1f}" y="{T+ph+24}" text-anchor="middle" class="t">{d}</text>'
                 for x, (d, _) in zip(xs, points))
    dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#ffffff"/>' for x, y in zip(xs, ys))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>text{{font-family:'Segoe UI',Arial,sans-serif;fill:#ffffff}}.t{{font-size:12px;fill:#c9d1d9}}</style>
<rect width="{W}" height="{H}" rx="6" fill="#0d1117"/>
<text x="{W/2}" y="38" text-anchor="middle" style="font-size:15px;font-weight:700">{TITLE}</text>
{grid}
<path d="{area}" fill="#ffffff" fill-opacity=".14"/>
<path d="{path}" fill="none" stroke="#ffffff" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
{dots}
{xl}
<text x="{W/2}" y="{H-14}" text-anchor="middle" class="t" style="font-size:12px;font-weight:700">Days</text>
<text transform="translate(22,{T+ph/2}) rotate(-90)" text-anchor="middle" class="t" style="font-size:12px;font-weight:700">Contributions</text>
</svg>'''


if __name__ == "__main__":
    pts = fetch_counts() if "--sample" not in sys.argv else [(d, c) for d, c in zip(
        [24, 25, 26, 27, 28, 29, 30, 1, 2, 3, 4, 5, 6, 7], [13, 6, 3, 1, 1, 2, 3, 1, 1, 1, 1, 16, 4, 2])]
    open(OUT, "w", encoding="utf-8").write(render(pts))
    print("Wrote", OUT, pts)
