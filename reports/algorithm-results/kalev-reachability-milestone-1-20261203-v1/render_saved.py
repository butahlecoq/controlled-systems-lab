#!/usr/bin/env python3
"""Render the Kalev reachability milestone report from its saved CSV records."""

from __future__ import annotations

import argparse
import csv
import html
import math
from collections.abc import Sequence
from pathlib import Path

REPORT_ID = "kalev-reachability-milestone-1-20261203-v1"
ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
FIGURES = ROOT / "figures"

COLORS = ["#1f6feb", "#d29922", "#2da44e", "#bf3989", "#8250df"]


def read_csv(name: str) -> list[dict[str, str]]:
    with (DATA / name).open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def table(headers: Sequence[str], rows: Sequence[Sequence[str]], caption: str) -> str:
    head = "".join(f"<th>{esc(item)}</th>" for item in headers)
    body = "".join(
        "<tr>" + "".join(f"<td>{esc(cell)}</td>" for cell in row) + "</tr>" for row in rows
    )
    return (
        f"<table><caption>{esc(caption)}</caption><thead><tr>{head}</tr></thead>"
        f"<tbody>{body}</tbody></table>"
    )


def scale(value: float, low: float, high: float, start: float, end: float) -> float:
    if high == low:
        return (start + end) / 2
    return start + (value - low) * (end - start) / (high - low)


def polyline(points: list[tuple[float, float]], color: str) -> str:
    text = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polyline points="{text}" fill="none" stroke="{color}" stroke-width="2.5"/>'


def dot(x: float, y: float, color: str, title: str) -> str:
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="{color}"><title>{esc(title)}</title></circle>'


def speedup_svg(stages: list[dict[str, str]]) -> bytes:
    width, height = 900, 480
    left, right, top, bottom = 90, 30, 50, 70
    xs = [int(row["points"]) for row in stages if row["kalev_speedup_vs_sequential"]]
    ys = [
        float(row["kalev_speedup_vs_sequential"])
        for row in stages
        if row["kalev_speedup_vs_sequential"]
    ]
    logx = [math.log10(max(1, x)) for x in xs]
    logy = [math.log10(max(0.1, y)) for y in ys]
    xmin, xmax = min(logx), max(logx)
    ymin, ymax = min(logy), max(logy)
    ymin = min(ymin, 0.0)
    ymax = max(ymax, math.log10(2500))
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        f'<text x="{width / 2}" y="26" text-anchor="middle" font-family="system-ui,sans-serif" font-size="18" font-weight="600">Kalev vs sequential Shorikov on published finite-vertex reachability clouds</text>',
    ]
    for decade in range(math.ceil(ymin), math.floor(ymax) + 1):
        y = scale(decade, ymin, ymax, height - bottom, top)
        parts.append(
            f'<line x1="{left}" y1="{y:.1f}" x2="{width - right}" y2="{y:.1f}" stroke="#d0d7de" stroke-width="1"/>'
        )
        parts.append(
            f'<text x="{left - 10}" y="{y + 4:.1f}" text-anchor="end" font-family="system-ui,sans-serif" font-size="12">{10**decade:g}x</text>'
        )
    for value in range(math.ceil(xmin), math.floor(xmax) + 1):
        x = scale(value, xmin, xmax, left, width - right)
        parts.append(
            f'<line x1="{x:.1f}" y1="{top}" x2="{x:.1f}" y2="{height - bottom}" stroke="#d0d7de" stroke-width="1"/>'
        )
        parts.append(
            f'<text x="{x:.1f}" y="{height - bottom + 22}" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12">{10**value:,}</text>'
        )
    parts.append(
        f'<text x="{width / 2}" y="{height - 18}" text-anchor="middle" font-family="system-ui,sans-serif" font-size="13">generated candidate points (log scale)</text>'
    )
    parts.append(
        f'<text x="22" y="{height / 2}" transform="rotate(-90 22 {height / 2})" text-anchor="middle" font-family="system-ui,sans-serif" font-size="13">speedup (log scale)</text>'
    )
    groups: dict[str, list[dict[str, str]]] = {}
    for row in stages:
        if row["kalev_speedup_vs_sequential"]:
            groups.setdefault(row["dataset"], []).append(row)
    for index, (name, rows) in enumerate(sorted(groups.items())):
        color = COLORS[index % len(COLORS)]
        points = [
            (
                scale(math.log10(int(row["points"])), xmin, xmax, left, width - right),
                scale(
                    math.log10(float(row["kalev_speedup_vs_sequential"])),
                    ymin,
                    ymax,
                    height - bottom,
                    top,
                ),
            )
            for row in sorted(rows, key=lambda item: int(item["points"]))
        ]
        parts.append(polyline(points, color))
        for (x, y), row in zip(
            points, sorted(rows, key=lambda item: int(item["points"])), strict=False
        ):
            parts.append(
                dot(
                    x,
                    y,
                    color,
                    f"{name} stage {row['stage']}: {row['kalev_speedup_vs_sequential']}x",
                )
            )
        legend_y = top + 10 + index * 20
        parts.append(
            f'<rect x="{width - right - 190}" y="{legend_y - 9}" width="12" height="12" fill="{color}"/>'
        )
        parts.append(
            f'<text x="{width - right - 172}" y="{legend_y + 1}" font-family="system-ui,sans-serif" font-size="12">{esc(name)}</text>'
        )
    parts.append("</svg>")
    return "".join(parts).encode()


