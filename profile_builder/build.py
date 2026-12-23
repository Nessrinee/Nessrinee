#!/usr/bin/env python3
"""Generates every static SVG asset (dark + light) and README.md. Standard library only."""
import json, os, sys, re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import profile as P

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / P.ASSET_DIR
ICONS = json.loads((Path(__file__).parent / "icons.json").read_text())
CLOUD = "M6.5 19a4.5 4.5 0 0 1-.4-8.98A6 6 0 0 1 17.7 8.6 4.8 4.8 0 0 1 17.5 19z"
MAIL = "M3 6.5A1.5 1.5 0 0 1 4.5 5h15A1.5 1.5 0 0 1 21 6.5v11a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 17.5zm1.8.3 7.2 5.2 7.2-5.2z"

TH = {
    "dark":  dict(bg="#0d1117", card="#111a24", card2="#0b131c", line="#1f2e3d", text="#e6edf3", muted="#8b98a9", cy="#22d3ee", gr="#3fb950", chip="#0f2230"),
    "light": dict(bg="#ffffff", card="#f6f8fa", card2="#eef2f6", line="#d0d7de", text="#1f2328", muted="#59636e", cy="#0891b2", gr="#1a7f37", chip="#e3f3f7"),
}
SANS = "-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

def esc(s): return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")
def wrap(s, n):
    out, line = [], ""
    for w in str(s).split():
        if len((line + " " + w).strip()) > n: out.append(line); line = w
        else: line = (line + " " + w).strip()
    return out + ([line] if line else [])
def T(x, y, s, size=15, w=400, fill="#fff", mono=False, anchor="start", ls=0, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{MONO if mono else SANS}" font-size="{size}" font-weight="{w}" fill="{fill}" '
            f'text-anchor="{anchor}"{f" letter-spacing=\"{ls}\"" if ls else ""} {extra}>{esc(s)}</text>')
def svg(w, h, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">'
            f'<defs>{defs}</defs>{body}</svg>\n')
def pulse(x, y, c, r=5):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"><animate attributeName="opacity" values="1;.4;1" dur="2s" repeatCount="indefinite"/></circle>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}"><animate attributeName="r" values="{r};{r*2.6}" dur="2s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values=".7;0" dur="2s" repeatCount="indefinite"/></circle>')
def glyph(key, x, y, size, color):
    k = size / 24
    if key == "aws": d = CLOUD
    elif key == "mail": d = MAIL
    elif key in ICONS: d = ICONS[key]
    else: return f'<circle cx="{x + size/2}" cy="{y + size/2}" r="{size*0.18}" fill="{color}" opacity=".75"/>'
    if key == "aws": return f'<g transform="translate({x},{y}) scale({k})"><path d="{d}" fill="none" stroke="{color}" stroke-width="1.8" stroke-linejoin="round"/></g>'
    return f'<g transform="translate({x},{y}) scale({k})"><path d="{d}" fill="{color}"/></g>'
def chip(x, y, label, icon, t, h=32, fs=13):
    w = int(len(label) * fs * 0.58 + 22 + 22)
    return w, (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h//2}" fill="{t["chip"]}" stroke="{t["line"]}"/>' +
               glyph(icon, x + 11, y + (h - 16) / 2, 16, t["cy"]) + T(x + 33, y + h / 2 + 4.5, label, fs, 600, t["text"]))
def chips(x0, y0, items, t, maxw, h=32, fs=13, gap=8):
    x, y, out = x0, y0, ""
    for label, icon in items:
        w, s = chip(x, y, label, icon, t, h, fs)
        if x + w > x0 + maxw: x, y = x0, y + h + gap; w, s = chip(x, y, label, icon, t, h, fs)
        out += s; x += w + gap
    return out, y + h

files = {}
def add(name, fn):
    for m in ("dark", "light"): files[f"{name}-{m}.svg"] = fn(TH[m])

