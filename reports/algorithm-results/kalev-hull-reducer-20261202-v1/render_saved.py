#!/usr/bin/env python3
"""Render the saved Kalev hull-reducer benchmark report from its CSV records."""

from __future__ import annotations

import argparse
import csv
import html
import statistics
from collections.abc import Sequence
from pathlib import Path
from typing import Any

REPORT_ID = "kalev-hull-reducer-20261202-v1"
SOURCE_COMMIT = "9afd7ac5cc5c1c44d0d73eeff9fcf81b5df98e2b"
SOURCE_BRANCH = "perf/verified-predicates-and-membership"
FAMILIES = (
    "simplex",
    "cube",
    "crosspolytope",
    "sphere",
    "affine-slice",
    "ill-conditioned-simplex",
)


def load(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def number(value: str | float, digits: int = 3) -> str:
    return f"{float(value):.{digits}f}"


def integer(value: str | int) -> str:
    return f"{int(value):,}"


def median(values) -> float:
    return statistics.median(float(value) for value in values)


def escaped(value: object) -> str:
    return html.escape(str(value), quote=True)


def table(caption: str, headers: Sequence[str], rows: Sequence[Sequence[str]]) -> str:
    head = "".join(f"<th>{escaped(item)}</th>" for item in headers)
    body = "".join("<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>" for row in rows)
    return (
        f"<table><caption>{escaped(caption)}</caption>"
        f"<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>"
    )


def final_aggregate(summary: list[dict[str, str]], algorithm: str) -> dict[str, Any]:
    rows = [row for row in summary if row["algorithm"] == algorithm]
    return {
        "runs": len(rows),
        "minimal": sum(int(row["minimal"]) for row in rows),
        "lost": sum(int(row["missing_extremes"]) for row in rows),
        "extra": sum(int(row["extra_retained"]) for row in rows),
        "duplicates": sum(int(row["duplicate_retained"]) for row in rows),
        "median_ms": median(row["median_ms"] for row in rows),
        "calls": sum(int(row["legacy_simplex_calls"]) for row in rows),
        "pivots": sum(int(row["legacy_pivots"]) for row in rows),
        "batch": sum(int(row["legacy_batch_removals"]) for row in rows),
    }


def paired_speedup(summary: list[dict[str, str]]) -> dict[str, Any]:
    by_dataset: dict[str, dict[str, float]] = {}
    for row in summary:
        by_dataset.setdefault(row["dataset"], {})[row["algorithm"]] = float(row["median_ms"])
    ratios = [
        values["legacy-shorikov"] / values["legacy-kalev"]
        for values in by_dataset.values()
        if values.get("legacy-kalev") and values.get("legacy-shorikov")
    ]
    return {
        "count": len(ratios),
        "median": median(ratios),
        "minimum": min(ratios),
        "maximum": max(ratios),
        "faster": sum(ratio > 1.0 for ratio in ratios),
    }


def native_aggregate(summary: list[dict[str, str]]) -> dict[str, dict[str, Any]]:
    algorithms: list[str] = []
    for row in summary:
        if row["algorithm"] not in algorithms:
            algorithms.append(row["algorithm"])
    result: dict[str, dict[str, Any]] = {}
    for algorithm in algorithms:
        rows = [row for row in summary if row["algorithm"] == algorithm]
        result[algorithm] = {
            "finished": sum(row["status"] in {"completed", "complete"} for row in rows),
            "minimal": sum(int(row["minimal"]) for row in rows),
            "median_ms": median(row["median_ms"] for row in rows),
            "retained": sum(int(row["retained"]) for row in rows) / len(rows),
            "extra": sum(int(row["extra_retained"]) for row in rows) / len(rows),
            "duplicates": sum(int(row["duplicate_retained"]) for row in rows) / len(rows),
            "certificates": "na"
            if algorithm in {"btulshor", "legacy-shorikov", "legacy-goranov", "legacy-bulaev"}
            else "valid",
        }
    return result


def stable_timings(
    native_stable: list[dict[str, str]], legacy_stable: list[dict[str, str]]
) -> dict[str, float]:
    timings = {}
    for row in native_stable + legacy_stable:
        timings.setdefault(row["algorithm"], []).append(float(row["median_ms"]))
    return {algorithm: median(values) for algorithm, values in timings.items()}


def work_totals(summary: list[dict[str, str]]) -> dict[str, dict[str, int]]:
    result: dict[str, dict[str, int]] = {}
    for row in summary:
        item = result.setdefault(
            row["algorithm"],
            {
                "highs": 0,
                "phase_one": 0,
                "btulshor": 0,
                "legacy_calls": 0,
                "legacy_pivots": 0,
                "legacy_batch": 0,
            },
        )
        item["highs"] += int(row["highs_simplex_iterations"])
        item["phase_one"] += int(row["phase_one_pivots"])
        item["btulshor"] += int(row["btulshor_pivots"])
        item["legacy_calls"] += int(row["legacy_simplex_calls"])
        item["legacy_pivots"] += int(row["legacy_pivots"])
        item["legacy_batch"] += int(row["legacy_batch_removals"])
    return result


def family_counts(summary: list[dict[str, str]]) -> dict[str, dict[str, int]]:
    result: dict[str, dict[str, int]] = {}
    for row in summary:
        item = result.setdefault(row["algorithm"], {family: 0 for family in FAMILIES})
        item[row["family"]] += int(row["minimal"])
    return result


def epsilon_aggregate(summary: list[dict[str, str]]) -> dict[str, Any]:
    statuses: dict[str, int] = {}
    for row in summary:
        statuses[row["status"]] = statuses.get(row["status"], 0) + 1
    bulaev = [row for row in summary if row["algorithm"] == "legacy-bulaev"]
    return {
        "runs": len(summary),
        "statuses": statuses,
        "removals": sum(int(row["epsilon_removals"]) for row in summary),
        "lp_calls": sum(int(row["epsilon_lp_calls"]) for row in summary),
        "fallback": sum(int(row["epsilon_fallback_calls"]) for row in summary),
        "uncertain": sum(int(row["epsilon_uncertain"]) for row in summary),
        "minimal": sum(int(row["minimal"]) for row in summary),
        "lost": sum(int(row["missing_extremes"]) for row in summary),
        "extra": sum(int(row["extra_retained"]) for row in summary),
        "duplicates": sum(int(row["duplicate_retained"]) for row in summary),
        "bulaev_used": sum(int(row["epsilon_finish_used"]) for row in bulaev),
        "bulaev_removals": sum(int(row["epsilon_removals"]) for row in bulaev),
        "bulaev_lp_calls": sum(int(row["epsilon_lp_calls"]) for row in bulaev),
        "bulaev_uncertain": sum(int(row["epsilon_uncertain"]) for row in bulaev),
        "bulaev_fallback": sum(int(row["epsilon_fallback_calls"]) for row in bulaev),
        "bulaev_statuses": {
            status: sum(row["status"] == status for row in bulaev)
            for status in sorted({row["status"] for row in bulaev})
        },
    }


def example_svg() -> bytes:
    points = [
        (1, 1, "Interior"),
        (2, 2, "Bulaev leftover"),
        (0, 1.5, "Interior"),
        (1, 0.5, "Interior"),
        (3, 1, "Kalev vertex"),
        (1, 3, "Kalev vertex"),
        (-1, 0, "Kalev vertex"),
    ]
    width, height = 720, 560
    left, right, top, bottom = 72, 36, 56, 72
    xmin, xmax = -1.6, 3.6
    ymin, ymax = -0.8, 3.6

    def sx(x: float) -> float:
        return left + (x - xmin) / (xmax - xmin) * (width - left - right)

    def sy(y: float) -> float:
        return height - bottom - (y - ymin) / (ymax - ymin) * (height - top - bottom)

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" '
        'aria-label="Seven-point Bulaev and Kalev regression example">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        '<g stroke="#d7dde5" stroke-width="1">',
    ]
    for tick in range(-1, 4):
        parts.append(
            f'<line x1="{sx(tick):.1f}" y1="{sy(ymin):.1f}" x2="{sx(tick):.1f}" y2="{sy(ymax):.1f}"/>'
        )
    for tick in range(0, 4):
        parts.append(
            f'<line x1="{sx(xmin):.1f}" y1="{sy(tick):.1f}" x2="{sx(xmax):.1f}" y2="{sy(tick):.1f}"/>'
        )
    parts.append("</g>")
    parts.extend(
        [
            f'<line x1="{sx(xmin):.1f}" y1="{sy(0):.1f}" x2="{sx(xmax):.1f}" y2="{sy(0):.1f}" stroke="#52606d" stroke-width="1.4"/>',
            f'<line x1="{sx(0):.1f}" y1="{sy(ymin):.1f}" x2="{sx(0):.1f}" y2="{sy(ymax):.1f}" stroke="#52606d" stroke-width="1.4"/>',
        ]
    )
    triangle = [(3, 1), (1, 3), (-1, 0), (3, 1)]
    points_attr = " ".join(f"{sx(x):.1f},{sy(y):.1f}" for x, y in triangle)
    parts.append(
        f'<polygon points="{points_attr}" fill="#3274a1" fill-opacity="0.10" '
        'stroke="#3274a1" stroke-width="2"/>'
    )
    for index, (x, y, role) in enumerate(points):
        if role == "Kalev vertex":
            color, radius = "#3274a1", 7
        elif role == "Bulaev leftover":
            color, radius = "#c53535", 7
        else:
            color, radius = "#2d9c66", 5
        parts.append(
            f'<circle cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="{radius}" fill="{color}" '
            'stroke="#ffffff" stroke-width="1.5"/>'
        )
        parts.append(
            f'<text x="{sx(x) + 9:.1f}" y="{sy(y) - 9:.1f}" font-family="DejaVu Sans, sans-serif" '
            f'font-size="12" fill="#17212b">P{index} ({x:g}, {y:g})</text>'
        )
    for tick in range(-1, 4):
        parts.append(
            f'<text x="{sx(tick):.1f}" y="{height - bottom + 22}" text-anchor="middle" '
            f'font-family="DejaVu Sans, sans-serif" font-size="11" fill="#52606d">{tick}</text>'
        )
    for tick in range(0, 4):
        parts.append(
            f'<text x="{left - 12}" y="{sy(tick) + 4:.1f}" text-anchor="end" '
            f'font-family="DejaVu Sans, sans-serif" font-size="11" fill="#52606d">{tick}</text>'
        )
    parts.append(
        f'<text x="{left + (width - left - right) / 2:.1f}" y="{height - 18}" text-anchor="middle" '
        'font-family="DejaVu Sans, sans-serif" font-size="13" fill="#17212b">Coordinate 1</text>'
    )
    parts.append(
        f'<text x="20" y="{top + (height - top - bottom) / 2:.1f}" text-anchor="middle" '
        'transform="rotate(-90 20 '
        f'{top + (height - top - bottom) / 2:.1f})" '
        'font-family="DejaVu Sans, sans-serif" font-size="13" fill="#17212b">Coordinate 2</text>'
    )
    legend = [
        ("#3274a1", "Kalev vertices: P4, P5, P6"),
        ("#c53535", "P1 (2,2), retained by native Bulaev"),
        ("#2d9c66", "Interior points"),
    ]
    for row, (color, label) in enumerate(legend):
        y = top + 4 + row * 22
        parts.append(f'<circle cx="{width - right - 230}" cy="{y}" r="6" fill="{color}"/>')
        parts.append(
            f'<text x="{width - right - 216}" y="{y + 4}" font-family="DejaVu Sans, sans-serif" '
            f'font-size="12" fill="#17212b">{escaped(label)}</text>'
        )
    parts.append("</svg>")
    return ("\n".join(parts) + "\n").encode("utf-8")