def highdim_svg(rows: list[dict[str, str]], limit: list[dict[str, str]]) -> bytes:
    width, height = 900, 420
    left, right, top, bottom = 90, 30, 50, 80
    dims = [8, 9, 12, 16]
    series = {"sequential": "#1f6feb", "Bulaev": "#d29922", "Kalev": "#2da44e"}
    values: dict[int, dict[str, float]] = {dim: {} for dim in dims}
    for row in rows:
        values[int(row["dimension"])]["sequential"] = float(row["sequential_ms"])
        values[int(row["dimension"])]["Bulaev"] = float(row["bulaev_ms"])
        values[int(row["dimension"])]["Kalev"] = float(row["kalev_ms"])
    # 16-D: incomplete Kalev attempt at 10M pivots, marked but not treated as a completed time
    values[16]["Kalev"] = float(
        next(
            item["ms"]
            for item in limit
            if item["method"] == "kalev" and item["pivot_limit"] == "10000000"
        )
    )
    all_values = [v for per_dim in values.values() for v in per_dim.values() if v > 0]
    ymin, ymax = math.log10(min(all_values)), math.log10(max(all_values))
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        f'<text x="{width / 2}" y="26" text-anchor="middle" font-family="system-ui,sans-serif" font-size="18" font-weight="600">Reducer time on published high-dimensional projection witnesses</text>',
    ]
    for decade in range(math.ceil(ymin), math.floor(ymax) + 1):
        y = scale(decade, ymin, ymax, height - bottom, top)
        parts.append(
            f'<line x1="{left}" y1="{y:.1f}" x2="{width - right}" y2="{y:.1f}" stroke="#d0d7de"/>'
        )
        parts.append(
            f'<text x="{left - 10}" y="{y + 4:.1f}" text-anchor="end" font-family="system-ui,sans-serif" font-size="12">{10**decade:g} ms</text>'
        )
    group_width = (width - left - right) / len(dims)
    bar_width = group_width / 4.2
    for index, dim in enumerate(dims):
        base_x = left + index * group_width + group_width / 2
        for offset, (name, color) in enumerate(series.items()):
            value = values[dim].get(name)
            if not value:
                continue
            x = base_x + (offset - 1) * bar_width * 1.15 - bar_width / 2
            y = scale(math.log10(value), ymin, ymax, height - bottom, top)
            opacity = "0.55" if dim == 16 else "1"
            parts.append(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_width:.1f}" height="{height - bottom - y:.1f}" fill="{color}" opacity="{opacity}"><title>{name} {dim}D: {value:.0f} ms</title></rect>'
            )
        label = f"{dim}D"
        if dim == 16:
            label += " (Kalev incomplete)"
        parts.append(
            f'<text x="{base_x:.1f}" y="{height - bottom + 22}" text-anchor="middle" font-family="system-ui,sans-serif" font-size="13">{label}</text>'
        )
    parts.append(
        f'<text x="22" y="{height / 2}" transform="rotate(-90 22 {height / 2})" text-anchor="middle" font-family="system-ui,sans-serif" font-size="13">elapsed time (log scale)</text>'
    )
    for index, (name, color) in enumerate(series.items()):
        lx = left + index * 150
        parts.append(f'<rect x="{lx}" y="{height - 34}" width="12" height="12" fill="{color}"/>')
        parts.append(
            f'<text x="{lx + 18}" y="{height - 24}" font-family="system-ui,sans-serif" font-size="12">{name}</text>'
        )
    parts.append("</svg>")
    return "".join(parts).encode()


