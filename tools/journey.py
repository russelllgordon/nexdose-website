"""Russ's weight loss graph for the About page.

Data lives in data/russ-journey.csv (pounds lost, never actual body weight).
The About page sentence ("almost 60 pounds ... as of December 2026") is built from the
same file, so adding a row updates the graph and the sentence together.
"""
import csv, math, os, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "..", "data", "russ-journey.csv")

SHOW_GRAPH = True      # False hides the graph section on the About page.
SHOW_FAT_LEAN = False  # True adds fat lost and lean lost lines (needs those CSV columns).
PLACEHOLDER = False    # True stamps "Sample data" on the chart (for layout tests).

SERIES = [("lost", "Total lost", "c1"), ("fat_lost", "Fat lost", "c2"), ("lean_lost", "Lean lost", "c3")]


def load():
    with open(CSV) as f:
        rows = list(csv.DictReader(l for l in f if l.strip() and not l.startswith("#")))
    out = []
    for r in rows:
        d = datetime.date.fromisoformat(r["date"].strip())
        vals = {k: float(r[k]) for k, _, _ in SERIES if r.get(k, "").strip()}
        out.append((d, vals))
    return sorted(out)


def headline(rows=None):
    """('almost 60 pounds', 'December 2026') from the latest row."""
    rows = rows or load()
    d, v = rows[-1]
    lost = v["lost"]
    up = math.ceil(lost / 5) * 5
    text = f"almost {up} pounds" if 0 < up - lost <= 3 else f"{round(lost)} pounds"
    return text, d.strftime("%B %Y")


def svg(rows):
    keys = [k for k, _, _ in SERIES if (k == "lost" or SHOW_FAT_LEAN) and any(k in v for _, v in rows)]
    W, H, L, R, T, B = 720, 340, 56, (100 if len(keys) == 1 else 175), 52, 40
    d0, d1 = rows[0][0], rows[-1][0]
    span = max((d1 - d0).days, 1)
    top = max(v.get(k, 0) for _, v in rows for k in keys)
    bot = min(v.get(k, 0) for _, v in rows for k in keys)
    ymax = max(10, math.ceil(top / 10) * 10)
    ymin = min(0, math.floor(bot / 10) * 10)
    x = lambda d: L + (W - L - R) * (d - d0).days / span
    y = lambda n: T + (H - T - B) * (ymax - n) / (ymax - ymin)
    g = []
    step = 10 if ymax - ymin <= 80 else 20
    for n in range(ymin, ymax + 1, step):
        g.append(f'<line class="grid" x1="{L}" x2="{W-R}" y1="{y(n):.1f}" y2="{y(n):.1f}"/>'
                 f'<text class="ax" x="{L-8}" y="{y(n)+4:.1f}" text-anchor="end">{n}</text>')
    # month ticks: first and last, plus every 3rd month between
    m, seen = d0.replace(day=1), 0
    while m <= d1:
        if seen % 3 == 0:
            g.append(f'<text class="ax" x="{x(max(m, d0)):.1f}" y="{H-12}" text-anchor="{'start' if seen == 0 else 'middle'}">{m.strftime("%b ’%y" if m.month == 1 or seen == 0 else "%b")}</text>')
        seen += 1
        m = (m.replace(day=28) + datetime.timedelta(days=4)).replace(day=1)
    g.append(f'<text class="ax" x="6" y="{T-24}">lb lost</text>')
    labels = []
    for k, name, cls in SERIES:
        if k not in keys:
            continue
        pts = [(x(d), y(v[k]), d, v[k]) for d, v in rows if k in v]
        path = " ".join(f'{"M" if i == 0 else "L"}{px:.1f},{py:.1f}' for i, (px, py, _, _) in enumerate(pts))
        g.append(f'<path class="ln {cls}" d="{path}"/>')
        for i, (px, py, d, n) in enumerate(pts):
            r = 4 if len(pts) <= 20 or i == len(pts) - 1 else 0  # many weigh-ins: line only, dot on the latest
            g.append(f'<circle class="dot {cls}" cx="{px:.1f}" cy="{py:.1f}" r="{r}"/>'
                     f'<circle class="hit" cx="{px:.1f}" cy="{py:.1f}" r="12"><title>{d.strftime("%b %-d, %Y")}: {name.lower()} {n:g} lb</title></circle>')
        px, py, _, n = pts[-1]
        labels.append([py, f'<text class="lbl" x="{px+10:.1f}" y="{{y}}">{f'<tspan class="sw {cls}">&#9679;</tspan> {name.split()[0]} ' if len(keys) > 1 else ''}<tspan class="v">{n:g} lb</tspan></text>'])
    labels.sort()
    last = -99
    for item in labels:  # nudge end labels apart so they never overlap
        item[0] = max(item[0] + 4, last + 18)
        last = item[0]
        g.append(item[1].replace("{y}", f"{item[0]:.1f}"))
    if PLACEHOLDER:
        g.append(f'<text class="stamp" x="{(L+W-R)/2:.0f}" y="{(T+H-B)/2:.0f}" text-anchor="middle">SAMPLE DATA</text>')
    desc = f"Line chart of pounds lost from {d0:%B %Y} to {d1:%B %Y}, reaching {rows[-1][1]['lost']:g} pounds."
    return (f'<svg class="journey-chart" viewBox="0 0 {W} {H}" role="img" aria-label="{desc}">'
            + "".join(g) + "</svg>"), keys


def section():
    """HTML for the About page, or '' when SHOW_GRAPH is False."""
    if not SHOW_GRAPH:
        return ""
    rows = load()
    chart, keys = svg(rows)
    names = [(k, n) for k, n, _ in SERIES if k in keys]
    head = "".join(f"<th>{n} (lb)</th>" for _, n in names)
    body = "".join(f"<tr><td>{d:%b %-d, %Y}</td>" + "".join(f"<td>{v[k]:g}</td>" if k in v else "<td>&ndash;</td>" for k, _ in names) + "</tr>" for d, v in rows)
    text, asof = headline(rows)
    return f'''
<h2 id="my-log">My own log</h2>
<p>Pounds lost since my first weigh-in in {rows[0][0]:%B %Y}, updated as I go. This is my personal experience, not a typical result or a promise.</p>
<figure class="journey">
{chart}
<figcaption>Russ's own log, {text} as of {asof}. Everyone's body and plan are different.</figcaption>
<details><summary>See the numbers</summary><table class="compare"><thead><tr><th>Date</th>{head}</tr></thead><tbody>{body}</tbody></table></details>
</figure>
'''
