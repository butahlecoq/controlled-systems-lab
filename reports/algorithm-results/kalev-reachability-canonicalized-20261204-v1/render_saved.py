#!/usr/bin/env python3
"""Render the Kalev reachability canonicalization follow-up report."""

from __future__ import annotations

import argparse
import csv
import html
from collections.abc import Sequence
from pathlib import Path

REPORT_ID = "kalev-reachability-canonicalized-20261204-v1"
ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
COLORS = ["#1f6feb", "#d29922", "#2da44e", "#bf3989"]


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


def resolution_svg(rows: list[dict[str, str]]) -> bytes:
    width, height = 900, 420
    left, right, top, bottom = 100, 30, 50, 80
    variants = [
        row
        for row in rows
        if row["status"] == "complete"
        and row["sequential_ms"]
        and row["bulaev_ms"]
        and row["kalev_ms"]
    ]
    series = [
        ("sequential", "sequential_ms", COLORS[0]),
        ("Bulaev", "bulaev_ms", COLORS[1]),
        ("Kalev", "kalev_ms", COLORS[2]),
    ]
    vmax = max(float(row[key]) for row in variants for _, key, _ in series if row[key])
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        f'<text x="{width / 2}" y="26" text-anchor="middle" font-family="system-ui,sans-serif" font-size="18" font-weight="600">16-state witness reduction after canonicalization</text>',
    ]
    group_width = (width - left - right) / len(variants)
    bar_width = group_width / 4.2
    for index, row in enumerate(variants):
        base_x = left + index * group_width + group_width / 2
        for offset, (name, key, color) in enumerate(series):
            value = float(row[key])
            x = base_x + (offset - 1) * bar_width * 1.15 - bar_width / 2
            y = scale(value, 0, vmax, height - bottom, top)
            parts.append(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_width:.1f}" height="{height - bottom - y:.1f}" fill="{color}"><title>{name} {row["variant"]}: {value:.0f} ms</title></rect>'
            )
        parts.append(
            f'<text x="{base_x:.1f}" y="{height - bottom + 22}" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12">{esc(row["variant"])}</text>'
        )
    for index, (name, _, color) in enumerate(series):
        lx = left + index * 150
        parts.append(f'<rect x="{lx}" y="{height - 34}" width="12" height="12" fill="{color}"/>')
        parts.append(
            f'<text x="{lx + 18}" y="{height - 24}" font-family="system-ui,sans-serif" font-size="12">{name}</text>'
        )
    parts.append("</svg>")
    return "".join(parts).encode()


def dedup_svg(rows: list[dict[str, str]]) -> bytes:
    width, height = 900, 380
    left, right, top, bottom = 120, 40, 40, 80
    vmax = max(max(float(row["v1_kalev_ms"]), float(row["v2_kalev_ms"])) for row in rows)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">',
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        f'<text x="{width / 2}" y="24" text-anchor="middle" font-family="system-ui,sans-serif" font-size="18" font-weight="600">Kalev time before and after duplicate canonicalization</text>',
    ]
    group_width = (width - left - right) / len(rows)
    bar_width = group_width / 3
    for index, row in enumerate(rows):
        base_x = left + index * group_width + group_width / 2
        for offset, (key, color, label) in enumerate(
            [("v1_kalev_ms", COLORS[0], "v1"), ("v2_kalev_ms", COLORS[2], "v2")]
        ):
            value = float(row[key])
            x = base_x + (offset - 0.5) * bar_width * 1.2 - bar_width / 2
            y = scale(value, 0, vmax, height - bottom, top)
            parts.append(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_width:.1f}" height="{height - bottom - y:.1f}" fill="{color}"><title>{row["dataset"]} {label}: {value:.3f} ms</title></rect>'
            )
        parts.append(
            f'<text x="{base_x:.1f}" y="{height - bottom + 22}" text-anchor="middle" font-family="system-ui,sans-serif" font-size="11">{esc(row["dataset"])} s{esc(row["stage"])}</text>'
        )
    for index, (name, color) in enumerate([("v1", COLORS[0]), ("v2 canonicalized", COLORS[2])]):
        lx = left + index * 170
        parts.append(f'<rect x="{lx}" y="{height - 34}" width="12" height="12" fill="{color}"/>')
        parts.append(
            f'<text x="{lx + 18}" y="{height - 24}" font-family="system-ui,sans-serif" font-size="12">{name}</text>'
        )
    parts.append("</svg>")
    return "".join(parts).encode()


