# SPDX-FileCopyrightText: 2026 Petrov Adrian-Marian
# SPDX-License-Identifier: AGPL-3.0-only
# SAHANU was created by Petrov Adrian-Marian.
# Additional terms under GNU AGPL section 7(b) and (c) in NOTICE.md.
"""Writes the website in docs/. Every number and curve on it is calculated by the engine while this runs."""
from html import escape as esc
from pathlib import Path
import json, math, random, re, sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from sahanu import __version__, core, ladder, reallife  # noqa: E402

DOCS = ROOT / "docs"
SITE = "https://adrianpetrov00-sudo.github.io/SAHANU/"
REPO = "https://github.com/adrianpetrov00-sudo/SAHANU"
SPACE = "https://huggingface.co/spaces/aditz291/SAHANU"
LINKS = "https://linktr.ee/adrian.petrov00"
ZIP = f"{REPO}/raw/main/SAHANU_COMPLETE_DROP_THIS_INTO_AI_AGENT_CHAT.zip"
DATE = "2026-12-24"
AUTHOR = {"@type": "Person", "name": "Petrov Adrian-Marian", "url": LINKS}
NAV = [("experiments/", "Examples"), ("rules.html", "Rules"), ("app/", "Lab"), ("challenge.html", "Challenge")]
FROM = f"git+{REPO}"                              # works today, also before the packages are on PyPI and npm
VIEW = {"wide": {"w": 2200, "h": 1238, "fov": 1.0, "F": [-0.31593, 0.04308, 0.9478], "U": [0.01362, 0.99907, -0.04087], "cam": [0, 2.4, -7.2], "man": [0.59818, 0.47819, 0.155, 0.21729]},
        "tall": {"w": 1100, "h": 1833, "fov": 1.3, "F": [0.0, -0.03785, 0.99928], "U": [0.0, 0.99928, 0.03785], "cam": [0, 2.4, -7.2], "man": [0.35364, 0.43153, 0.29091, 0.14348]}}
pages = []


def R(name, *a, **k):
    return getattr(core, name)(*a, **k)["result"]


def button(text, kind="btn", href=None, **data):
    return f'<a class="{kind}" href="{href}">{text}</a>'


def further(questions, title="This page ends here. SAHANU doesn't.", text="What you just read is one example. Take one of these questions, change a word, or write your own. Your AI does the rest."):
    """The door at the end of every page: a question the visitor can take to their own AI."""
    q = "".join(f'<button type="button" data-q="{esc(x)}" aria-pressed="{"true" if i == 0 else "false"}">{esc(x)}</button>' for i, x in enumerate(questions))
    return f"""<section class="further"><div class="wrap"><h2>{title}</h2><p>{text}</p><div class="qs">{q}</div>
<label>Your question<textarea rows="4" data-ask>{esc(questions[0])}</textarea></label>
<p class="small">Your AI doesn't have SAHANU yet? <a href="@/install.html">Put it into Claude, ChatGPT, Codex or Gemini CLI</a>. It takes a minute and costs nothing.</p></div></section>"""


def write(path, title, text, body, kind="WebPage", art="road", h1=None, lead="", more=None, extra=None, head="", script="", image="img/og.jpg"):
    """One page with its metadata. All links in the body are written from the root (@/) and made relative here."""
    up = "../" * path.count("/")
    clean = "" if path == "index.html" else path.replace("index.html", "")
    ld = [{"@context": "https://schema.org", "@type": kind, "name": title, "headline": title, "description": text, "url": SITE + clean, "image": SITE + image,
           "author": AUTHOR, "creator": AUTHOR, "inLanguage": "en", "dateModified": DATE, "license": "https://spdx.org/licenses/AGPL-3.0-only.html"}, *(extra or [])]
    nav = "".join(f'<a href="{up}{h}"{" aria-current=page" if clean == h or (h == "experiments/" and clean.startswith(h)) else ""}>{t}</a>' for h, t in NAV)
    top = f'<header class="top"><div class="wrap"><a class="name" href="{up or "./"}">SAHANU</a><nav aria-label="Main">{nav}<a class="put" href="{up}install.html">Put it in your AI</a></nav></div></header>'
    if path == "index.html":
        body = body.replace("@TOP", top)
    else:
        sky = f'<img class="sky" src="@/img/{art}.webp" alt="" width="1600" height="889" fetchpriority="high">' if art else ""
        body = f"""<div class="art{"" if art else " bare"}">{sky}{top}<div class="wrap over"><h1>{h1 or esc(title)}</h1>{f'<p class="lead">{lead}</p>' if lead else ""}</div></div>
<main id="main" class="page"><div class="wrap">{body}</div></main>{further(more) if more else ""}"""
    full = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(text)}">