def buryatia_svg(rows: list[dict[str, str]]) -> bytes:
    width, height = 900, 360
    left, right, top, bottom = 120, 40, 40, 60
    values = [(row["method"], float(row["affine_sum_ms_median"])) for row in rows]
    vmax = max(value for _, value in values)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        f'<text x="{width / 2}" y="24" text-anchor="middle" font-family="system-ui,sans-serif" font-size="18" font-weight="600">Buryatia 4D end-to-end affine-sum time by reducer</text>',
    ]
    bar_height = (height - top - bottom) / len(values)
    for index, (name, value) in enumerate(values):
        y = top + index * bar_height + 6
        bar = (value / vmax) * (width - left - right)
        color = COLORS[index % len(COLORS)]
        parts.append(
            f'<rect x="{left}" y="{y:.1f}" width="{bar:.1f}" height="{bar_height - 12:.1f}" fill="{color}"><title>{name}: {value:.0f} ms</title></rect>'
        )
        parts.append(
            f'<text x="{left - 10}" y="{y + (bar_height - 12) / 2 + 4:.1f}" text-anchor="end" font-family="system-ui,sans-serif" font-size="12">{esc(name)}</text>'
        )
        parts.append(
            f'<text x="{left + bar + 8:.1f}" y="{y + (bar_height - 12) / 2 + 4:.1f}" font-family="system-ui,sans-serif" font-size="12">{value:.0f} ms</text>'
        )
    parts.append("</svg>")
    return "".join(parts).encode()


def render() -> dict[str, bytes]:
    systems = read_csv("systems.csv")
    stages = read_csv("finite-v-stages.csv")
    terminal = read_csv("finite-v-terminal-quality.csv")
    buryatia = read_csv("buryatia-end-to-end.csv")
    four = read_csv("four-state-corners.csv")
    highdim = read_csv("highdim-witnesses.csv")
    limit = read_csv("highdim-16d-limit.csv")

    figures = {
        "finite-v-speedup.svg": speedup_svg(stages),
        "highdim-time.svg": highdim_svg(highdim, limit),
        "buryatia-time.svg": buryatia_svg(buryatia),
    }

    system_rows = [
        [
            row["system"],
            row["state_dimension"],
            row["control_dimension"],
            row["horizon"],
            row["representation"],
            row["measurement_status"],
        ]
        for row in systems
    ]
    stage_rows = [
        [
            row["dataset"],
            row["stage"],
            row["points"],
            row["retained_vertices"],
            row["sequential_ms"],
            row["kalev_ms"],
            row["kalev_speedup_vs_sequential"],
            row["note"],
        ]
        for row in stages
    ]
    terminal_rows = [
        [
            row["dataset"],
            row["stage"],
            row["points"],
            row["sequential_vertices"],
            row["kalev_vertices"],
            row["kalev_matches_sequential"],
            row["max_support_difference"],
            row["note"],
        ]
        for row in terminal
    ]
    buryatia_rows = [
        [
            row["method"],
            row["affine_sum_ms_median"],
            row["terminal_vertices"],
            row["speedup_vs_sequential"],
        ]
        for row in buryatia
    ]
    four_rows = [
        [
            row["stage"],
            row["points"],
            row["kalev_vertices"],
            row["kalev_ms"],
            row["bulaev_ms"],
            row["sequential_status"],
            row["max_support_difference_vs_generator"],
        ]
        for row in four
    ]
    highdim_rows = [
        [
            row["dataset"],
            row["dimension"],
            row["points"],
            row["retained_vertices"],
            row["sequential_ms"],
            row["kalev_ms"],
            row["max_support_difference"],
        ]
        for row in highdim
    ]
    limit_rows = [[row["method"], row["pivot_limit"], row["ms"], row["status"]] for row in limit]

    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Milestone 1: Kalev reduction on published reachability systems</title>