def render() -> dict[str, bytes]:
    resolution = read_csv("16d-resolution.csv")
    finite = read_csv("finite-v-dedup.csv")
    buryatia = read_csv("buryatia-dedup.csv")
    normalization = read_csv("normalization-study.csv")

    figures = {
        "16d-resolution.svg": resolution_svg(resolution),
        "dedup-impact.svg": dedup_svg(finite),
    }
    resolution_rows = [
        [
            r["variant"],
            r["points"],
            r["unique_points"],
            r["sequential_ms"],
            r["bulaev_ms"],
            r["kalev_ms"],
            r["retained_vertices"],
            r["status"],
        ]
        for r in resolution
    ]
    finite_rows = [
        [
            r["dataset"],
            r["stage"],
            r["raw_points"],
            r["unique_points"],
            r["v1_kalev_ms"],
            r["v2_kalev_ms"],
            r["retained_vertices"],
        ]
        for r in finite
    ]
    buryatia_rows = [
        [
            r["method"],
            r["v1_affine_ms"],
            r["v2_affine_ms"],
            r["terminal_vertices"],
            r["terminal_volume"],
        ]
        for r in buryatia
    ]
    norm_rows = [
        [r["dataset"], r["stage"], r["variant"], r["points"], r["kalev_ms"]] for r in normalization
    ]

    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Kalev reachability follow-up: canonicalization resolves the 16-state case</title>