def timing_svg(final: dict[str, dict[str, Any]]) -> bytes:
    order = ["legacy-bulaev", "legacy-kalev", "legacy-shorikov", "legacy-goranov"]
    colors = {
        "legacy-bulaev": "#d47720",
        "legacy-kalev": "#3274a1",
        "legacy-shorikov": "#52606d",
        "legacy-goranov": "#2d9c66",
    }
    width, height = 760, 300
    left, right, top, bottom = 180, 40, 34, 52
    values = {name: float(final[name]["median_ms"]) for name in order}
    low, high = 0.3, 8.0

    def lx(value: float) -> float:
        import math

        fraction = (math.log10(value) - math.log10(low)) / (math.log10(high) - math.log10(low))
        return left + fraction * (width - left - right)

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" '
        'aria-label="Median per-dataset time for the four named legacy methods">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
    ]
    for value in (0.3, 0.5, 1, 2, 5, 8):
        x = lx(value)
        parts.append(
            f'<line x1="{x:.1f}" y1="{top}" x2="{x:.1f}" y2="{height - bottom}" '
            'stroke="#e3e8ef" stroke-width="1"/>'
        )
        parts.append(
            f'<text x="{x:.1f}" y="{height - bottom + 20}" text-anchor="middle" '
            f'font-family="DejaVu Sans, sans-serif" font-size="11" fill="#52606d">{value:g}</text>'
        )
    for row, name in enumerate(order):
        y = top + 16 + row * 46
        value = values[name]
        x = lx(value)
        parts.append(
            f'<rect x="{left}" y="{y - 12}" width="{max(x - left, 1):.1f}" height="24" '
            f'fill="{colors[name]}" fill-opacity="0.85" rx="3"/>'
        )
        parts.append(
            f'<text x="{left - 12}" y="{y + 5}" text-anchor="end" '
            f'font-family="DejaVu Sans, sans-serif" font-size="12" fill="#17212b">{escaped(name)}</text>'
        )
        parts.append(
            f'<text x="{x + 8:.1f}" y="{y + 5}" font-family="DejaVu Sans, sans-serif" '
            f'font-size="12" fill="#17212b">{value:.3f} ms</text>'
        )
    parts.append(
        f'<text x="{left + (width - left - right) / 2:.1f}" y="{height - 14}" text-anchor="middle" '
        'font-family="DejaVu Sans, sans-serif" font-size="12" fill="#17212b">'
        "Median per-dataset time, ms (logarithmic axis)</text>"
    )
    parts.append("</svg>")
    return ("\n".join(parts) + "\n").encode("utf-8")


