"""Draws the pictures of the README from the benchmark reports: `python3 -I tools/pictures.py`.

Each picture comes in light and dark, and for wide and narrow screens. Bars grow in real time, once.
"""
import pathlib
import re
from html import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "pictures"
RACE = [
    ("Gradient boosting", "ensemble/GradientBoostingClassifier"),
    ("Random forest", "ensemble/RandomForestRegressor"),
    ("Mean shift", "cluster/MeanShift"),
    ("t-SNE", "manifold/TSNE"),
]
COLOURS = {
    "light": {"text": "#1f2328", "quiet": "#59636e", "track": "#eff2f5", "ours": "#cf222e", "theirs": "#afb8c1"},
    "dark": {"text": "#f0f6fc", "quiet": "#9198a1", "track": "#151b23", "ours": "#ff5a52", "theirs": "#59636e"},
}
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"


def seconds(report, who):
    text = (ROOT / "docs" / "benchmarks" / f"{report}.md").read_text()
    return float(re.search(rf"^\| {who} \| \d+ \| ([\d.e+-]+) ", text, re.M)[1]) / 1000


def spoken(value):
    return f"{value:.1f} s" if value >= 1 else f"{value * 1000:.0f} ms"


def gain(value):
    return f"{value:.0f}×" if value >= 10 else f"{value:.1f}×"


def race(theme, width):
    c = COLOURS[theme]
    times = [(name, seconds(report, "sanguine"), seconds(report, "sklearn")) for name, report in RACE]
    longest = max(theirs for _, _, theirs in times)
    room = width - 90
    y, parts, rules = 24, [], []
    for i, (name, ours, theirs) in enumerate(times):
        parts.append(f'<text x="0" y="{y}" class="name">{escape(name)}</text>')
        parts.append(f'<text x="{width}" y="{y}" class="gain" text-anchor="end">{gain(theirs / ours)} faster</text>')
        for who, value, top in (("ours", ours, y + 12), ("theirs", theirs, y + 34)):
            long = max(room * value / longest, 3)
            parts.append(f'<rect x="0" y="{top}" width="{room}" height="16" rx="3" fill="{c["track"]}"/>')
            parts.append(f'<rect x="0" y="{top}" width="{long:.1f}" height="16" rx="3" fill="{c[who]}" class="b{i}{who}"/>')
            parts.append(f'<text x="{width}" y="{top + 13}" class="time {who}" text-anchor="end">{spoken(value)}</text>')
            rules.append(f".b{i}{who}{{animation:grow {value:.3f}s linear both}}")
        y += 82
    y -= 8
    parts.append(f'<rect x="0" y="{y - 11}" width="12" height="12" rx="3" fill="{c["ours"]}"/><text x="18" y="{y}" class="key">sanguine</text>')
    parts.append(f'<rect x="96" y="{y - 11}" width="12" height="12" rx="3" fill="{c["theirs"]}"/><text x="114" y="{y}" class="key">scikit-learn 1.10</text>')
    said = "; ".join(f"{n}: sanguine {spoken(a)}, scikit-learn {spoken(b)}" for n, a, b in times)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {y + 10}" role="img" aria-label="{escape(said)}">\n'
        f"<style>text{{font-family:{FONT};fill:{c['text']}}}.name{{font-size:17px;font-weight:600}}.gain{{font-size:17px;font-weight:700;fill:{c['ours']}}}"
        f".time{{font-size:14px;font-variant-numeric:tabular-nums}}.theirs{{fill:{c['quiet']}}}.key{{font-size:13px;fill:{c['quiet']}}}"
        f"@keyframes grow{{from{{width:0}}}}{''.join(rules)}@media(prefers-reduced-motion:reduce){{rect{{animation:none!important}}}}</style>\n"
        + "\n".join(parts) + "\n</svg>\n"
    )


OUT.mkdir(parents=True, exist_ok=True)
for theme in COLOURS:
    for name, width in (("", 800), ("-phone", 400)):
        (OUT / f"race-{theme}{name}.svg").write_text(race(theme, width))