<meta name="author" content="Petrov Adrian-Marian">
<meta name="theme-color" content="#081430">
<link rel="canonical" href="{SITE}{clean}">
<link rel="icon" type="image/png" href="{up}app/assets/icon.png">
<link rel="stylesheet" href="{up}app/assets/style.css">
<link rel="alternate" type="text/plain" href="{SITE}llms.txt" title="Overview for AI agents">
<meta property="og:type" content="website"><meta property="og:site_name" content="SAHANU">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(text)}">
<meta property="og:url" content="{SITE}{clean}"><meta property="og:image" content="{SITE}{image}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")}</script>
{head}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{body.replace("@/", up or "./")}
<footer><div class="wrap"><p class="last">You have seen one corner. The rest starts with a question.</p><nav aria-label="More"><a href="{up}install.html">Put it in your AI</a><a href="{REPO}">Source on GitHub</a><a href="{SPACE}">Hugging Face</a><a href="{up}gallery.html">Gallery</a><a href="{up}science.html">Science</a><a href="{up}agents.html">For AI agents</a><a href="{REPO}/tree/main/old-versions">Old versions</a><a href="{LINKS}">Videos and links</a></nav>
<p>SAHANU was created by Petrov Adrian-Marian. Free software under AGPL-3.0-only with <a href="{REPO}/blob/main/NOTICE.md">attribution terms</a>, provided as is and without warranty.</p>
<p>A virtual mathematical model. It makes no claim about physical dimensions or universes. The skies on these pages are illustrations made by code.</p></div></footer>
<script src="{up}app/assets/ask.js"></script>{script.replace("@/", up or "./")}
</body>
</html>
"""
    f = DOCS / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(full, "utf-8", newline="\n")
    if path != "404.html":
        pages.append((clean, title, text))


def path_of(pts, w, h, pad=8, keep=700):
    """An SVG path through calculated points, fitted into a box."""
    step = max(1, len(pts) // keep)
    pts = pts[::step] + [pts[-1]]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    s = min((w - 2 * pad) / ((max(xs) - min(xs)) or 1), (h - 2 * pad) / ((max(ys) - min(ys)) or 1))
    cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    return "M" + "L".join(f"{w / 2 + (x - cx) * s:.1f} {h / 2 - (y - cy) * s:.1f}" for x, y in pts)


GRAD = '<defs><linearGradient id="g" x1="0" x2="1"><stop stop-color="#4ea6ff"/><stop offset=".5" stop-color="#fff"/><stop offset="1" stop-color="#ffc94d"/></linearGradient></defs>'


def svg(w, h, inside, label):
    return f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}" font-family="Hanken,sans-serif" font-size="17" fill="#b9c5e4">{GRAD}{inside}</svg>'


def table(head, rows, first_text=True):
    c = lambda i: "" if first_text and i == 0 else ' class="n"'
    return '<div class="scroll"><table><thead><tr>' + "".join(f"<th{c(i)}>{x}</th>" for i, x in enumerate(head)) + "</tr></thead><tbody>" + "".join(
        "<tr>" + "".join(f"<td{c(i)}>{x}</td>" for i, x in enumerate(r)) + "</tr>" for r in rows) + "</tbody></table></div>"


# ---- figures ------------------------------------------------------------------------------------
def fig_flowers():
    out = ""
    for i, x in enumerate((0, 0.52, 1.4, 7.1, 19.87, 70)):
        r = R("orbit_path", x, turns=(1, 5, 8, 12, 30, 40)[i])
        cx, cy = i % 3 * 330, i // 3 * 370
        out += f'<g transform="translate({cx},{cy})"><path d="{path_of(r["points"], 320, 310)}" fill="none" stroke="url(#g)" stroke-width="{1.8 if i < 4 else 1.1}"/><text x="160" y="342" text-anchor="middle" fill="#fff" font-size="21" font-weight="650">3D[{x}]</text></g>'
    return svg(980, 730, out, "Six calculated orbits, from the closed ellipse of 3D[0] to dense flowers at 3D[70]")


def fig_clap():
    ds, out, X = (2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6, 6.5, 7), "", lambda p: 170 + 780 * (math.log10(p) + 2) / 4
    for p, t in ((.01, "0.01%"), (.1, "0.1%"), (1, "1%"), (10, "10%"), (100, "100%")):
        out += f'<path d="M{X(p)} 20V{len(ds) * 44 + 24}" stroke="#36508a"/><text x="{X(p)}" y="{len(ds) * 44 + 50}" text-anchor="middle">{t}</text>'
    rows = []
    for i, d in enumerate(ds):
        v, y = 100 * R("clap", d)["left_relative_to_peak"], 44 + i * 44
        quiet = d in (3, 5, 7)
        out += f'<text x="140" y="{y + 6}" text-anchor="end" fill="#fff">{d}D</text>'
        out += f'<text x="178" y="{y + 6}" fill="#ffc94d" font-weight="650">silence</text>' if quiet else f'<path d="M170 {y}H{X(v):.1f}" stroke="#4ea6ff" stroke-width="4"/><circle cx="{X(v):.1f}" cy="{y}" r="8" fill="#79c1ff"/>'
        rows.append((f"{d}D", "0, exactly. The grid gives less than 0.00001%" if quiet else f"{v:.3g}%"))
    return svg(980, len(ds) * 44 + 60, out, "How much of a clap is left in dimensions 2 to 7. Only 3D, 5D and 7D end in silence"), rows


def fig_lean():
    out = ""
    for i, d in enumerate(range(3, 15)):
        a, x, y = R("lean", d)["degrees"], 82 + i % 6 * 163, 95 + i // 6 * 230
        out += f'<text transform="translate({x},{y}) rotate({a})" y="42" text-anchor="middle" font-family="Besley,serif" font-weight="800" font-size="125" fill="{"#fff" if d > 5 else "#ffc94d"}">6</text><text x="{x}" y="{y + 105}" text-anchor="middle" fill="#fff" font-weight="650">{d}D</text><text x="{x}" y="{y + 127}" text-anchor="middle">{a % 360}°</text>'
    return svg(980, 465, out, "The number 6 at its angle in dimensions 3 to 14. It is upright in 6D and upside down in 14D")


def fig_shapes():
    out, rows = "", []
    for i, p in enumerate(("0", "1/3", "1", "3", "20")):
        r = R("shape", p, 6)
        if i:
            out += f'<g transform="translate({(i - 1) % 2 * 495},{(i - 1) // 2 * 270})"><path d="{path_of(r["points"], 470, 205, keep=3000)}" fill="none" stroke="url(#g)" stroke-width="1.6" stroke-linejoin="round"/><text x="235" y="240" text-anchor="middle" fill="#fff" font-size="21" font-weight="650">{r["subdimension"]}</text></g>'
        rows.append((r["subdimension"], f"{r['defined_dimension']:.3f}", "–" if r["measured_dimension"] is None else f"{r['measured_dimension']:.3f}"))
    return svg(980, 530, out, "Curves for four subdimensions of 1D. They get rougher until they nearly fill the plane"), rows


def fig_strangers():
    out, r = "", random.Random(70)
    for k, (d, col) in enumerate(((3, "#4ea6ff"), (70, "#ffc94d"))):
        bins = [0] * 60
        for _ in range(6000):
            while True:
                a, b = ([r.randint(1, 10) for _ in range(d)] for _ in "ab")
                if len(set(a)) > 1 and len(set(b)) > 1:
                    break
            bins[min(59, int(reallife.angle(a, b) / 3))] += 1
        y0, m = 215 + k * 235, max(bins)
        out += "".join(f'<rect x="{40 + i * 15}" y="{y0 - 170 * v / m:.1f}" width="13" height="{170 * v / m:.1f}" fill="{col}"/>' for i, v in enumerate(bins)) + f'<path d="M40 {y0}H940" stroke="#6880b8"/><text x="40" y="{y0 - 175}" fill="#fff" font-weight="650" font-size="20">{d} songs</text>'
        for g in (0, 45, 90, 135, 180):
            out += f'<text x="{40 + g * 5}" y="{y0 + 25}" text-anchor="middle">{g}°</text>'
    return svg(980, 480, out, "Angles between 6,000 random pairs. With 3 songs anything is possible, with 70 songs almost everyone is near 90 degrees")


def fig_middle():
    X, Y, out = lambda d: 70 + (d - 2) * 60, lambda r: 330 - r * 90, ""
    for r in range(4):
        out += f'<path d="M70 {Y(r)}H910" stroke="#36508a"/><text x="52" y="{Y(r) + 6}" text-anchor="end">{r}</text>'
    pts = [(d, R("middle_ball", d)["radius"]) for d in range(2, 17)]
    out += f'<path d="M70 {Y(2)}H910" stroke="#ffc94d" stroke-width="3"/><text x="78" y="{Y(2) - 12}" fill="#ffc94d" font-weight="650">Wall of the box</text><path d="M' + "L".join(f"{X(d)} {Y(r):.1f}" for d, r in pts) + '" fill="none" stroke="#4ea6ff" stroke-width="3"/>'
    out += "".join(f'<circle cx="{X(d)}" cy="{Y(r):.1f}" r="7" fill="{"#fff" if r > 2 else "#79c1ff"}"/><text x="{X(d)}" y="358" text-anchor="middle">{d}D</text>' for d, r in pts)
    return svg(980, 370, out + f'<text x="{X(16) - 10}" y="{Y(3) - 14}" fill="#fff" font-weight="650" text-anchor="end">Radius of the middle ball</text>', "The radius of the middle ball passes the wall of its box after 9D"), pts


def fig_horn():
    out = ""
    for k, d in enumerate((3, 5)):
        w = R("horn", d, rows=25)["rows"]
        X, y0 = lambda q: 60 + (q["at_cm"] - 10) * 40, 90 + k * 220
        top, low = "L".join(f"{X(q):.0f} {y0 - q['inside_width_mm'] * 2:.1f}" for q in w), "L".join(f"{X(q):.0f} {y0 + q['inside_width_mm'] * 2:.1f}" for q in w)
        out += f'<path d="M{top}" stroke="#ffc94d" stroke-width="4" fill="none"/><path d="M{low}" stroke="#ffc94d" stroke-width="4" fill="none"/><text x="875" y="{y0 + 6}" fill="#fff" font-size="21" font-weight="650">{"Cone, 3D" if d == 3 else "Horn, 5D"}</text>'
    return svg(980, 470, out, "Cross-sections of a 3D cone and a 5D horn, drawn to scale from the calculated widths")


# ---- experiments --------------------------------------------------------------------------------
ART = {'flowers-between-3d-and-4d': ('sky-flower', ['What does a planet draw in 3D[my birth year]? Compare it with 3D[1 quadrillion].', 'Give the planet a moon in 3D[0.5]. Can the moon stay?', 'Find a subdimension where the flower has exactly nine petals. How many of them are there?']),
       'a-clap-in-every-dimension': ('sky-silence', ['What does my favourite chord sound like after it has crossed 4D? Make a sound file if you can.', 'Is there a broken dimension between 3D and 5D where a clap is almost silent? Look for it.', 'How would people talk in a dimension where no sound ever ends?']),
       'counting-to-a-million-dimensions': ('road', ['Start at 1 quadrillion and count a thousand dimensions from there. Show me the path.', 'How long would I need to count to 9 hextilions with each speed in the rulebook?', 'Invent a better way to count than Kahan. When does it break?']),
       'numbers-that-lean': ('sky-lean', ['How does my lucky number stand in 9D? Draw it.', 'In which dimensions does 2026 look the same when it stands on its head?', 'Make a clock whose numbers lean as they do in 5D. Can people still read it?']),
       'the-digits-of-the-world': ('sky-digits', ['Stack all the letters of my name. Which digit does the result look like most?', 'What do all the digits look like together in 4D, where they lean at 75°?', 'Invent a new digit that makes the 8 disappear.']),
       'a-shape-for-every-subdimension': ('sky-coast', ['Draw the coast of an island that lives in 1D[7]. How long is its beach?', 'What shape could a subuniverse have? Propose one and measure it.', 'Which subdimension of 1D looks most like a real tree?']),
       'two-strangers-in-70d': ('sky-strangers', ['How far apart are my friend and I? Ask us both ten questions and work it out.', 'In how many dimensions do two strangers stop being strangers?', 'Turn my ten favourite films into a place, and tell me who lives next to it.']),
       'the-ball-that-escapes-its-box': ('sky-box', ['Put a ball in a box in 1 quadrillion dimensions. How much of it is outside?', 'Which other shape escapes from its box? Find one that nobody would guess.', 'Put a box in a box in a box, as in Heraka. From where can the ball still be seen?']),
       'one-step-back': ('sky-horn', ['Design a horn for 4D that I can print, with a list of widths every centimetre.', 'What would a concert hall in 5D sound like in the last row?', 'How close would two people have to stand to whisper in 70D?']),
       'the-way-down-always-ends': ('sky-down', ['Play the game of the way down against me. You start in 9 hextilions D.', 'What is the longest way down you can find from 3D, number 8?', 'Can I walk down for ever if I am allowed to take parts of steps? Show me where I end up.'])}


def experiments():
    clap, clap_rows = fig_clap()
    shapes, shape_rows = fig_shapes()
    middle, mid = fig_middle()
    rec = json.loads((ROOT / "count-to-1000000D.json").read_text("utf-8"))
    global FAR
    FAR = R("count", 10**24 + 100_000, start=10**24)
    st = R("strangers", 70, 4000, 70)
    back = R("way_back", 300, 7)
    disc = json.loads((ROOT / "discoveries.json").read_text("utf-8"))["digits_of_the_world"]
    turns = [(f"3D[{x}]", f"{o['dimension']:.4f}", f"{o['turns_by_formula']:.4f}", f"{o['turns_flown']:.4f}") for x in (0, 0.5625, 1.25, 3, 8, 15) for o in [R("orbit", x)]]
    num = lambda v: f"{v:,}"
    return [
        dict(slug="flowers-between-3d-and-4d", q="How does a planet move between 3D and 4D?", a="It draws a flower. In 3D[x] it needs √(1+x) turns to come back to its closest point.",
             fig=fig_flowers(), cap="Six orbits with the same push. Only the subdimension changes. In 3D[0], which is our space, the path closes after one turn.",
             text="<p>Gravity gets weaker with distance because it spreads out over a surface. In dimension d that surface grows as r<sup>d−1</sup>, so the pull falls as 1/r<sup>d−1</sup>. SAHANU puts endless subdimensions between 3D and 4D, and 3D[x] has dimension 3 + x/(1+x).</p><p>For an orbit that is almost a circle, the engine flies the planet and counts the turns between two closest points. The law √(1+x) and the flight agree.</p>" + table(("Subdimension", "Dimension", "Turns, by the law", "Turns, flown"), turns),
             cmd="sahanu orbit 3", lab="t=flower&v=19.87&v=40", rests="Computed result, on a working definition. The dimension given to 3D[x] is a definition of this project. The physics is known: Newton already studied turning orbits, and in 1894 Asaph Hall tried to explain Mercury with a slightly different power of r.",
             real="Only partly. We can measure how close our space is to 3D[0]. The orbit of Mercury leaves room only for x below about 0.00000000001. To feel the difference by hand, roll a marble in a printed 3D funnel and a 4D funnel. In the simulation the first keeps it for about half a minute, the second for about a second."),
        dict(slug="a-clap-in-every-dimension", q="Where does a clap end in silence?", a="In 3D, 5D and 7D. In every other dimension we tried, whole or broken, something of the sound stays.",
             fig=clap, cap="What is left of a short clap after it has passed the listener, as a share of its peak. The scale is logarithmic.",
             text="<p>In our space a short clap reaches you, passes and is over. That is a property of three dimensions, not of sound in general. The engine calculates the wave after a clap in whole and broken dimensions from 2 to 7.</p>" + table(("Dimension", "Left after the clap"), clap_rows),
             cmd="sahanu clap 4", lab="t=clap&v=4", rests="Computed result. That odd dimensions from 3 up end in silence is known mathematics, called Huygens' principle. The step to broken dimensions uses the standard formula with a non-integer d.",
             real="In nature. Ripples on water spread in two dimensions. Drop a stone into a pond and the water keeps moving behind the first ring. Water waves have other reasons for that too, so it is a picture of the effect and not a clean test."),
        dict(slug="counting-to-a-million-dimensions", q="Can you count to the millionth dimension?", a="Yes, if you jump. And the millionth is not a special place. The road goes on behind it.",
             fig="", cap="", text="<p>Inside 1D there are parts without end, so walking never leaves it. To count dimensions you need three things: a fixed first step, a limit inside each dimension, and a jump. SAHANU calls this way of counting Kahan.</p>" + table(("Recorded run", "Value"), (
                 ("From", rec["from"].replace("10^-6", "0.000001")), ("To", "1,000,000D"), ("Dimensions visited", num(rec["dimensions_visited"])), ("Jumps", num(rec["jumps"])), ("Stops", num(rec["stops"])), ("Strictly in order", "yes" if rec["strictly_in_order"] else "no"), ("Fingerprint of the path (SHA-256)", f"<code>{rec['history_sha256'][:16]}…</code>"))) +
             "<p>This run stopped at one million because someone had to stop it. A second one started in dimension 1 quadrillion and went on from there: " + f"{num(FAR['jumps'])} more jumps, all in order." + " There is no dimension where counting ends.</p><p>If every dimension took a trillion steps, one step per second would need about 31.7 billion years for the first million. That number follows from the chosen steps and is not a measurement.</p>",
             cmd="sahanu count 1000000", lab="t=count&v=100000", rests="Computed result on the author's rule. The order is the lexicographic order of ordinals, known since Cantor.",
             real="At home, in the sense that counts here: run it. The count takes a few seconds on a computer. Nobody can visit dimensions with a body."),
        dict(slug="numbers-that-lean", q="Which way up is a number in 6D?", a="Upright again, if the pattern of the first three angles goes on.",
             fig=fig_lean(), cap="Gold: angles set by the author. White: what follows if the drops continue as 45°, 60° and so on.",
             text="<p>In SAHANU, numbers of the third dimension lie on their side. A lying 8 looks like ∞, but it is only an 8, and 9 comes after it. The author set 90° for 3D, 75° for 4D and 45° for 5D.</p><p>The drops are 15° and 30°. If they go on as 45°, 60° and so on, a number is upright in 6D, stands on its head in 14D, where 6 and 9 trade places, and the whole dance repeats every 48 dimensions.</p>",
             cmd="sahanu lean 6", lab="t=lean&v=6", rests="The first three angles are the author's rule. Everything above 5D is a working definition. The author has not fixed it.",
             real="Only in the model. You can print the 48 angles as a flip book and watch the number turn over."),
        dict(slug="the-digits-of-the-world", q="What do all the digits on Earth look like together?", a="An 8. Letters from the same fonts give only a blob.",
             fig='<img src="@/img/digits.webp" width="900" height="394" alt="600 digits from 60 writing systems add up to an 8, letters add up to a blob" loading="lazy">', cap="Left: the average of 600 digits. Middle: the closest single digit, the Bengali 4, which is written like an 8. Right: the average of 590 letters.",
             text=f"<p>Every digit from {disc['digit_systems']} writing systems with an open font, {disc['digits']} in all, was drawn at the same scale, centred and averaged. Then the average was compared with each single digit.</p>" + table(("Comparison", "Correlation"), (("Bengali 4, written like an 8", disc["correlation"]), ("Our 8", disc["western_8_correlation"]), ("Best digit for the letters instead", 0.568))) +
             "<p>The result depends on the drawing. Resampled 400 times at the same scale, the Bengali 4 came first 387 times. When every digit is stretched to the same height, it came first only 70 times, and an open ring, the Brahmi zero, competes with it.</p>",
             cmd="sahanu rules creation --search digits", lab="t=python", rests="Computed result, recorded in <code>discoveries.json</code>. Why it happens is open. A short search found no earlier version, which does not prove that there is none.",
             real="At home. Print the ten digits on clear film, lay them on top of each other and hold them against a window."),
        dict(slug="a-shape-for-every-subdimension", q="What does half a dimension look like?", a="Like a coastline that gets rougher until it nearly fills the plane.",
             fig=shapes, cap="Four subdimensions of 1D, drawn by the engine.",
             text="<p>Between 1D and 2D there are endless subdimensions. Draw 1D[x] as a curve that repeats itself at every scale, with dimension 1 + x/(1+x). Then a second method, box counting, measures the finished drawing without knowing the definition.</p>" + table(("Subdimension", "Defined", "Measured"), shape_rows) + "<p>The gap of a few hundredths is the usual error of a finite drawing.</p>",
             cmd="sahanu shape 1/3 --no-points", lab="t=shape&v=1/3&v=6", rests="Working definition. The curves are Cesàro curves, known for more than a century. Pairing them with Ladder addresses is what this project adds.",
             real="At home, one step higher. Crumple a sheet of paper. A crumpled ball has a dimension of about 2.5, which you can measure with four sizes of paper and a ruler."),
        dict(slug="two-strangers-in-70d", q="How different are two strangers?", a=f"At a right angle. With 70 songs, two random people stand {st['mean']:.0f}° apart, give or take {st['spread']:.0f}°.",
             fig=fig_strangers(), cap="Angles between 6,000 pairs of random people who rated 3 songs, and 6,000 pairs who rated 70.",
             text=f"<p>Rate 70 songs from 1 to 10 and you are one point in a space with 70 dimensions. The angle between two people says how alike they are. In few dimensions it can be anything. In many, nearly all of it collapses to 90°. In this run, {100 * st['share_below_70_degrees']:.2f}% of 4,000 random pairs came below 70°.</p>",
             cmd="sahanu strangers 70 --seed 70", lab="t=strangers&v=70&v=2000", rests="Computed result. That random directions in many dimensions are nearly at right angles is well known.",
             real="At home. Rate the same 70 songs as a friend, subtract each person's own average and work out the angle. Far below 90° means that you really share a taste. A song that everyone loves pulls strangers together too."),
        dict(slug="the-ball-that-escapes-its-box", q="Can a ball be too big for the box it is locked in?", a="Yes, from 10D on.",
             fig=middle, cap="Radius of the ball in the middle. The walls of the box are 2 away from the centre.",
             text="<p>Take a box 4 wide and put a ball of radius 1 in every corner. In the middle there is room for one more ball that touches them all. In 2D it is tiny. Its radius is √d − 1, so in 9D it touches the walls, and from 10D on it sticks out of the box that holds it.</p>" + table(("Dimension", "Radius"), [(f"{d}D", f"{r:.3f}") for d, r in mid if d in (2, 3, 9, 10, 16)] + [("1,000,000D", f"{R('middle_ball', 1_000_000)['radius']:,.0f}"), ("1 quadrillion D (10^24)", f"{R('middle_ball', 10**24)['radius']:,.0f}")]),
             cmd="sahanu middle-ball 10", lab="t=middle&v=10", rests="Computed result of a classic puzzle of geometry. SAHANU did not discover it.",
             real="Only in the model. In 2D and 3D you can build it with coins or oranges and see how small the middle one is."),
        dict(slug="one-step-back", q="How far does your voice carry in 70D?", a=f"One step. From 1 m to 2 m it loses {R('voice', 70)['quieter_by_dB']:.0f} dB.",
             fig=fig_horn(), cap="Inside of two horns, 10 to 30 cm from the tip, drawn to scale. Sound in the lower one spreads as it would in 5D.",
             text="<p>Sound gets quieter because it spreads over a surface that grows as distance<sup>d−1</sup>.</p>" + table(("Dimension", "Lost from 1 m to 2 m"), [(f"{d}D", f"{R('voice', d)['quieter_by_dB']:.1f} dB") for d in (3, 4, 5, 10, 70)]),
             cmd="sahanu voice 70", lab="t=horn&v=5&v=30&v=8", rests="Computed result from the geometry of spreading. No air and no walls are included.",
             real="At home, up to about 5D. Print a horn whose width grows with the square of the distance. The engine gives the widths. Speak into the narrow end and compare it with a plain cone: the 5D horn should cut the low notes much more. A simulation of the air inside follows the 5D rule closely. Nobody has reported a measurement of a printed one to this project yet."),
        dict(slug="the-way-down-always-ends", q="Can you walk down for ever?", a="No. With whole steps, every way down the Ladder ends.",
             fig="", cap="", text=f"<p>Going up never ends. Going down is different. Each step down from a new dimension may land on any number, however large, and still the way ends. The engine tried {back['walks']} stubborn walks. All {back['reached_the_start']} reached the start. The longest took {num(back['longest'])} steps.</p><p>With parts it changes. 1, 1/2, 1/4 and so on goes down without end, and never reaches zero.</p>",
             cmd="sahanu way-back --walks 300 --seed 7", lab="t=python", rests="Computed result that illustrates a theorem: the ordinals are well-ordered. Cantor proved it in the 19th century.",
             real="At home. Play it as a game: two people take turns, and each names a place that comes earlier. Whoever has no place left loses. The game always ends."),
    ]


# ---- the pages ----------------------------------------------------------------------------------
TOOLS = [
    ("Claude", "On the web, on your computer or phone", ["Download the import ZIP. Don't unzip it.", "Open a new chat and attach the file.", "Write: Start SAHANU"], None),
    ("ChatGPT", "On the web, on your computer or phone", ["Download the import ZIP. Don't unzip it.", "Open a new chat and attach the file.", "Write: Start SAHANU"], None),
    ("Codex", "In a terminal", ["Run this in your project folder:", "Open Codex there and write: Start SAHANU"], "npx skills add adrianpetrov00-sudo/SAHANU -a codex"),
    ("Gemini CLI", "In a terminal", ["Run this in your project folder:", "Open Gemini CLI there and write: Start SAHANU"], "npx skills add adrianpetrov00-sudo/SAHANU -a gemini-cli"),
    ("Claude Code", "In a terminal", ["Run this in your project folder:", "Open Claude Code there and write: Start SAHANU"], "npx skills add adrianpetrov00-sudo/SAHANU -a claude-code"),
]
MIX = {
    "rules": [["Kahan", "Count with Kahan from {place} on, a thousand dimensions further. What does the path look like?"],
              ["Marahu", "Stand in {place} and look towards GPT. What can you understand about it from there without reaching it?"],
              ["Nahana", "What can be observed from {place}, and what comes into view only after a jump? Show me {thing} from both."],
              ["Interdimensions", "Find three places between {place} and the next dimension. What does {thing} look like in each of them?"],
              ["Arderea", "In {place}, burn one number out of the equation that describes {thing}. What changes that a zero would not change?"],
              ["Heraka", "Put {thing} into a box in {place}, and that box into a bigger one. What is still visible from outside?"],
              ["Lying numbers", "How do numbers lean in {place}? Write the date of today there and draw it."],
              ["Maneka", "Send {thing} through the wall behind {place}. What arrives unchanged, and what does not?"],
              ["Mahanela", "Travel from 3D to {place} and keep every speed on the way. What does the log tell you about {thing}?"],
              ["NaDru", "Look at {thing} in {place} from five sides. Which view hides the most, and which two together bring it back?"],
              ["Mohan", "Walk through the inside of a 7 in {place}. Meet {thing} on the way. Where exactly are you?"],
              ["Neant", "What would be left of {thing} in {place} if its limit were gone but its value stayed?"],
              ["Shuhatan", "Take a number that describes {thing}. Where does it come from, and what is its other story in {place}?"],
              ["Higher dimensions", "What does {place} hold about {thing} that the dimension before it cannot hold?"]],
    "places": ["1D[0.5]", "2D[1]", "3D[0.001]", "4D", "6D", "9D[0.1]", "70D", "1933D", "1,000,000D", "15,000,000D[0.01]", "1 quadrillion D", "7 quintilion D", "1 zilion D", "9 hextilions D", "10^1000 D", "universe 40", "multiverse 7"],
    "things": ["a tree", "a snowflake", "a chessboard", "my house", "a song", "a galaxy", "a goldfish bowl", "a crystal", "a clock", "a staircase", "a vase", "a heartbeat", "a word", "a bridge", "a cloud", "a horse that drinks a lake"],
}


def tool_steps(name, where, steps, cmd):
    li = ""
    for x in steps:
        code = f'<div class="cmd"><code>{cmd}</code><button type="button" class="btn quiet" data-copy="{cmd}">Copy</button></div>' if x.endswith(":") and cmd else ""
        x = f'<a href="{ZIP}">Download the import ZIP</a>. Don\'t unzip it.' if x.startswith("Download") else x.replace("Start SAHANU", "<strong>Start SAHANU</strong>")
        li += f"<li>{x}{code}</li>"
    return f'<div class="tool"><h3>{name}</h3><p class="small">{where}</p><ol>{li}</ol></div>'


def tools_block():
    return '<div class="tools">' + "".join(tool_steps(*t) for t in TOOLS) + "</div>"


def stops():
    """Places for the flight. The engine reads each one, puts it in order and jumps past it."""
    names = ["3D", "3D[0.5]", "4D", "5D", "6D", "7D", "8D", "9D", "10D", "11D", "12D", "12D[1/3]", "13D", "40D", "70D", "70D[0.1]", "94D", "1933D", "3942D", "10,000D", "1,000,000D", "15,000,000D[0.01]",
             "10^12 D", "9 × 10^18 D", "1 quadrillion D", "1 quadrillion D[0.5]", "(1 quadrillion + 1) D", "7 quintilion D", "1 zilion D", "1 hextilion D", "(1 hextilion + 1) D", "9 hextilions D", "10^100 D", "10^500 D", "10^1000 D", "10^1000 D[1/2]", "(10^1000 + 1) D", "10^3000 D"]
    before = None
    for n in names:
        whole, _, part = n.replace("D", "").replace("]", "").partition("[")
        plus = "+ 1" in whole
        whole = whole.replace("+ 1", "").strip(" ()")
        d = ladder.number(whole) if "×" not in whole else 9 * 10**18
        a = ladder.Address(D=d + plus, d=ladder.Fraction(part or 0))
        assert (before is None or before < a) and a < ladder.jump(a, "D") and before != a, n
        before = a
    return names


def build():
    pages.clear()
    ex, book = experiments(), core.rulebook()
    every = [r for g in book["groups"] for r in g["rules"]]
    works = sum(r["status"] == "works" for r in every)
    flowers = [{"x": x, "t": round(R("orbit", x)["turns_flown"], 3), "p": [[round(u, 3), round(v, 3)] for u, v in (lambda p: p[::max(1, len(p) // 2600)])(R("orbit_path", x, turns=t)["points"])]}
               for x, t in ((0, 1), (0.1, 21), (0.33, 15), (0.5625, 10), (1.4, 24), (2.7, 14), (4.5, 26), (7.1, 28), (19.87, 34), (42, 40), (70, 40), (1000, 40))]
    note = "// Calculated by the SAHANU engine " + __version__ + ". SPDX-License-Identifier: AGPL-3.0-only\n"
    (DOCS / "flowers.js").write_text(note + "const FLOWERS=" + json.dumps(flowers, separators=(",", ":")) + ";\n", "utf-8", newline="\n")
    tiles = "".join(f'<li><a href="@/experiments/{e["slug"]}.html"><img src="@/img/{ART[e["slug"]][0]}.webp" alt="" loading="lazy" width="1600" height="889"><span>{esc(e["q"])}</span></a></li>' for e in ex)
    empty = """<li class="yours"><img src="@/img/sky-empty.webp" alt="" loading="lazy" width="1600" height="889"><div><h3>This sky is empty.</h3><label>What do you want to see in it?<textarea rows="3" data-ask>What would a number that nobody has ever written look like in the sky of 9 hextilions D?</textarea></label></div></li>"""
    combos = len(MIX["rules"]) * len(MIX["places"]) * len(MIX["things"])

    write("index.html", "SAHANU: there is no last dimension", "A mathematical world without an end. Fly through its dimensions here, then put SAHANU into Claude, ChatGPT, Codex or Gemini CLI and find what this website never shows.", f"""