# ---------------------------------------------------------------- hero
def hero(t):
    W, H, h = 1000, 400, P.HERO
    defs = (f'<linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{t["cy"]}" stop-opacity="0"/><stop offset=".5" stop-color="{t["cy"]}" stop-opacity=".16"/><stop offset="1" stop-color="{t["cy"]}" stop-opacity="0"/></linearGradient>'
            f'<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{t["line"]}" stroke-width="1" opacity=".55"/></pattern>'
            f'<clipPath id="cp"><rect width="{W}" height="{H}" rx="18"/></clipPath>')
    b = f'<rect width="{W}" height="{H}" rx="18" fill="{t["card"]}"/><g clip-path="url(#cp)"><rect width="{W}" height="{H}" fill="url(#grid)"/>'
    b += f'<rect x="-300" y="0" width="300" height="{H}" fill="url(#g)"><animate attributeName="x" values="-300;1000" dur="7s" repeatCount="indefinite"/></rect></g>'
    b += f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="18" fill="none" stroke="{t["line"]}"/><rect x="0" y="48" width="5" height="{H-96}" rx="2.5" fill="{t["cy"]}"/>'
    b += pulse(54, 58, t["gr"]) + T(74, 63, h["status"], 13, 700, t["gr"], True, ls=1)
    b += T(40, 148, h["name"], 56, 800, t["text"])
    b += T(40, 198, h["role"], 26, 700, t["cy"])
    b += T(40, 238, h["line"], 17, 400, t["muted"])
    b += f'<line x1="40" y1="{H-92}" x2="520" y2="{H-92}" stroke="{t["line"]}"/>' + T(40, H - 58, h["tag"], 16, 600, t["text"], True)
    # animated pipeline motif: Git -> CI -> ECR -> EKS
    nodes = [("Git", 590), ("CI", 700), ("ECR", 810), ("EKS", 920)]
    y = 200
    b += f'<line x1="590" y1="{y}" x2="920" y2="{y}" stroke="{t["cy"]}" stroke-width="2" stroke-dasharray="6 8" opacity=".7"><animate attributeName="stroke-dashoffset" values="28;0" dur="1.6s" repeatCount="indefinite"/></line>'
    for lbl, cx in nodes:
        b += f'<rect x="{cx-34}" y="{y-34}" width="68" height="68" rx="16" fill="{t["card2"]}" stroke="{t["cy"]}" stroke-opacity=".7"/>' + T(cx, y + 6, lbl, 17, 800, t["text"], True, "middle")
    b += f'<circle r="6" fill="{t["gr"]}"><animateMotion dur="4s" repeatCount="indefinite" path="M590 {y} L920 {y}"/></circle>'
    b += T(755, y + 82, "pull request  to  production", 13, 500, t["muted"], True, "middle")
    return svg(W, H, b, defs)
add("hero", hero)

# ---------------------------------------------------------------- typing
def typing(t):
    W, H, lines = 1000, 64, P.TYPING
    n, f, fs = len(lines), 1 / len(lines), 26
    cw, dur = fs * 0.6, len(lines) * 4
    b = ""; defs = ""
    for i, s in enumerate(lines):
        st, wd = i * f, len(s) * cw + 4
        kt = [0, st, st + .55 * f, st + .95 * f, min(st + f - .002, .999), 1]
        kt = ";".join(f"{k:.4f}" for k in kt)
        defs += f'<clipPath id="c{i}"><rect x="40" y="0" width="{(wd if i == 0 else 0):.1f}" height="{H}"><animate attributeName="width" values="0;0;{wd:.1f};{wd:.1f};0;0" keyTimes="{kt}" dur="{dur}s" repeatCount="indefinite"/></rect></clipPath>'
        b += f'<g clip-path="url(#c{i})">' + T(40, 42, s, fs, 600, t["cy"], True) + '</g>'
        b += (f'<rect x="40" y="16" width="3" height="32" fill="{t["gr"]}" opacity="0"><animate attributeName="x" values="40;40;{40+wd:.1f};{40+wd:.1f};40;40" keyTimes="{kt}" dur="{dur}s" repeatCount="indefinite"/>'
              f'<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="{kt}" dur="{dur}s" repeatCount="indefinite"/></rect>')
    return svg(W, H, T(0, 42, "$", fs, 700, t["gr"], True) + b, defs)
add("typing", typing)

# ---------------------------------------------------------------- social icon circles + contact pills
def socials():
    s = [("linkedin", "LinkedIn", "nesrine-marouani", P.LINKEDIN), ("github", "GitHub", "Nessrinee", P.GITHUB), ("portfolio", "Portfolio", "devops-portfolio", P.PORTFOLIO)]
    if P.EMAIL: s.insert(1, ("email", "Email", P.EMAIL, "mailto:" + P.EMAIL))
    return s
