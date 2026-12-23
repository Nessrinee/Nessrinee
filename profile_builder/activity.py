#!/usr/bin/env python3
"""Builds dist/dashboard-{dark,light}.svg (real six-month contribution grid) and dist/snake-card-{dark,light}.svg.

Env: GH_TOKEN (GitHub token), GH_USER (default: Nessrinee).  MOCK=1 uses fake data for local layout tests only.
The dashboard shows only what the API returns: per-day counts, their total, and the date range.
"""
import json, os, re, sys, random, urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import profile as P
from build import TH, esc, T, svg   # reuse theme + helpers (build.py is import-safe: it only rewrites static assets)

USER = os.environ.get("GH_USER", P.USERNAME)
DIST = Path("dist"); DIST.mkdir(exist_ok=True)
LV = {"dark": ["#1a2431", "#0b4a57", "#0e7490", "#22d3ee", "#3fb950"], "light": ["#ebedf0", "#bdeaf2", "#67d4e6", "#0891b2", "#1a7f37"]}
ENUM = {"NONE": 0, "FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}

def fetch():
    end = datetime.now(timezone.utc).replace(microsecond=0)
    start = (end - timedelta(days=182)).replace(hour=0, minute=0, second=0)
    if os.environ.get("MOCK"):
        random.seed(3); days = []
        d = start.date()
        while d <= end.date():
            c = random.choice([0, 0, 0, 1, 2, 4, 7]); days.append((d, c, 0 if c == 0 else 1 if c < 2 else 2 if c < 4 else 3 if c < 7 else 4)); d += timedelta(days=1)
        return days
    q = "query($u:String!,$f:DateTime!,$t:DateTime!){user(login:$u){contributionsCollection(from:$f,to:$t){contributionCalendar{totalContributions weeks{contributionDays{date contributionCount contributionLevel}}}}}}"
    body = json.dumps({"query": q, "variables": {"u": USER, "f": start.isoformat().replace("+00:00", "Z"), "t": end.isoformat().replace("+00:00", "Z")}}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", body, {"Authorization": "bearer " + os.environ["GH_TOKEN"], "Content-Type": "application/json", "User-Agent": "profile-builder"})
    j = json.load(urllib.request.urlopen(req, timeout=60))
    if "errors" in j or not j.get("data", {}).get("user"): raise SystemExit("GraphQL error: " + json.dumps(j)[:500])
    cal = j["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return [(date.fromisoformat(d["date"]), d["contributionCount"], ENUM[d["contributionLevel"]]) for w in cal["weeks"] for d in w["contributionDays"]]

days = fetch()
total = sum(c for _, c, _ in days)
first, last = days[0][0], days[-1][0]
# column = week index (Sunday-start), row = weekday
col0 = first - timedelta(days=(first.weekday() + 1) % 7)
cells = [(((d - col0).days // 7), (d.weekday() + 1) % 7, c, lv, d) for d, c, lv in days]
ncols = max(x[0] for x in cells) + 1

def dashboard(m):
    t = TH[m]; W = 1000; pad = 24; left = 34
    pitch = min(30, (W - 2 * pad - left) / ncols); cell = pitch - 4
    gw = pitch * ncols; gx = pad + left + ((W - 2 * pad - left) - gw) / 2; gy = 112
    H = gy + 7 * pitch + 64
    b = f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="{t["card"]}" stroke="{t["line"]}"/><rect width="{W}" height="4" rx="2" fill="{t["cy"]}"/>'
    b += T(pad, 40, "LAST 6 MONTHS", 12, 700, t["cy"], True, ls=1.4)
    b += T(pad, 82, f"{total:,}", 34, 800, t["text"]) + T(pad + len(f"{total:,}") * 20 + 12, 82, "contributions", 15, 400, t["muted"])
    b += T(W - pad, 82, f"{first.strftime('%b %-d, %Y')} to {last.strftime('%b %-d, %Y')}", 13, 400, t["muted"], True, "end")
    for r, nm in ((1, "Mon"), (3, "Wed"), (5, "Fri")): b += T(pad, gy + r * pitch + cell * 0.75, nm, 11, 400, t["muted"], True)
    seen = None
    for col, row, cnt, lv, d in cells:
        x, y = gx + col * pitch, gy + row * pitch
        b += f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell:.1f}" height="{cell:.1f}" rx="5" fill="{LV[m][lv]}"><title>{d.isoformat()}: {cnt} contributions</title></rect>'
        if row == 0 and d.month != seen and d.day <= 21: b += T(x, gy - 12, d.strftime("%b"), 12, 600, t["muted"], True); seen = d.month
    # legend
    lx = W - pad - 5 * 22 - 70
    b += T(lx, H - 24, "Less", 11, 400, t["muted"], True)
    for i, c in enumerate(LV[m]): b += f'<rect x="{lx+36+i*22}" y="{H-36}" width="16" height="16" rx="4" fill="{c}"/>'
    b += T(lx + 36 + 5 * 22 + 4, H - 24, "More", 11, 400, t["muted"], True)
    # sweep highlight over the grid
    b += f'<rect x="{gx:.0f}" y="{gy-4}" width="60" height="{7*pitch+4:.0f}" fill="{t["cy"]}" opacity="0"><animate attributeName="x" values="{gx:.0f};{gx+gw-60:.0f}" dur="6s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;.08;0" dur="6s" repeatCount="indefinite"/></rect>'
    return svg(W, int(H), b)

def snake_card(m):
    t = TH[m]; p = DIST / f"snake-{m}.svg"; W = 1000
    inner, vb, sw, sh = "", "", 0, 0
    if p.exists():
        s = p.read_text(); head = re.search(r"<svg[^>]*>", s).group(0)
        vb = re.search(r'viewBox="([^"]+)"', head).group(1); _, _, sw, sh = map(float, vb.split())
        inner = re.sub(r"^[\s\S]*?<svg[^>]*>", "", s, count=1); inner = re.sub(r"</svg>\s*$", "", inner)
    sc = (W - 48) / sw if sw else 1; hh = sh * sc if sw else 120; H = int(hh + 74)
    b = f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="{t["card"]}" stroke="{t["line"]}"/><rect width="{W}" height="4" rx="2" fill="{t["gr"]}"/>'
    b += T(24, 40, "CONTRIBUTION SNAKE", 12, 700, t["cy"], True, ls=1.4)
    if inner: b += f'<svg x="24" y="56" width="{W-48}" height="{hh:.0f}" viewBox="{vb}">{inner}</svg>'
    return svg(W, H, b)

for m in ("dark", "light"):
    (DIST / f"dashboard-{m}.svg").write_text(dashboard(m), encoding="utf-8")
    (DIST / f"snake-card-{m}.svg").write_text(snake_card(m), encoding="utf-8")
print(f"dashboard: {total} contributions, {first} to {last}; snake-card written")