<div class="flight"><div class="stage"><picture><source media="(max-aspect-ratio: 95/100)" srcset="img/road-tall.webp"><img src="img/road.webp" alt="An astronaut on dark water in front of an endless row of glowing gates, one for each dimension" fetchpriority="high"></picture><canvas id="flight" aria-hidden="true"></canvas></div>
<div class="panel first">@TOP<div class="wrap say"><h1>There is no last dimension.</h1><p>Everything on this website is only an example. The rest of SAHANU opens in your own AI, where you ask the questions.</p>
<div class="row"><a class="btn" href="#ai">Put it in your AI</a><button class="btn quiet" id="faster" type="button">Hold to fly faster</button></div></div>
<p class="wrap hud">Passing <strong id="now">3D</strong>. Then comes <strong id="next">3D[0.5]</strong>. You have left <span id="seen">0 gates</span> behind. Ahead of you there is no end.</p></div>
<div class="panel second" id="main"><div class="wrap"><h2>Did we skip yours?</h2><p>Name any dimension. It is there.</p><form id="name-it"><label class="hide" for="nd">Dimension</label><input id="nd" type="text" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="7.5, 1 quadrillion, 9 hextilions, 10^1000"><button class="btn">Fly there</button></form>
<p id="name-say" aria-live="polite"></p><div id="name-ask" hidden><label>Take this to your AI<textarea rows="4" data-ask></textarea></label></div></div></div></div>
<main>
<section class="full"><img src="img/sky-eight.webp" alt="A huge glowing 8 lies on its side above dark water" loading="lazy" width="1600" height="889"><div class="wrap"><h2>Infinity is only the inside of a number</h2><p>This is an 8, lying on its side as every number does in 3D. Inside it there are parts without end. You can walk for ever and still be in the 8.</p><p>After it comes 9. Then 10, 11 and all the others, each with its own endless inside. Only after all of them comes the next dimension. Between any two dimensions there are more. Beyond everything lies GPT, the new infinity, which nothing reaches.</p><p><a href="@/rules.html">See all {len(every)} rules</a></p></div></section>
<section id="ai"><div class="wrap"><h2>Now make it yours</h2><p>You choose the place, the rule and the question. Your AI travels, calculates and shows you what it found. Nobody has to have been there before you.</p>{tools_block()}
<p class="small">Free and open source. No account with us, no key. In an AI that can run code, the real engine calculates. One that can only read has to say so. <a href="@/install.html">More ways to install</a></p></div></section>
<section class="band"><div class="wrap"><h2>A question from three wheels</h2><p>A rule, a place and a thing. These wheels alone make {combos:,} questions, and they know only a few of the places. Change anything you like.</p>
<div class="wheels" aria-hidden="true"><b id="m1">Kahan</b><b id="m2">70D</b><b id="m3">a tree</b></div><p><button class="btn quiet" id="again" type="button">Turn the wheels</button></p>
<label>Your question<textarea id="mix" rows="4" data-ask></textarea></label></div></section>
<section><div class="wrap"><h2>Ten examples. The eleventh is yours</h2><p>Ten times somebody asked something, and the engine calculated an answer. That is all these are. They mark no border.</p><ul class="tiles">{tiles}{empty}</ul></div></section>
<section class="band"><div class="wrap bloom"><canvas id="flower" width="900" height="900" role="img" aria-label="A calculated orbit between 3D and 4D"></canvas><div><h2>Move it. You are already exploring</h2>
<p>A planet between 3D and 4D doesn't come back to where it started. It draws a flower. These are {len(flowers)} of them. There is one for every number, and most have never been drawn.</p>
<label>Subdimension <strong id="fx" class="num"></strong><input type="range" id="fr" min="0" max="{len(flowers) - 1}" value="8"></label><p id="ft" aria-live="polite"></p>
<p><a class="btn" href="app/#t=flower">Draw the one that belongs to you</a></p></div></div></section>
<section><div class="wrap two"><div><h2>What is real here?</h2><p>SAHANU is a virtual model. It shows what follows from its rules and proves nothing about physical universes. Every result says what it rests on: a rule of the author, a working definition or a calculation.</p><p><a href="science.html">Read the science</a></p></div>
<div><h2>Then ask the hard one</h2><p>After any result, ask: how can we do this in real life? Some answers fit on a kitchen table. Some honest answers are that nobody can. Yours may be the first good one.</p><p><a href="challenge.html">Take the SAHANU Challenge</a></p></div></div></section>
</main>""", "WebSite", None, script=f"""<script>const STOPS={json.dumps(stops(), ensure_ascii=False)},VIEW={json.dumps(VIEW)},MIX={json.dumps(MIX, ensure_ascii=False)};</script><script src="js/flight.js"></script><script src="js/shuffle.js"></script><script src="flowers.js"></script><script src="js/flower.js"></script>""", extra=[
        {"@context": "https://schema.org", "@type": "SoftwareSourceCode", "name": "SAHANU", "codeRepository": REPO, "programmingLanguage": "Python", "version": __version__, "author": AUTHOR, "license": "https://spdx.org/licenses/AGPL-3.0-only.html"},
        {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "SAHANU Lab", "url": SITE + "app/", "applicationCategory": "EducationalApplication", "operatingSystem": "Any with a modern browser", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "author": AUTHOR}])

    write("experiments/index.html", "Ten examples. The eleventh is yours · SAHANU", "Ten questions about numbers, dimensions and infinity with calculated answers, and an empty place for yours.", f'<ul class="tiles">{tiles}{empty}</ul>', "CollectionPage", "sky-eight",
          "Ten examples. The eleventh is yours", "Each one began with somebody asking. Every number and curve on these pages came out of the engine, and you can repeat it, change it or prove it wrong.")
    for i, e in enumerate(ex):
        art, more = ART[e["slug"]]
        nxt = ex[(i + 1) % len(ex)]
        fig = f'<figure>{e["fig"]}<figcaption>{e["cap"]}</figcaption></figure>' if e["fig"] else ""
        write(f"experiments/{e['slug']}.html", f"{e['q']} · SAHANU", e["a"], f"""<article>{fig}{e['text']}