def render(bundle: Path) -> dict[str, bytes]:
    final = load(bundle / "summary.csv")
    native = load(bundle / "native" / "summary.csv")
    epsilon = load(bundle / "epsilon" / "summary.csv")
    stable_native = load(bundle / "stable-native" / "summary.csv")
    stable_legacy = load(bundle / "stable-legacy" / "summary.csv")

    final_stats = {
        algorithm: final_aggregate(final, algorithm)
        for algorithm in (
            "legacy-bulaev",
            "legacy-kalev",
            "legacy-goranov",
            "legacy-shorikov",
        )
    }
    paired = paired_speedup(final)
    native_stats = native_aggregate(native)
    timings = stable_timings(stable_native, stable_legacy)
    work = work_totals(native)
    families = family_counts(native)
    epsilon_stats = epsilon_aggregate(epsilon)

    native_order = [
        "lp",
        "basis",
        "ordered",
        "a43",
        "a43-order",
        "a43-tie",
        "a44",
        "a44-paper",
        "grouped",
        "recursive",
        "btulshor",
        "legacy-shorikov",
        "legacy-goranov",
        "legacy-bulaev",
    ]

    final_rows = [
        (
            name,
            f"{stats['minimal']}/{stats['runs']}",
            integer(stats["lost"]),
            integer(stats["extra"]),
            integer(stats["duplicates"]),
            number(stats["median_ms"]),
            integer(stats["calls"]),
            integer(stats["pivots"]),
            integer(stats["batch"]),
        )
        for name, stats in final_stats.items()
    ]
    final_table = table(
        "Final three-repeat comparison of the four named legacy methods on 90 datasets",
        (
            "Method",
            "Minimal",
            "Lost vertices",
            "Extra points",
            "Duplicates",
            "Median dataset ms",
            "Legacy calls",
            "Legacy pivots",
            "Batch removals",
        ),
        final_rows,
    )

    native_rows = [
        (
            name,
            f"{native_stats[name]['finished']}/90",
            f"{native_stats[name]['minimal']}/90",
            number(timings[name], 3),
            number(native_stats[name]["retained"], 1),
            number(native_stats[name]["extra"], 1),
            number(native_stats[name]["duplicates"], 1),
            str(native_stats[name]["certificates"]),
        )
        for name in native_order
    ]
    native_table = table(
        "Broader native matrix: quality comes from the one-repeat 14-method run; timing comes "
        "from separate three-repeat stable runs",
        (
            "Method",
            "Finished",
            "Minimal",
            "Median dataset ms",
            "Mean retained",
            "Mean extra",
            "Mean duplicates",
            "Certificates",
        ),
        native_rows,
    )

    work_rows = [
        (
            name,
            integer(work[name]["highs"]),
            integer(work[name]["phase_one"]),
            integer(work[name]["btulshor"]),
            integer(work[name]["legacy_calls"]),
            integer(work[name]["legacy_pivots"]),
            integer(work[name]["legacy_batch"]),
        )
        for name in native_order
    ]
    work_table = table(
        "Native work totals over the 90-dataset integrated matrix",
        (
            "Method",
            "HiGHS pivots",
            "Phase-I pivots",
            "BTULSHOR pivots",
            "Legacy calls",
            "Legacy pivots",
            "Legacy batch removals",
        ),
        work_rows,
    )

    family_rows = [
        (name, *(f"{families[name][family]}/15" for family in FAMILIES)) for name in native_order
    ]
    family_table = table(
        "Minimal outputs by dataset family in the integrated 14-method matrix",
        ("Method", *(family.replace("-", " ") for family in FAMILIES)),
        family_rows,
    )

    epsilon_rows = [
        (status, integer(count)) for status, count in sorted(epsilon_stats["statuses"].items())
    ]
    epsilon_table = table(
        "Final statuses of the 1,260 epsilon-cleanup runs",
        ("Status", "Runs"),
        epsilon_rows,
    )

    example = example_svg()
    timing = timing_svg(final_stats)

    html_text = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Kalev hull reducer benchmark</title>
