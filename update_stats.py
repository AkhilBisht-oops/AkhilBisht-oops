"""Rebuilds stars.svg, forks.svg and followers.svg with live numbers from the GitHub API.
Reuses the Orbitron font already embedded in the existing stars.svg, so the badge look never changes."""
import json, os, re, urllib.request

USER = "AkhilBisht-oops"
OUT_DIR = "."  # badges live in the repo root

ICONS = {
    "star": "M12 1.5l3 6.9 7.5.7-5.7 5 1.7 7.4L12 17.5 5.5 21.5l1.7-7.4-5.7-5 7.5-.7z",
    "fork": "M6 3a3 3 0 0 0-1 5.8V10a2 2 0 0 0 2 2h4v3.2a3 3 0 1 0 2 0V12h4a2 2 0 0 0 2-2V8.8a3 3 0 1 0-2 0V10H7V8.8A3 3 0 0 0 6 3Z",
    "users": "M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8Zm0 2c-3.3 0-7 1.7-7 4v3h14v-3c0-2.3-3.7-4-7-4Zm8-2a3 3 0 1 0-1-5.8 5.5 5.5 0 0 1 0 5.6c.3.1.7.2 1 .2Zm1 2.2c1.8.7 3 1.9 3 3.8v3h-3v-3c0-1.4-.6-2.7-1.6-3.6.5-.1 1.1-.2 1.6-.2Z",
}
# Orbitron Bold advance widths at 11px including 2.2px letter spacing
W = {' ': 5.57, '0': 11.37, '1': 6.5, '2': 11.33, '3': 11.29, '4': 10.23, '5': 11.33, '6': 11.22, '7': 9.46, '8': 11.37, '9': 11.31, 'K': 10.97, 'M': 12.41, '.': 4.7, 'A': 11.4, 'B': 11.35, 'C': 11.24, 'D': 11.37, 'E': 10.63, 'F': 10.15, 'G': 11.33, 'H': 11.56, 'I': 4.55, 'J': 10.78, 'L': 10.77, 'N': 11.35, 'O': 11.31, 'P': 10.9, 'Q': 11.92, 'R': 11.27, 'S': 11.29, 'T': 10.55, 'U': 11.31, 'V': 13.23, 'W': 15.17, 'X': 11.13, 'Y': 11.07, 'Z': 11.23}


def api(url):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-stats"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def fetch_stats():
    user = api(f"https://api.github.com/users/{USER}")
    stars = forks = 0
    page = 1
    while True:
        repos = api(f"https://api.github.com/users/{USER}/repos?per_page=100&page={page}&type=owner")
        if not repos:
            break
        for r in repos:
            stars += r["stargazers_count"]
            forks += r["forks_count"]
        if len(repos) < 100:
            break
        page += 1
    return {"stars": stars, "forks": forks, "followers": user["followers"]}


def font_face():
    src = open(os.path.join(OUT_DIR, "stars.svg"), encoding="utf-8").read()
    m = re.search(r"@font-face\{.*?\}", src, re.S)
    if not m:
        raise SystemExit("Could not find the embedded font in stars.svg")
    return m.group(0)


def build(label, value, icon, face):
    value = str(value)
    text_w = sum(W.get(c, 11.3) for c in label) + 14 + sum(W.get(c, 11.3) for c in value)
    w = int(38 + text_w + 14)
    h = 34
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>{face}
text{{font-family:O,'Segoe UI',Arial,sans-serif;font-weight:700;font-size:11px;letter-spacing:2.2px;fill:#e6edf3}}</style>
<rect width="{w}" height="{h}" rx="4" fill="#0b0d12"/>
<g transform="translate(14,9) scale(.667)"><path fill="#e6edf3" d="{ICONS[icon]}"/></g>
<text x="38" y="21.5">{label}<tspan dx="14">{value}</tspan></text></svg>'''


if __name__ == "__main__":
    s = fetch_stats()
    print("Live stats:", s)
    face = font_face()
    for name, label, icon in [("stars", "STARS", "star"), ("forks", "FORKS", "fork"), ("followers", "FOLLOWERS", "users")]:
        with open(os.path.join(OUT_DIR, f"{name}.svg"), "w", encoding="utf-8") as f:
            f.write(build(label, s[name], icon, face))