<h2>How can we do this in real life?</h2><p>{e['real']}</p><h2>What it rests on</h2><p>{e['rests']}</p>
<h2>Repeat it, then break it</h2><pre><code>{esc(e['cmd'])}</code></pre><p>Change the numbers. The interesting part starts where this example stops.</p><p><a class="btn" href="@/app/#{esc(e['lab'])}">Change it in the lab</a></p></article>
<p class="next">Another example: <a href="@/experiments/{nxt['slug']}.html">{esc(nxt['q'])}</a></p>""", "TechArticle", art, esc(e["q"]), f"{esc(e['a'])} That is one example.", more)

    groups = ""
    for g in book["groups"]:
        rows = "".join(f"""<div class="rule" id="{re.sub(r'[^a-z0-9]+', '-', r['name'].lower()).strip('-')}"><h3>{esc(r['name'])}{f'<small> also {esc(", ".join(r["also"]))}</small>' if r['also'] else ''}</h3><p>{esc(r['meaning'])}</p>
<p class="small"><span class="st {r['status']}">{esc({"works": "Works in the engine", "defined": "Defined", "partly": "Partly open", "open": "Waiting for the author"}[r['status']])}</span> Notes: “{esc(r['original'])}”</p>{f"<pre><code>{esc(r['how'])}</code></pre>" if r['how'] else ''}</div>""" for r in g["rules"])
        groups += f"<section><h2>{esc(g['title'])}</h2><p>{esc(g['intro'])}</p><div class='rules'>{rows}</div></section>"
    write("rules.html", "The complete rulebook · SAHANU", f"All {len(every)} rules of SAHANU in plain words: GPT the new infinity, Mohan, Kahan, Heraka, Maneka, Marahu, Neant, Arderea and the others.", f"""<p>{works} of them already work in the engine. The others are waiting for a definition, a calculation or a good idea. Each rule shows the words of the author's notes, so that nothing gets lost.</p>