def mark(key, x, y, size, t):
    if key == "linkedin": return T(x + size/2, y + size*0.78, "in", size*0.95, 800, t["cy"], False, "middle")
    if key == "email": return glyph("mail", x, y, size, t["cy"])
    if key == "portfolio": return glyph("vercel", x, y, size, t["cy"])
    return glyph(key, x, y, size, t["cy"])
for key, label, handle, url in socials():
    add(f"ico-{key}", lambda t, key=key: svg(56, 56,
        f'<circle cx="28" cy="28" r="27" fill="{t["card"]}" stroke="{t["line"]}"/><circle cx="28" cy="28" r="27" fill="none" stroke="{t["cy"]}" stroke-width="1.5"><animate attributeName="r" values="27;31" dur="2.6s" repeatCount="indefinite"/><animate attributeName="opacity" values=".5;0" dur="2.6s" repeatCount="indefinite"/></circle>'
        + mark(key, 16, 16, 24, t)))
    add(f"social-{key}", lambda t, key=key, label=label, handle=handle: svg(300, 64,
        f'<rect x=".5" y=".5" width="299" height="63" rx="14" fill="{t["card"]}" stroke="{t["line"]}"/><circle cx="36" cy="32" r="20" fill="{t["chip"]}"/>' + mark(key, 24, 20, 24, t)
        + T(72, 28, label, 16, 700, t["text"]) + T(72, 48, handle[:30], 13, 400, t["muted"], True)
        + f'<line x1="72" y1="60" x2="72" y2="60" stroke="{t["cy"]}" stroke-width="2"><animate attributeName="x2" values="72;286;72" dur="5s" repeatCount="indefinite"/></line>'))

# ---------------------------------------------------------------- nav pills + headings (animated divider)
for k, lbl in [("about", "About"), ("skills", "Skills"), ("projects", "Projects"), ("activity", "Activity"), ("contact", "Contact")]:
    add(f"nav-{k}", lambda t, lbl=lbl: svg(130, 38, f'<rect x=".5" y=".5" width="129" height="37" rx="19" fill="{t["card"]}" stroke="{t["line"]}"/>' + T(65, 24.5, lbl, 14, 600, t["text"], anchor="middle")))
for k, n, lbl in [("about", "01", "About me"), ("skills", "02", "Technical skills"), ("projects", "03", "Featured projects"), ("activity", "04", "GitHub activity"), ("contact", "05", "Let’s work together")]:
    def head(t, n=n, lbl=lbl):
        x0 = 56 + len(lbl) * 15.5 + 24
        return svg(1000, 64, T(0, 42, n, 15, 700, t["cy"], True) + T(40, 42, lbl, 28, 800, t["text"]) +
                   f'<line x1="{x0:.0f}" y1="33" x2="1000" y2="33" stroke="{t["line"]}"/><circle r="4" cy="33" fill="{t["cy"]}"><animate attributeName="cx" values="{x0:.0f};1000" dur="4.5s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;1;1;0" dur="4.5s" repeatCount="indefinite"/></circle>')
    add(f"h-{k}", head)