<style>
:root {{ color-scheme: light; --ink:#17212b; --muted:#52606d; --line:#d7dde5; --accent:#3274a1; --warn:#c53535; }}
* {{ box-sizing: border-box; }}
body {{ margin:0; background:#f5f7fa; color:var(--ink); font:16px/1.55 system-ui, -apple-system, "Segoe UI", sans-serif; }}
main {{ max-width:1080px; margin:0 auto; padding:32px 20px 64px; }}
header {{ border-bottom:3px solid var(--accent); padding-bottom:18px; margin-bottom:28px; }}
h1 {{ font-size:2.1rem; line-height:1.2; margin:0 0 8px; }}
h2 {{ font-size:1.35rem; margin:34px 0 10px; }}
h3 {{ font-size:1.05rem; margin:22px 0 8px; }}
p, li {{ max-width:78ch; }}
.eyebrow {{ color:var(--muted); text-transform:uppercase; letter-spacing:.08em; font-size:.78rem; font-weight:700; margin:0 0 8px; }}
.meta {{ display:flex; flex-wrap:wrap; gap:8px 20px; color:var(--muted); font-size:.9rem; margin-top:10px; }}
.meta code {{ color:var(--ink); }}
.note {{ border-left:4px solid var(--accent); background:#eef4f9; padding:12px 16px; margin:16px 0; }}
.warn {{ border-left:4px solid var(--warn); background:#fbf0f0; padding:12px 16px; margin:16px 0; }}
table {{ width:100%; border-collapse:collapse; margin:14px 0 22px; background:#fff; font-size:.9rem; }}
caption {{ caption-side:top; text-align:left; font-weight:700; padding:8px 10px; color:var(--ink); border:1px solid var(--line); border-bottom:0; background:#eef1f5; }}
th, td {{ border:1px solid var(--line); padding:7px 9px; text-align:right; vertical-align:top; }}
th:first-child, td:first-child {{ text-align:left; }}
thead th {{ background:#e7ecf2; }}
tbody tr:nth-child(even) {{ background:#fafbfc; }}
figure {{ margin:18px 0 24px; background:#fff; border:1px solid var(--line); padding:14px; }}
figure svg {{ width:100%; height:auto; display:block; }}
figcaption {{ color:var(--muted); font-size:.9rem; margin-top:8px; }}
code, pre {{ font-family: "SFMono-Regular", Consolas, "Liberation Mono", monospace; }}
pre {{ overflow:auto; background:#17212b; color:#eef4f9; padding:14px; border-radius:6px; font-size:.82rem; }}
details {{ background:#fff; border:1px solid var(--line); padding:10px 14px; margin:12px 0; }}
summary {{ cursor:pointer; font-weight:600; }}
a {{ color:#1f5f8b; }}
ul {{ padding-left:1.3rem; }}
.small {{ font-size:.9rem; color:var(--muted); }}
</style>
</head>
<body>
<main>
<header>
<p class="eyebrow">Controlled Systems Lab · Geometry benchmark · {REPORT_ID}</p>
<h1>Kalev hull reducer: fast approximate completion after Bulaev batch deletion</h1>
<p>The final method, <code>legacy-kalev</code>, combines Bulaev's batch-deletion pass with a sequential Shorikov completion over the survivors. On the measured 90-dataset matrix it returned the exact unique extreme-coordinate set in every run while reducing median per-dataset time to 0.345 ms. This is an empirical benchmark result, not a formal exactness certificate.</p>
<div class="meta">
<span>Source commit <code>{SOURCE_COMMIT}</code></span>
<span>Branch <code>{SOURCE_BRANCH}</code></span>
<span>Recorded 2026-12-02</span>
<span>Report <code>{REPORT_ID}</code></span>
</div>
</header>

<div class="note">
<strong>Scope.</strong> The benchmark uses 90 deterministic finite-binary64 point clouds in dimensions 3, 4, 5, 6, and 8. The final matrix contains 90 datasets × 4 methods × 3 repetitions = 1,080 runs. Every dataset contains duplicate coordinates, and every run completed without a timeout, lost true vertex, extra retained point, or duplicate retained point for Kalev.
</div>

<h2>Result in brief</h2>
<ul>
<li><strong>Kalev:</strong> 90/90 minimal, zero lost vertices, zero extras, zero duplicates, median 0.345 ms per dataset.</li>
<li><strong>Sequential Shorikov:</strong> 90/90 minimal, median 4.602 ms. Kalev is faster on 90/90 datasets; the median paired speedup is {
        paired["median"]:.1f}×, and the smallest paired speedup is {paired["minimum"]:.1f}×.</li>
<li><strong>Goranov:</strong> 90/90 minimal, median 7.307 ms.</li>
<li><strong>Native Bulaev:</strong> 50/90 minimal, 75 extra coordinates and one duplicate in total, median 0.519 ms. Its lower removal quality is the reason a completion pass is needed.</li>
</ul>

<h2>Final four-method comparison</h2>
<p>All four methods are approximate legacy-school reducers without exact deletion certificates. “Minimal” means the retained coordinates equal the analytical ground-truth extreme-coordinate set. The timing columns are medians over per-dataset medians from three fresh repetitions.</p>
{final_table}

<figure>
{timing.decode("utf-8")}
<figcaption>Median per-dataset time for the four named methods. The horizontal axis is logarithmic; the numbers beside the bars are the exact medians from the table.</figcaption>
</figure>

<h3>What the timing comparison supports</h3>
<p>Kalev is faster than full sequential Shorikov by median and on every dataset in this matrix. The comparison does not establish application-scale performance, universal input-order robustness, or a worst-case complexity result. The datasets use <code>O(1)</code> coordinates and a single worker; the benchmark does not exercise scaled or near-boundary BTULSHOR failure regimes.</p>

<h2>Minimal two-dimensional regression</h2>
<p>The seven-point example from the Bulaev/Shorikov paper is a unit regression in the SDK. Native Bulaev retains P1=(2,2) together with the three true vertices, while <code>legacy-kalev</code> returns exactly P4=(3,1), P5=(1,3), and P6=(-1,0). The figure is an illustration of that saved/unit-test construction, not a replay of a measured benchmark run.</p>
<figure>
{example.decode("utf-8")}
<figcaption>Seven input points with original point IDs. Blue circles are the three true vertices returned by Kalev; the red circle is the non-vertex (2,2) that the batch pass retains; green circles are interior points. The shaded triangle is the exact convex hull of the three vertices.</figcaption>
</figure>

<details>
<summary>Original point coordinates</summary>
{
        table(
            "Seven-point Bulaev and Kalev regression coordinates",
            ("Point", "Coordinate 1", "Coordinate 2", "Role"),
            [
                ("P0", "1", "1", "Interior"),
                ("P1", "2", "2", "Native Bulaev leftover"),
                ("P2", "0", "1.5", "Interior"),
                ("P3", "1", "0.5", "Interior"),
                ("P4", "3", "1", "Kalev vertex"),
                ("P5", "1", "3", "Kalev vertex"),
                ("P6", "-1", "0", "Kalev vertex"),
            ],
        )
    }
</details>

<h2>Broader native matrix</h2>
<p>The integrated one-repeat matrix compares 14 methods on quality and work accounting. The timings in this table come from separate three-repeat stable runs for the 11 registered methods and the three legacy methods; small cross-run differences should not be overinterpreted. Kalev is not part of this integrated matrix because the matrix was measured before the final Kalev completion pass was integrated.</p>
{native_table}
{work_table}
{family_table}

<h2>Epsilon cleanup at 1e-5</h2>
<p>The optional benchmark-only cleanup was measured on the same 14-method integrated matrix, before Kalev was added. It is a tolerance-expanded barycentric LP pass with independent long-double witness checks and an exact-equality fallback. Native reducer implementations are unchanged. The final Kalev matrix did not need cleanup because native Kalev was already minimal on all 90 datasets.</p>
{epsilon_table}
<p>All 1,260 epsilon runs produced the exact minimal extreme-coordinate set: zero missing vertices, extras, or duplicates. Cleanup made {
        integer(epsilon_stats["removals"])
    } tolerance-only deletions using {
        integer(epsilon_stats["lp_calls"])
    } LP calls; the exact-equality fallback accounted for {
        integer(epsilon_stats["fallback"])
    } calls, and {
        integer(epsilon_stats["uncertain"])
    } queries remained uncertain. Native Bulaev used cleanup in {
        epsilon_stats["bulaev_used"]
    } runs, made {epsilon_stats["bulaev_removals"]} deletions, and left {
        epsilon_stats["bulaev_uncertain"]
    } uncertain queries.</p>
<div class="warn">
<strong>Tolerance is not a certificate.</strong> Epsilon cleanup can delete a genuine near-boundary vertex. The earlier sweep at <code>1e-2</code> lost true vertices in 19/60 near-singular rows, while <code>1e-7</code>, <code>1e-5</code>, and <code>1e-3</code> passed that sweep. The 1e-5 result is a comparison aid, not a correctness guarantee.
</div>

<h2>Rejected completion variants</h2>
<ul>
<li><strong>Repeated Bulaev batch pass over survivors:</strong> reached 90/90 minimal on the matrix but was slower in the integrated comparison (0.415 ms versus 0.345 ms median), so it was not retained.</li>
<li><strong>Arbitrary seeded or warm-start bases:</strong> reduced pivot counts but lost true vertices (1,790 and 836 respectively), so the approximate stopping rule is not invariant to those bases.</li>
<li><strong>Skipped-column-only completion:</strong> left extras in 2/9 smoke datasets, so it did not remove the observed leftovers reliably.</li>
<li><strong>Exact-rational deletion certification for every proposed deletion:</strong> rejected many deletions that the approximate phase-I methods make; it was not integrated into the approximate reducers.</li>
</ul>

<h2>Method descriptions and fidelity</h2>
<ul>
<li><strong>Goranov</strong> follows the standalone MATLAB driver's normalized L-infinity pretender-set order from the bounding-box center, then runs the sequential Shorikov pass. A zero-width axis preserves input order.</li>
<li><strong>Bulaev</strong> translates the older normalized <code>Simplex_Hull_mod.m</code> variant: a unit row, <code>sum(abs(tableau)) &lt; 1 + eps</code>, structural-basis columns moved to the front, and batch deletion. Pivot, call, dense-capacity, deadline, and no-forward-progress guards stop uncertain runs.</li>
<li><strong>Kalev</strong> is a benchmark adaptation, not a source-faithful legacy method. It keeps Bulaev's batch-deletion logic as a fast first phase, then runs the sequential Shorikov reducer over the surviving indices. Both phases use incremental simplex-tableau pivots rather than rebuilding a dense LU solve after every pivot. Both phases share the same deadline, pivot budget, call budget, and counters.</li>
<li><strong>Shorikov</strong> is the sequential baseline: archived Python/MATLAB phase-I redundancy removal with fixed <code>eps=1e-6</code>, maximum reduced-cost entering, minimum-ratio leaving, and one deletion at a time.</li>
</ul>
<p>The source-faithful Bulaev and Shorikov entries use LU with partial pivoting where MATLAB uses <code>B\\M</code> and Python uses <code>np.linalg.inv(B) @ M</code>. That is mechanically equivalent but not bit-identical. Kalev's incremental tableau path is also not bit-identical to the LU entries. No MATLAB/Octave runtime was available, so source-audit numerical failures should be confirmed there before being described as definitive MATLAB bugs.</p>

<h2>Evidence limits</h2>
<ul>
<li>The result is empirical on a fixed 90-dataset matrix. It is not a formal proof that Kalev is minimal for arbitrary finite-binary64 inputs.</li>
<li>All observations use <code>O(1)</code> constructed coordinates, one worker, and one HiGHS thread. They do not cover scaled inputs, near-boundary vertices, application-scale clouds, or scalability.</li>
<li>BTULSHOR's fixed absolute <code>1e-5</code> tolerance has a known scale and near-boundary limitation; the main matrix does not exercise that regime.</li>
<li>The four legacy methods do not emit exact deletion certificates. Approximate deletions are intentionally outside the exact-certificate contract.</li>
<li>No source-mapped limiter profile was collected. The timing values are descriptive; they support the Kalev-versus-Shorikov comparison on this matrix, not a universal performance ranking.</li>
<li>The broader 14-method timings and the final four-method timings come from different three-repeat runs. Small cross-run differences are not treated as algorithmic effects.</li>
</ul>

<h2>Reproduction</h2>
<p>Build the benchmark in the SDK checkout at the recorded source commit:</p>
<pre>cmake -S . -B build/dev -DCSL_BUILD_HULL_REDUCER_BENCHMARK=ON
cmake --build build/dev --target hull_reducer_benchmark</pre>
<p>Final Kalev matrix:</p>
<pre>build/dev/hull_reducer_benchmark \\
  --dimensions 3,4,5,6,8 \\
  --points 96 \\
  --repeats 3 \\
  --timeout-ms 60000 \\
  --families simplex,cube,crosspolytope,sphere,affine-slice,ill-conditioned-simplex \\
  --orders shuffled,vertices-first,vertices-last \\
  --algorithms legacy-shorikov,legacy-goranov,legacy-bulaev,legacy-kalev \\
  --output-dir build/kalev-final</pre>
<p>Integrated 14-method matrix and epsilon cleanup:</p>
<pre>build/dev/hull_reducer_benchmark \\
  --dimensions 3,4,5,6,8 --points 96 --repeats 1 --timeout-ms 30000 \\
  --families simplex,cube,crosspolytope,sphere,affine-slice,ill-conditioned-simplex \\
  --orders shuffled,vertices-first,vertices-last \\
  --algorithms lp,basis,ordered,a43,a43-order,a43-tie,a44,a44-paper,grouped,recursive,btulshor,legacy-shorikov,legacy-goranov,legacy-bulaev \\
  --output-dir build/integrated-native</pre>
<p>Add <code>--epsilon-finish --epsilon 1e-5</code> for the epsilon matrix. The benchmark's own <code>report.md</code> files contain per-dataset tables.</p>

<h2>Artifacts</h2>
<ul>
<li><a href="raw_results.csv">Final raw results</a> (1,080 rows)</li>
<li><a href="summary.csv">Final summary</a> (360 dataset-method rows)</li>
<li><a href="datasets.csv">Dataset registry</a> and <a href="datasets/">90 dataset CSV files</a></li>
<li><a href="native/raw_results.csv">Integrated native raw results</a> and <a href="native/summary.csv">summary</a></li>
<li><a href="epsilon/raw_results.csv">Epsilon raw results</a> and <a href="epsilon/summary.csv">summary</a></li>
<li><a href="stable-native/summary.csv">Stable 11-method timing summary</a> and <a href="stable-legacy/summary.csv">stable legacy timing summary</a></li>
<li><a href="provenance.json">Build and source provenance</a></li>
<li><a href="source/">Source snapshot for the measured SDK commit</a></li>
<li><a href="{REPORT_ID}.zip">Offline report bundle</a></li>
</ul>

<details>
<summary>Publication status</summary>
<p>This is a saved, versioned report bundle. Main-only Pages deployment and live URL/hash verification remain pending until the containing pull request is reviewed and merged. The source commit is on the SDK development branch <code>{
        SOURCE_BRANCH
    }</code>; it is not claimed to be a released SDK revision.</p>
</details>

<h2>Validation</h2>
<ul>
<li>Final matrix: 1,080/1,080 runs completed; Kalev 90/90 minimal with zero lost vertices, extras, or duplicates.</li>
<li>Integrated native matrix: 1,260/1,260 runs completed; no timeout, exception, lost true vertex, or invalid exact certificate.</li>
<li>Epsilon matrix: 1,260/1,260 runs minimal against analytical ground truth; 82 runs retained an uncertain cleanup query and are labelled <code>incomplete-epsilon</code>.</li>
<li>SDK unit test: five legacy-reducer cases and 49 assertions, including the seven-point Kalev regression.</li>
<li>SDK CTest: 192/192 passed, including the installed public client; benchmark smoke covered 15 algorithms and 135 native plus 135 epsilon runs.</li>
<li><code>clang-format</code>, Python compilation, and <code>git diff --check</code> passed for the measured source snapshot.</li>
</ul>

<p class="small">Report generated from saved CSV records by <code>render_saved.py</code>. The report makes no claim that the source branch is merged or released.</p>
</main>
</body>
</html>
"""
    return {
        "index.html": html_text.encode("utf-8"),
        "kalev-example-2d.svg": example,
        "timing-comparison.svg": timing,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--check", action="store_true", help="verify saved bytes without writing")
    args = parser.parse_args()
    rendered = render(args.bundle)
    if args.check:
        for name, data in rendered.items():
            if (args.bundle / name).read_bytes() != data:
                raise SystemExit(f"saved report differs: {name}")
        return 0
    for name, data in rendered.items():
        (args.bundle / name).write_bytes(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