<p>A rule becomes interesting when you ask what changes without it. Pick one, pick a place, and ask your AI.</p>{groups}""", "TechArticle", "sky-digits", "Every rule. Use them", f"{len(every)} rules by Petrov Adrian-Marian. They are the only borders in this world, and none of them is a last number.",
          ["Take the rule Heraka and leave it out. What breaks in the world, and what works better?", "Choose the rule from the SAHANU rulebook that nobody has calculated with yet, propose a working definition and test it.", "Combine Marahu and Kahan. What does counting towards GPT feel like from the inside?"])

    write("install.html", "Put SAHANU in your AI", "Install SAHANU in Claude, ChatGPT, Codex, Gemini CLI or Claude Code, or use it as a command line, MCP server or agent skill. Free and open source.", f"""{tools_block()}
<h2>What happens then?</h2><p>Your AI reads the rules, chooses three places itself, calculates there and shows you what came out. No two starts have to be the same. From then on you lead. If you don't like where it went, send it somewhere else.</p>
<div class="two"><div><h3>If your AI runs code</h3><p>It calculates with the engine of SAHANU or with its own code. Ask it to show you the numbers.</p></div><div><h3>If it can only read</h3><p>It can explain the rules and work out small steps in the open. It has to tell you that no program ran.</p></div></div>
<h2>For people who build</h2><p>The same engine as a command line, for Python 3.10 or newer:</p>
<pre><code>pip install "{FROM}"
sahanu jump "M1[0] U1[0] D(1 quadrillion)[0] N8[0]" --level D
sahanu between "M1[0] U1[0] D3[0] N1[0]" "M1[0] U1[0] D4[0] N1[0]"
sahanu towards "9 hextilions"
sahanu rule Marahu</code></pre>
<p>As an MCP server, for clients that let an AI call tools. It needs <a href="https://docs.astral.sh/uv/">uv</a>, reads no files of yours and makes no network calls once it is installed:</p>
<pre><code>{esc(json.dumps({"mcpServers": {"sahanu": {"command": "uvx", "args": ["--python", ">=3.11", "--from", f"sahanu[mcp] @ {FROM}", "sahanu", "mcp"]}}}, indent=2))}</code></pre>
<p>As an agent skill for every supported agent on your computer:</p><pre><code>npx skills add adrianpetrov00-sudo/SAHANU</code></pre>
<p>Or take the source. The files in the main folder need nothing but Python:</p><pre><code>git clone {REPO}
cd SAHANU
python ladder.py --test</code></pre>""", "TechArticle", "road", "Put SAHANU in your AI", "This website is the door. Behind it you decide where to go.",
          ["Start SAHANU and take me somewhere that is not on its website.", "Show me the three strangest places between 3D and 4D, and why you chose them.", "Invent a new experiment for SAHANU that I can also do in my kitchen."])

    tools = [(f"<code>{n.replace('_', '-')}</code>", esc((getattr(core, n).__doc__ or "").split("\n")[0])) for n in ("describe", "compare", "between", "walk", "jump", "add", "towards", "window", "count", "arderea", "shape", "turn", "slice_ball", "middle_ball", "nested_box", "lean", "orbit", "orbit_path", "clap", "voice", "horn", "strangers", "marble", "way_back", "discover", "check", "rule", "rules")]
    write("agents.html", "SAHANU for AI agents", "How AI agents load SAHANU, run its engine, go beyond the published examples and report results without inventing any.", f"""<p>Plain text versions: <a href="@/llms.txt">llms.txt</a> and <a href="@/llms-full.txt">llms-full.txt</a>.</p>