<style>
body{{font-family:system-ui,-apple-system,Segoe UI,sans-serif;line-height:1.55;color:#1f2328;background:#f6f8fa;margin:0}}
main{{max-width:1180px;margin:0 auto;padding:2rem 1.25rem 4rem}}
header{{background:#0b3d2e;color:#fff;padding:1.6rem 1.25rem;border-radius:10px}}
header .eyebrow{{text-transform:uppercase;letter-spacing:.12em;font-size:.78rem;opacity:.8;margin:0 0 .4rem}}
header h1{{margin:0;font-size:2rem;line-height:1.15}}
header p{{margin:.7rem 0 0;max-width:90ch}}
.milestone{{display:inline-block;background:#2da44e;color:#fff;padding:.25rem .6rem;border-radius:999px;font-weight:700;font-size:.8rem;letter-spacing:.05em}}
section{{background:#fff;border:1px solid #d0d7de;border-radius:10px;padding:1.2rem 1.4rem;margin-top:1.2rem}}
h2{{margin:.1rem 0 .7rem;font-size:1.35rem}} h3{{margin:1.2rem 0 .5rem;font-size:1.08rem}}
p{{max-width:95ch}}
table{{border-collapse:collapse;width:100%;margin:.6rem 0 1rem;font-size:.9rem}}
caption{{text-align:left;font-weight:600;padding:.3rem 0;color:#57606a}}
th,td{{border:1px solid #d0d7de;padding:.35rem .5rem;text-align:left;vertical-align:top}}
th{{background:#f6f8fa}} td:not(:first-child){{font-variant-numeric:tabular-nums}}
figure{{margin:1rem 0}} img{{max-width:100%;height:auto;border:1px solid #d0d7de;border-radius:6px;background:#fff}}
code{{background:#f6f8fa;border:1px solid #d0d7de;border-radius:4px;padding:.05rem .3rem;font-size:.88em}}
.limits{{border-left:4px solid #d29922;background:#fff8c5;padding:.8rem 1rem;border-radius:4px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:.8rem;margin:1rem 0}}
.metric{{border:1px solid #d0d7de;border-radius:8px;padding:.8rem}}
.metric b{{display:block;font-size:1.5rem;color:#0b3d2e}}
</style>
</head>
<body><main>
<header>
<p class="eyebrow">CSL algorithm reports</p>
<span class="milestone">Milestone 1</span>
<h1>Kalev hull reduction on the published reachability systems</h1>
<p>First major milestone on the Kalev path: every published finite-vertex reachability system in this repository that can be exercised at scale preserves its convex hull under the approximate legacy Kalev reducer, while reducer time falls by up to three orders of magnitude. The highest-dimensional published systems are generator-based; their projection witnesses are measured separately, and the 16-state case remains beyond the current reducer budget.</p>
</header>

<section>
<h2>Milestone result</h2>
<div class="grid">
<div class="metric"><b>180x–2,199x</b>Kalev vs sequential Shorikov at the largest 3D stages</div>
<div class="metric"><b>3.5x</b>end-to-end Buryatia 4D speedup vs sequential</div>
<div class="metric"><b>756 vs 16,384</b>Buryatia 4D vertices: Kalev vs the unreduced LP fallback</div>
<div class="metric"><b>0.0</b>terminal support difference on every finite-vertex system</div>
</div>
<p>The measured finite-vertex systems are the two 3-state Slide 33 variants, the two 3-state Slide 50 variants, the Buryatia 4-D recurrence, and the 4-D archival 2017 corner-cloud derivation. All are published in this repository. The 2-D systems are intentionally excluded as less informative for this reducer.</p>
</section>

<section>
<h2>Published system inventory</h2>
<p>The repository publishes both finite-vertex clouds and generator-set (zonotope) recurrences. Kalev is a finite-point reducer, so it applies only to the finite-vertex rows; the generator rows are handled by support propagation in their published reports.</p>
{table(["System", "States", "Controls", "Horizon", "Representation", "Status"], system_rows, "Published systems considered in this milestone")}
</section>

<section>
<h2>Buryatia 4-D end-to-end</h2>
<p>Seven literal affine updates, two controls, four control corners per update, and up to 16,384 generated candidates. The certified LP reducer returns <code>incomplete</code> on this workload and the affine-sum pipeline conservatively keeps all candidates; Kalev returns the 756-point hull. All five methods reproduce the same terminal volume, 40808.165575.</p>
{table(["Reducer", "Affine-sum ms", "Terminal vertices", "Speedup vs sequential"], buryatia_rows, "Buryatia 4-D medians of three runs")}
<figure><img src="buryatia-time.svg" alt="Buryatia 4-D affine-sum time by reducer"></figure>
</section>

<section>
<h2>Finite-vertex published systems</h2>
<p>Stage-level medians of three runs. The retained-vertex count is the sequential result; Kalev matched it on every stage. Bulaev is budget-sensitive on one stage and retained extra points there.</p>
<table>
<thead><tr><th>Dataset</th><th>Stage</th><th>Points</th><th>Retained</th><th>Sequential ms</th><th>Kalev ms</th><th>Speedup</th><th>Note</th></tr></thead>
<tbody>
{"".join(f"<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td><td>{esc(d)}</td><td>{esc(e)}</td><td>{esc(f)}</td><td>{esc(g)}</td><td>{esc(h)}</td></tr>" for a, b, c, d, e, f, g, h in stage_rows)}
</tbody></table>
<figure><img src="finite-v-speedup.svg" alt="Kalev speedup versus generated point count"></figure>
{table(["Dataset", "Stage", "Points", "Sequential vertices", "Kalev vertices", "Kalev matches sequential", "Support difference", "Note"], terminal_rows, "Terminal hull-quality checks")}
<p>The Slide 50 literal-six case is the largest finite-vertex cloud in the repository suite: 32,768 generated points reduce to 212 vertices. Sequential Shorikov takes about 133 s; Kalev takes 60.5 ms, a 2,199x reduction. Slide 33 literal-eight is the only terminal case where Bulaev retains extra points (14 vs 12); Kalev matches the sequential 12 exactly.</p>
</section>

<section>
<h2>Four-state archival corner cloud</h2>
<p>The published four-state 2017 case is a generator recurrence. To exercise the reducer, the saved generator records are expanded to their exact corner cloud: 65,536 candidates at stage 12 and 524,288 at stage 15. Kalev reproduces the generator support function to 2.7e-15 and 1.8e-15 respectively over 2,000 random directions.</p>
{table(["Stage", "Points", "Kalev vertices", "Kalev ms", "Bulaev ms", "Sequential status", "Support difference"], four_rows, "Four-state corner-cloud reduction")}
<p>At stage 12, sequential Shorikov exceeded a 600 s budget; at stage 15 it was not run because the dense tableau capacity and runtime budget are exceeded. Kalev is 6.5x faster than Bulaev at stage 12 and 4.6x at stage 15.</p>
</section>

<section>
<h2>Highest-dimensional published systems</h2>
<p>The 8-, 9-, 12- and 16-state published reports propagate generator sets and publish finite projection-witness points. These points are not the full reachable set; they are the repository's saved boundary witnesses. The table measures the reducer on those witnesses and checks that the retained subset preserves the witness support function.</p>
{table(["Dataset", "States", "Points", "Retained", "Sequential ms", "Kalev ms", "Support difference"], highdim_rows, "High-dimensional projection-witness proxies")}
<figure><img src="highdim-time.svg" alt="Reducer time versus state dimension"></figure>
<h3>16-state limit</h3>
<p>The 16-state flexible-pitch case is the highest-dimensional published system. Its exact corner cloud has 57 independent generators and cannot be enumerated. On the 778 saved 16-D projection witnesses, both Bulaev and Kalev exhaust the default 100,000-pivot budget; Kalev exhausts a 10,000,000-pivot budget after 113.6 s. The 16-state case is therefore recorded as an open limit, not as a completed reduction.</p>
{table(["Reducer", "Pivot limit", "Elapsed ms", "Status"], limit_rows, "16-state witness attempt")}
</section>

<section class="limits">
<h2>Evidence limits</h2>
<p>Kalev is an approximate legacy reducer and emits no exact deletion certificates. The finite-vertex quality checks compare the retained coordinate sets and support functions against the sequential Shorikov baseline; they are empirical checks on the saved clouds, not a proof that the implementation is exact on every input. The Buryatia end-to-end run deliberately enables the uncertified-reduction admission path; the default pipeline remains certificate-validating and unchanged. The four-state and high-dimensional rows are derived from published generator or projection records rather than from a new nonlinear reachability run. Timings are single-host descriptive observations, not a scalability or universal speedup claim. The 2-D published systems are excluded by scope.</p>
</section>

<section>
<h2>Reproduction</h2>
<p>Build the experiment source with <code>-DCSL_BUILD_BURYATIA_REPORT=ON -DCSL_ENABLE_HIGHS=ON -DCSL_ENABLE_QHULL=ON</code>. Run the Buryatia driver with <code>CSL_HULL_REDUCER=lp|legacy-sequential|legacy-goranov|legacy-bulaev|legacy-kalev</code>. The finite-vertex and high-dimensional tables use <code>input/reduce_csv.cpp</code> over the saved repository CSVs. Raw measurement records, the experiment source snapshot, and the exact commands are retained in <code>input/</code> and <code>source/</code>.</p>
<p><a href="{REPORT_ID}.zip">Download the offline ZIP</a> · <a href="manifest.json">Manifest</a> · <a href="SHA256SUMS">SHA256SUMS</a></p>
</section>
</main></body></html>
"""
    return {"index.html": page.encode(), **figures}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    rendered = render()
    if args.check:
        for name, content in rendered.items():
            path = ROOT / name
            if not path.is_file() or path.read_bytes() != content:
                raise SystemExit("saved report differs: " + name)
        return 0
    for name, content in rendered.items():
        path = ROOT / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