<style>
body{{font-family:system-ui,-apple-system,Segoe UI,sans-serif;line-height:1.55;color:#1f2328;background:#f6f8fa;margin:0}}
main{{max-width:1120px;margin:0 auto;padding:2rem 1.25rem 4rem}}
header{{background:#0b3d2e;color:#fff;padding:1.6rem 1.25rem;border-radius:10px}}
header .eyebrow{{text-transform:uppercase;letter-spacing:.12em;font-size:.78rem;opacity:.8;margin:0 0 .4rem}}
header h1{{margin:0;font-size:1.9rem;line-height:1.15}} header p{{margin:.7rem 0 0;max-width:92ch}}
.milestone{{display:inline-block;background:#2da44e;color:#fff;padding:.25rem .6rem;border-radius:999px;font-weight:700;font-size:.8rem;letter-spacing:.05em}}
section{{background:#fff;border:1px solid #d0d7de;border-radius:10px;padding:1.2rem 1.4rem;margin-top:1.2rem}}
h2{{margin:.1rem 0 .7rem;font-size:1.3rem}} p{{max-width:95ch}}
table{{border-collapse:collapse;width:100%;margin:.6rem 0 1rem;font-size:.9rem}}
caption{{text-align:left;font-weight:600;padding:.3rem 0;color:#57606a}}
th,td{{border:1px solid #d0d7de;padding:.35rem .5rem;text-align:left;vertical-align:top}}
th{{background:#f6f8fa}} td:not(:first-child){{font-variant-numeric:tabular-nums}}
figure{{margin:1rem 0}} img{{max-width:100%;height:auto;border:1px solid #d0d7de;border-radius:6px;background:#fff}}
code{{background:#f6f8fa;border:1px solid #d0d7de;border-radius:4px;padding:.05rem .3rem;font-size:.88em}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:.8rem;margin:1rem 0}}
.metric{{border:1px solid #d0d7de;border-radius:8px;padding:.8rem}} .metric b{{display:block;font-size:1.45rem;color:#0b3d2e}}
.limits{{border-left:4px solid #d29922;background:#fff8c5;padding:.8rem 1rem;border-radius:4px}}
</style>
</head>
<body><main>
<header>
<p class="eyebrow">CSL algorithm reports · milestone 1 follow-up</p>
<span class="milestone">Milestone 1 · v2</span>
<h1>Canonicalization resolves the 16-state case</h1>
<p>The 16-state flexible-pitch witness set was not blocked by dimension. Its 778 rows contain 16 exact duplicate boundary points, and those duplicates make the legacy simplex cycle on degenerate basis columns. Removing duplicates is mathematically exact, resolves the 16-state case, and substantially accelerates the 3-state Slide 33 systems. Coordinate normalization was also measured; it helps some cases and hurts others, so it is not enabled unconditionally.</p>
</header>

<section>
<h2>Headline</h2>
<div class="grid">
<div class="metric"><b>762</b>unique 16-state witnesses; all 762 are extreme</div>
<div class="metric"><b>0.67 s</b>16-state Kalev after dedup (vs no completion with 10M pivots)</div>
<div class="metric"><b>0.083 ms</b>Slide 33 literal-eight Kalev after dedup (was 1.12 ms)</div>
<div class="metric"><b>6%</b>Buryatia 4D dedup overhead with the same 756-vertex hull</div>
</div>
<p>This is a follow-up to the <a href="../kalev-reachability-milestone-1-20261203-v1/index.html">live milestone 1 report</a>. All v1 measurements remain valid for their recorded inputs; v2 records the canonicalized rerun.</p>
</section>

<section>
<h2>16-state resolution</h2>
<p>The raw 778-point set stops at the 100,000-pivot budget in 1.25 s, at 10,000,000 pivots in 113.6 s, and still at 602 simplex calls after 60 s with no pivot limit. The run is cycling, not progressing. After exact duplicate removal (762 unique points) the same reducer completes.</p>
{table(["Variant", "Points", "Unique", "Sequential ms", "Bulaev ms", "Kalev ms", "Retained", "Status"], resolution_rows, "16-state projection witnesses at stage 40")}
<figure><img src="16d-resolution.svg" alt="16-state witness reduction after canonicalization"></figure>
<p>Range normalization alone also breaks the cycle (778 points, Kalev 0.47 s); a 1e-12 perturbation of the duplicates does the same (Kalev 0.68 s). The failure is exact degeneracy, not exponential 16-D growth.</p>
</section>

<section>
<h2>Finite-vertex systems</h2>
<p>Slide 33 repeats the same boundary point many times. Canonicalization cuts the stage-8 cloud from 2,048 rows to 64 unique points and reduces Kalev from 1.12 ms to 0.083 ms while retaining the same 12 vertices. Slide 50 has no duplicates, so its v1 timings are unchanged.</p>
{table(["Dataset", "Stage", "Raw points", "Unique", "v1 Kalev ms", "v2 Kalev ms", "Vertices"], finite_rows, "Representative finite-vertex stages before and after dedup")}
<figure><img src="dedup-impact.svg" alt="Kalev time before and after duplicate canonicalization"></figure>
</section>

<section>
<h2>Buryatia 4-D overhead</h2>
<p>Buryatia generated clouds have no useful duplicate reduction, so the hash-based canonicalization adds a small fixed scan cost. The hull and volume are unchanged.</p>
{table(["Reducer", "v1 affine ms", "v2 affine ms", "Vertices", "Volume"], buryatia_rows, "Buryatia 4-D before and after canonicalization")}
</section>

<section>
<h2>Normalization study</h2>
<p>Per-coordinate min-max normalization is an invertible affine map, so vertex membership is preserved. Its timing impact is mixed: it helps 16-D and slightly helps 12-D, but hurts 8-D and the deduplicated Slide 33. It should not be enabled unconditionally.</p>
{table(["Dataset", "Stage", "Variant", "Points", "Kalev ms"], norm_rows, "Dedup versus dedup plus per-coordinate range normalization")}
<p>Recommendation: always canonicalize exact duplicates; keep normalization as an optional fallback or an explicitly selected preconditioner, not a default for every input.</p>
</section>

<section class="limits">
<h2>Evidence limits</h2>
<p>Kalev remains approximate and emits no exact deletion certificates. Canonicalization is exact for exact duplicate points but uses binary64 equality; near-duplicates are not merged. The measured vertex-set equality is empirical on the saved clouds. The 16-state run and normalization study are single-host descriptive timings. The 2-D systems remain out of scope. The v1 live report remains the reference for its original, unc­anonicalized inputs.</p>
</section>

<section>
<h2>Reproduction</h2>
<p>The adapter canonicalizes exact duplicates before calling the source-faithful legacy reducer and maps retained unique indices back to the caller's original identities. Rebuild with <code>-DCSL_BUILD_BURYATIA_REPORT=ON -DCSL_ENABLE_HIGHS=ON -DCSL_ENABLE_QHULL=ON</code>; the high-dimensional rows use <code>input/reduce_csv.cpp</code> over the saved repository CSVs. Raw inputs and the experiment source snapshot are retained in <code>input/</code> and <code>source/</code>.</p>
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
        path.write_bytes(content)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