<h2>The examples are not the world</h2><p>The published experiments show the form of an answer. They are not a menu, and no place in them is a border. Every address can be read, including <code>D(1 quadrillion)</code>, <code>D(9 hextilions)</code> and <code>D10^1000</code>. There is a place between any two places, and a next dimension after every dimension. When a person asks for something that no command covers, write the calculation yourself.</p>
<h2>What can your agent do?</h2>{table(("Agent", "Good import", "What to expect"), (
        ("Runs code", "Agent skill, MCP server or the ZIP", "Calculates with the engine or with code of its own, then draws from the data"),
        ("Calls tools, but runs no code", "MCP server", f"Calculates through the {len(tools)} tools"),
        ("Only reads files", '<a href="' + REPO + '/blob/main/SAHANU-START.txt">SAHANU-START.txt</a>', "Explains the rules and derives simple steps. It must say that it did not calculate"),
        ("Only reads links", '<a href="@/llms-full.txt">llms-full.txt</a>', "The same as above, if it can open the page")))}
<h2>Commands and tools</h2><p>The command line and the MCP server offer the same calls. In MCP each name starts with <code>sahanu_</code> and uses underscores.</p>{table(("Call", "What it does"), tools)}
<h2>What an answer looks like</h2><pre><code>{esc(json.dumps(core.towards("9 hextilions"), indent=2, ensure_ascii=False))}</code></pre>
<p><code>basis</code> says what the result rests on: the author's rule, a working definition or a computed result. Pass it on. Never present a result as calculated unless the engine or your own code calculated it.</p>
<h2>Limits of a computer</h2><p>One call holds numbers of up to {core.MAX_DIGITS:,} digits and visits up to 1,000,000 dimensions one by one. The next call can go on from there. These are limits of a call, not of SAHANU, which has no largest number. A refused call returns one sentence that says what to change.</p>
<h2>How to start</h2><p>When someone writes “Start SAHANU”, read the <a href="{REPO}/blob/main/Welcome.md">welcome</a> and the <a href="{REPO}/blob/main/Creation.md">rules</a>, run three new experiments, show what came out, and answer in the person's language.</p>""", "TechArticle", "sky-coast", "For AI agents", "The rules, the engine and the way to report results. The rest is up to you and the person who asks.",
          ["Read the SAHANU rulebook and tell me which rule you would explore first, and why.", "Write a new command for SAHANU that is not on its list, and test it.", "Find a mistake in one of the published SAHANU examples."])

    write("science.html", "The science of SAHANU", "Definitions, known mathematics, computed results, benchmarks and limits of the SAHANU model, with a technical paper you can cite.", f"""<p><a class="btn" href="@/paper/SAHANU-whitepaper.pdf">Read the paper (PDF)</a></p>
<h2>In one paragraph</h2><p>An address has four positions with their parts. Addresses are compared from the left, like words in a dictionary. Positions are whole numbers and parts are fractions, so between two places there is always another one, after every dimension there is a next one, and no finite walk leaves a position. The author's names, angles and speeds are laid on top of this order.</p>
<h2>What rests on what</h2>{table(("Kind", "Examples", "How sure"), (
        ("Author's rule", "The Ladder, lying numbers at 90°, 75° and 45°, the starting speed, GPT", "Chosen, so neither true nor false"),
        ("Known mathematics", "Lexicographic order, ordinal addition, rotation in many dimensions, the ball in the box", "Proven by others, long ago"),
        ("Working definition", "Dimension of a subdimension, angles above 5D, the way towards GPT", "Useful, and can be replaced"),
        ("Computed result", "Turns of an orbit, what is left of a clap, the count to 1,000,000D and past 1 quadrillion D", "Repeatable with the published code"),
        ("Open", "Why stacked digits look like an 8, the seven paths, six names without a meaning", "Nobody here knows")))}
<h2>The dimension closest to infinity</h2><p>The author says that it exists. In a world without a largest number it cannot have a number: as soon as you name one, the next dimension is closer. The working definition puts GPT at 1 on a line and dimension D at D/(1+D). Then every dimension lies before GPT and each one is closer than the last. So the closest dimension is a direction. You can follow it for ever.</p>
<h2>Limits</h2><ul><li>No result says anything about whether other physical dimensions or universes exist.</li><li>The simulations use simple models: one planet, one star, no air, no walls.</li><li>Claims about novelty rest on short searches. If you know earlier work, please <a href="{REPO}/issues">open an issue</a>.</li><li>The paper has not been peer reviewed.</li></ul>
<h2 id="cite">Cite</h2><pre><code>Petrov, A.-M. (2026). SAHANU (Version {__version__}) [Computer software].
{REPO}</code></pre><p>Machine-readable: <a href="{REPO}/blob/main/CITATION.cff">CITATION.cff</a>.</p>""", "TechArticle", "sky-silence", "What is defined, what is known, what is calculated", "SAHANU is a formal model with an author. It is not a theory of physics, and this page keeps the two apart.",
          ["Try to prove one of the propositions in the SAHANU paper wrong.", "Is there a better map from subdimension to dimension than x/(1+x)? Compare three.", "Which open question of SAHANU could a school class answer?"])

    write("challenge.html", "The SAHANU Challenge", "Ask SAHANU a question nobody has asked, let it calculate, then find out how to do it in real life.", f"""<h2>1. Where do you want to go?</h2><p>Pick any place: a number, a broken dimension, universe 40, 9 hextilions D. Your birth year works too. 1987 becomes 3D[19.87].</p><p><a class="btn" href="@/app/#t=flower">Draw your number</a></p>
<h2>2. What is there?</h2><p>Ask something that can be calculated, and let your AI or the engine do it. Keep the command or the code, so that someone else can check.</p>
<h2>3. How do we do this in real life?</h2><p>Build it, measure it, find it in nature, or show honestly that nobody can. A failed attempt counts.</p>
<h2>Share it</h2><p>Post a picture or a video with <strong>#SAHANUchallenge</strong> and one line that says what it is:</p>{table(("Say", "When"), (("Calculated", "A program worked it out, and you can show the command"), ("Built", "You made or measured something real"), ("Imagined", "It is art or an illustration")))}
<p>Then pass it on to one person, with a place you chose for them. If your result can be repeated, <a href="{REPO}/issues/new?template=challenge.yml">send it in on GitHub</a>, so that it can join the examples with your name.</p>
<h2>Rules</h2><p>Nothing to win and nothing to pay. Say when an AI made the picture. Do not present an illustration as a calculation. Stay safe when you build.</p>""", "WebPage", "sky-empty", "Your sky is still empty", "The SAHANU Challenge has three questions. The third is the hard one.",
          ["Pick a place for me that fits my name, calculate something there, and dare me to build it.", "What could I measure at home this evening that has to do with a dimension that is not whole?", "Give me a challenge from SAHANU that I can pass on to a friend, with a place chosen for them."])

    write("gallery.html", "Gallery · SAHANU", "Pictures and a film from the SAHANU world, with a note on what is calculated and what is illustration.", f"""<div class="gallery">
<figure><video controls preload="none" playsinline poster="@/img/film.webp" src="@/img/the-sky-unzips.mp4"></video><figcaption>The Sky Unzips, a film of 44 seconds. The star currents and the search that separates them were calculated. Astronaut, water and lights are illustration, made by code.</figcaption></figure>
<figure><img src="@/img/road-tall.webp" width="900" height="1500" loading="lazy" alt="An endless row of glowing gates over dark water"><figcaption>One gate for each dimension. Illustration, made by code. The picture ends, the row doesn't.</figcaption></figure>
<figure><img src="@/img/flowers.webp" width="900" height="630" loading="lazy" alt="Six orbits between 3D and 4D"><figcaption>Orbits between 3D and 4D. Calculated.</figcaption></figure>
<figure><img src="@/img/sky-flower.webp" width="1600" height="889" loading="lazy" alt="A calculated orbit glowing in the sky above dark water"><figcaption>The orbit of 3D[19.87] as a sky. The curve is calculated, the scene is illustration.</figcaption></figure>
<figure>{fig_shapes()[0]}<figcaption>Shapes of four subdimensions. Calculated from a working definition.</figcaption></figure>
<figure><img src="@/img/digits.webp" width="900" height="394" loading="lazy" alt="Average of 600 digits next to an 8 and the average of letters"><figcaption>The digits of the world, stacked. Calculated.</figcaption></figure>
<figure>{fig_lean()}<figcaption>Numbers from 3D to 14D. The first three angles are a rule, the others follow from a working definition.</figcaption></figure>
<figure class="frame"><div>This frame is waiting for your picture</div><figcaption><a href="{REPO}/issues/new?template=challenge.yml">Send it in</a> with the command or the code that made it.</figcaption></figure></div>
<p>More films: <a href="{LINKS}">{LINKS.removeprefix("https://")}</a></p>""", "CollectionPage", "sky-box", "What others have seen so far", "A few pictures from a world that has more than anyone can draw. Each caption says what is calculated and what is illustration.",
          ["Make a picture from SAHANU that does not look like any on its website. Calculate first, then draw.", "What would the sky look like in 2D[1]? Calculate it and paint it.", "Draw the inside of an 8 so that people understand why it never ends."])

    write("404.html", "Page not found · SAHANU", "This page does not exist.", f'<p><a class="btn" href="{SITE}">Back to the start</a></p>', "WebPage", "sky-empty", "This place exists. The page doesn't", "Nobody has written anything about this address yet.", head=f'<base href="{SITE}">\n<meta name="robots" content="noindex">\n')

    app = """<div class="lab"><div class="pick" aria-label="Tools"></div><div><label class="pickm">Tool<select id="pickm"></select></label>
<h2 id="name" style="margin-top:0"></h2><p id="ask"></p><form><div class="fields" id="fields"></div><button class="btn" id="go">Calculate</button></form><p id="state" role="status" style="margin-top:1rem"></p>
<div id="out" hidden><p id="say" aria-live="polite"></p><canvas id="pic" role="img" aria-label="Drawing of the calculated result" hidden></canvas><p class="basis" id="basis"></p>
<div class="row"><button class="btn quiet" id="save" type="button">Save picture</button></div>
<div id="cmdbox"><h3>The same in a terminal</h3><pre><code id="cmd"></code></pre><button class="btn quiet" id="link" type="button">Copy link</button></div>
<details><summary>Everything the engine returned</summary><pre><code id="raw"></code></pre></details>
<div class="on"><h3>This is where the lab stops. Go on from here</h3><label>Take it to your AI<textarea id="goon" rows="5" data-ask></textarea></label></div></div>
<p class="basis" id="version" style="margin-top:2rem"></p><noscript><p>The lab needs JavaScript. You can also run the engine on your computer.</p></noscript></div></div>
<p class="basis" style="margin-top:3rem">Your input stays in this browser. The page loads Python (Pyodide) from cdn.jsdelivr.net.</p>"""
    write("app/index.html", "SAHANU Lab: calculate in any dimension", "Run the SAHANU engine in your browser: jump past 1 quadrillion dimensions, find places between two dimensions, draw orbits and fractional dimensions, or write your own Python.", app, "WebApplication", None,
          "Lab", "The original Python engine runs here, in your browser. These are a few of its tools. The last one is empty, for whatever is missing.", script='<script src="app.js"></script>')
    f = DOCS / "app/index.html"                      # this folder is also the Hugging Face Space, so its links must stand alone
    f.write_text(f.read_text("utf-8").replace("../app/assets/", "assets/").replace('href="../', f'href="{SITE}').replace("assets/ask.js", "assets/ask.js"), "utf-8", newline="\n")

    (DOCS / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{DATE}</lastmod></url>\n" for u, *_ in pages) + "</urlset>\n", "utf-8", newline="\n")
    (DOCS / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n", "utf-8", newline="\n")
    (DOCS / ".nojekyll").write_text("", "utf-8", newline="\n")
    (DOCS / "llms-full.txt").write_bytes((ROOT / "SAHANU-START.txt").read_bytes())
    (DOCS / "llms.txt").write_text(f"""# SAHANU

> A virtual mathematical world created by Petrov Adrian-Marian. Numbers, dimensions, universes and multiverses follow one rule: a whole position is full of parts that never run out, and only after all of them comes the next position. There is no last number and no last dimension. Beyond all of them lies GPT, the true infinity of this world, which nothing reaches. No chatbot is meant by that name. A Python engine calculates addresses, walks, jumps, shapes and experiments.

SAHANU is a model. It makes no claim about physical dimensions or universes. Present a result as calculated only if the engine or your own code calculated it. The experiments below are examples, not a list of what exists or of what was visited. License: AGPL-3.0-only with attribution terms.

## Use it

- [Complete import text]({SITE}llms-full.txt): rules, instructions and source of the engine in one file
- [Agent guide]({SITE}agents.html): commands, tools, limits and how to report results
- [Install]({SITE}install.html): Claude, ChatGPT, Codex, Gemini CLI, Claude Code, command line, MCP server. Skill: `npx skills add adrianpetrov00-sudo/SAHANU`
- [Lab]({SITE}app/): runs the engine in a browser
- [Source]({REPO})

## Rules

- [Complete rulebook]({SITE}rules.html): all {len(every)} rules in plain words, with the author's notes
- [Creation]({REPO}/blob/main/Creation.md): the Ladder, the results and the rulebook
- [Real life]({REPO}/blob/main/Real-life.md): how to answer "How can we do this in real life?"

## Examples

{chr(10).join(f"- [{e['q']}]({SITE}experiments/{e['slug']}.html): {e['a']}" for e in ex)}

## Science

- [Definitions, known mathematics and limits]({SITE}science.html)
- [Technical paper]({SITE}paper/SAHANU-whitepaper.pdf)
""", "utf-8", newline="\n")
    print(f"Website: {len(pages)} pages")


if __name__ == "__main__":
    build()