# ---------------------------------------------------------------- about cards
def about(t):
    pw, ph, g = 488, 184, 24; b = ""
    for i, (eb, ti, body) in enumerate(P.ABOUT):
        x, y = (i % 2) * (pw + g), (i // 2) * (ph + g)
        b += f'<rect x="{x}" y="{y}" width="{pw}" height="{ph}" rx="14" fill="{t["card"]}" stroke="{t["line"]}"/><rect x="{x}" y="{y+22}" width="3" height="28" fill="{t["cy"]}"/>'
        b += T(x + 24, y + 40, eb, 12, 700, t["cy"], True, ls=1.2) + T(x + 24, y + 72, ti, 20, 700, t["text"])
        for j, ln in enumerate(wrap(body, 62)[:4]): b += T(x + 24, y + 102 + j * 22, ln, 14.5, 400, t["muted"])
    b += f'<rect x="{pw+g+pw-30}" y="{ph+g+ph-34}" width="8" height="14" fill="{t["gr"]}"><animate attributeName="opacity" values="1;0;1" dur="1.2s" repeatCount="indefinite"/></rect>'
    return svg(1000, ph * 2 + g, b)
add("about", about)

# ---------------------------------------------------------------- skills (7 category cards, 2 columns)
def skills(t):
    cw, g = 488, 24; blocks = []
    for cat, items in P.SKILLS:
        body, bottom = chips(24, 58, items, t, cw - 48)
        blocks.append((cat, body, bottom + 24))
    b, y = "", 0; i = 0
    while i < len(blocks):
        last_alone = i == len(blocks) - 1
        row = blocks[i:i + (1 if last_alone else 2)]
        h = max(x[2] for x in row)
        for j, (cat, body, _) in enumerate(row):
            w = 1000 if last_alone else cw; x = j * (cw + g)
            b += f'<g transform="translate({x},{y})"><rect width="{w}" height="{h}" rx="14" fill="{t["card"]}" stroke="{t["line"]}"/>' + T(24, 34, cat.upper(), 12, 700, t["cy"], True, ls=1.2) + body + '</g>'
        y += h + g; i += len(row)
    return svg(1000, y - g, b)
add("skills", skills)

# ---------------------------------------------------------------- flagship card
def flagship(t):
    F, W, H = P.FLAGSHIP, 1000, 640
    b = f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="18" fill="{t["card"]}" stroke="{t["line"]}"/><rect width="{W}" height="4" rx="2" fill="{t["cy"]}"/>'
    b += T(32, 48, F["eyebrow"], 12, 700, t["cy"], True, ls=1.4) + T(32, 96, F["name"], 40, 800, t["text"]) + T(32, 130, F["tagline"], 17, 600, t["gr"])
    for j, ln in enumerate(wrap(F["desc"], 50)[:7]): b += T(32, 168 + j * 24, ln, 14.5, 400, t["muted"])
    cb, _ = chips(32, 352, F["chips"], t, 430); b += cb
    b += pulse(W - 92, 26, t["gr"], 4) + T(W - 78, 30, "ACTIVE", 11, 700, t["gr"], True, ls=1)
    # terminal
    tx0, ty0, tw, th = 500, 32, 468, 330
    b += f'<rect x="{tx0}" y="{ty0}" width="{tw}" height="{th}" rx="12" fill="{t["card2"]}" stroke="{t["line"]}"/><line x1="{tx0}" y1="{ty0+34}" x2="{tx0+tw}" y2="{ty0+34}" stroke="{t["line"]}"/>'
    for k, c in enumerate(("#ff5f57", "#febc2e", "#28c840")): b += f'<circle cx="{tx0+20+k*18}" cy="{ty0+17}" r="5" fill="{c}"/>'
    b += T(tx0 + tw / 2, ty0 + 21, "ci-cd · production gate", 12, 500, t["muted"], True, "middle")
    n, cyc = len(F["terminal"]), 14
    for i, (line, kind) in enumerate(F["terminal"]):
        col = {"c": t["muted"], "t": t["text"], "g": t["gr"]}[kind]
        a, e = (0.04 + i * 0.09), 0.97
        kt = f"0;{a:.3f};{a+0.02:.3f};{e};1"
        b += f'<g opacity="1"><animate attributeName="opacity" values="0;0;1;1;0" keyTimes="{kt}" dur="{cyc}s" repeatCount="indefinite"/>' + T(tx0 + 18, ty0 + 66 + i * 32, line, 13, 500 if kind != "c" else 400, col, True, extra='xml:space="preserve"') + '</g>'
    # pipeline diagram
    sy, sw, gap = 466, 144, 14; px = 32
    b += T(32, 454, "PIPELINE", 11, 700, t["cy"], True, ls=1.4)
    for i, (a1, a2) in enumerate(F["stages"]):
        x = px + i * (sw + gap)
        b += f'<rect x="{x}" y="{sy+14}" width="{sw}" height="76" rx="12" fill="{t["card2"]}" stroke="{t["line"]}"/>' + T(x + sw / 2, sy + 48, a1, 14, 700, t["text"], anchor="middle") + T(x + sw / 2, sy + 70, a2, 12, 400, t["muted"], True, "middle")
        if i < len(F["stages"]) - 1: b += T(x + sw + gap / 2, sy + 58, "›", 22, 700, t["cy"], anchor="middle")
    ex = px + len(F["stages"]) * (sw + gap) - gap
    b += f'<line x1="{px}" y1="{sy+104}" x2="{ex}" y2="{sy+104}" stroke="{t["line"]}" stroke-width="2"/><circle r="5" cy="{sy+104}" fill="{t["cy"]}"><animate attributeName="cx" values="{px};{ex}" dur="5s" repeatCount="indefinite"/></circle>'
    b += T(32, sy + 140, "Pipeline details come from merged pull requests in the repository.", 12, 400, t["muted"], True)
    return svg(W, H, b)
add("flagship", flagship)
for nm, lbl in (("repo", P.FLAGSHIP["repo_label"]), ("related", f'{P.RELATED["label"]}: {P.RELATED["note"]}')):
    add(f"link-{nm}", lambda t, lbl=lbl: svg(500, 52, f'<rect x=".5" y=".5" width="499" height="51" rx="12" fill="{t["card"]}" stroke="{t["line"]}"/>' + T(24, 32, lbl[:50], 14, 600, t["cy"], nm == "repo") + T(476, 33, "→", 18, 700, t["cy"], anchor="end")))

# ---------------------------------------------------------------- project cards
def card(c):
    def f(t):
        b = f'<rect x=".5" y=".5" width="489" height="259" rx="14" fill="{t["card"]}" stroke="{t["line"]}"/><rect x="24" y="0" width="60" height="3" fill="{t["cy"]}"/>'
        b += T(24, 46, c["name"], 21, 700, t["text"]) + T(466, 46, "↗", 18, 700, t["cy"], anchor="end")
        for j, ln in enumerate(wrap(c["desc"], 58)[:5]): b += T(24, 78 + j * 22, ln, 14, 400, t["muted"])
        cb, _ = chips(24, 206, c["chips"], t, 440, 30, 12); return svg(490, 260, b + cb)
    return f
for c in P.CARDS: add(f"card-{c['slug']}", card(c))

# ---------------------------------------------------------------- contact CTA + footer
def cta(t):
    b = f'<rect x=".5" y=".5" width="999" height="179" rx="16" fill="{t["card"]}" stroke="{t["line"]}"/><rect width="1000" height="4" rx="2" fill="{t["gr"]}"/>'
    b += f'<rect x="0" y="0" width="160" height="4" fill="{t["cy"]}"><animate attributeName="x" values="0;840;0" dur="6s" repeatCount="indefinite"/></rect>'
    b += pulse(44, 44, t["gr"]) + T(62, 49, "AVAILABLE FOR WORK", 13, 700, t["gr"], True, ls=1)
    b += T(32, 106, P.CONTACT["title"], 36, 800, t["text"]) + T(32, 142, P.CONTACT["line"], 16, 400, t["muted"]) + T(32, 166, "Connect on LinkedIn →", 15, 700, t["cy"])
    return svg(1000, 180, b)
add("cta", cta)
def footer(t):
    b = f'<path d="M0 40 H380 L400 40 L412 14 L428 66 L440 40 H1000" fill="none" stroke="{t["line"]}" stroke-width="2"/>'
    b += f'<path d="M0 40 H380 L400 40 L412 14 L428 66 L440 40 H1000" fill="none" stroke="{t["cy"]}" stroke-width="2.5" stroke-dasharray="120 1100" stroke-linecap="round"><animate attributeName="stroke-dashoffset" values="1220;0" dur="5s" repeatCount="indefinite"/></path>'
    b += T(500, 100, P.FOOTER[0], 17, 700, t["text"], anchor="middle") + T(500, 122, P.FOOTER[1], 13, 400, t["muted"], True, "middle")
    return svg(1000, 136, b)
add("footer", footer)

# ---------------------------------------------------------------- write assets + README
def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for n, c in files.items(): (OUT / n).write_text(c, encoding="utf-8")

    A = P.ASSET_DIR
    def pic(name, alt, attr, base=None):
        d, l = (f"{A}/{name}-dark.svg", f"{A}/{name}-light.svg") if base is None else (f"{base}/{name}-dark.svg", f"{base}/{name}-light.svg")
        return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="{d}"><source media="(prefers-color-scheme: light)" srcset="{l}">'
                f'<img alt="{esc(alt)}" src="{d}" {attr}></picture>')
    def a(url, inner): return f'<a href="{url}">{inner}</a>'
    RAW = f"https://raw.githubusercontent.com/{P.USERNAME}/{P.USERNAME}/{P.OUTPUT_BRANCH}"
    SOC = socials(); H = P.HERO; F = P.FLAGSHIP
    rows = "\n\n".join('<p align="center">\n' + "\n".join("  " + a(c["url"], pic(f"card-{c['slug']}", f"{c['name']}: {c['desc']} Tech: {', '.join(x[0] for x in c['chips'])}.", 'width="49%"')) for c in P.CARDS[i:i+2]) + "\n</p>" for i in range(0, len(P.CARDS), 2))
    skills_alt = " ".join(f"{cat}: {', '.join(x[0] for x in it)}." for cat, it in P.SKILLS)
    readme = f'''<p align="center">
    {pic("hero", f"{H['name']}, {H['role']}. {H['tag']}. {H['line']}. {H['status'].title()}.", 'width="100%"')}
    </p>

    <p align="center">
    {pic("typing", "Animated typing intro: " + "; ".join(P.TYPING), 'width="100%"')}
    </p>

    <p align="center">
    {"".join("  " + a(u, pic(f"ico-{k}", f"{l}: {hd}", 'height="56"')) + chr(10) for k, l, hd, u in SOC)}</p>

    <p align="center">
    {chr(10).join("  " + a("#" + k, pic("nav-" + k, k.title(), 'height="38"')) for k in ("about", "skills", "projects", "activity", "contact"))}
    </p>

    <a name="about"></a>
    {pic("h-about", "01 About me", 'width="100%"')}

    {P.ABOUT_INTRO}

    {pic("about", " ".join(f"{e}: {t_}. {b_}" for e, t_, b_ in P.ABOUT), 'width="100%"')}

    <a name="skills"></a>
    {pic("h-skills", "02 Technical skills", 'width="100%"')}

    {pic("skills", skills_alt, 'width="100%"')}

    <a name="projects"></a>
    {pic("h-projects", "03 Featured projects", 'width="100%"')}

    <p align="center">
    {a(F["repo"], pic("flagship", f"{F['name']}, flagship project: {F['tagline']}. {F['desc']} Stages: " + ", ".join(f"{s[0]} ({s[1]})" for s in F["stages"]) + ".", 'width="100%"'))}<br>{a(F["repo"], pic("link-repo", "Repository " + F["repo_label"], 'width="50%"'))}{a(P.RELATED["url"], pic("link-related", f"{P.RELATED['label']}: {P.RELATED['note']}", 'width="50%"'))}
    </p>

    {rows}

    <a name="activity"></a>
    {pic("h-activity", "04 GitHub activity", 'width="100%"')}

    <p align="center">
    {pic("snake-card", "Animated snake eating my contribution graph", 'width="100%"', RAW)}
    </p>

    <p align="center">
    {pic("dashboard", "My GitHub contributions over the last six months, as a daily grid with the total at the top. Rebuilt every 12 hours from real GitHub data.", 'width="100%"', RAW)}
    </p>

    <a name="contact"></a>
    {pic("h-contact", "05 Let’s work together", 'width="100%"')}

    <p align="center">
    {a(P.LINKEDIN, pic("cta", f"Available for work. {P.CONTACT['title']} {P.CONTACT['line']} Connect on LinkedIn.", 'width="100%"'))}
    </p>

    <p align="center">
    {chr(10).join("  " + a(u, pic(f"social-{k}", f"{l}: {hd}", f'width="{100 // len(SOC) - 1}%"')) for k, l, hd, u in SOC)}
    </p>

    <p align="center">
    {pic("footer", f"{P.FOOTER[0]}. {P.FOOTER[1]}", 'width="100%"')}
    </p>

    <!-- Generated by profile_builder/build.py. Edit profile_builder/profile.py, not this file. Brand icons: Simple Icons (CC0). -->
    '''
    readme = "\n".join(line.lstrip() for line in readme.splitlines()) + "\n"
    (ROOT / "README.md").write_text(readme, encoding="utf-8")
    print(f"wrote {len(files)} SVGs to {P.ASSET_DIR}/ and README.md" + ("" if P.EMAIL else "  (EMAIL is empty: email icon omitted)"))

if __name__ == "__main__":
    main()
