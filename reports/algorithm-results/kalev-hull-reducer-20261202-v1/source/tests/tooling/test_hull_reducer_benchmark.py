#!/usr/bin/env python3
"""Smoke-contract the n-dimensional hull reducer benchmark outputs."""

from __future__ import annotations

import csv
import statistics
import subprocess
import sys
from pathlib import Path


ALGORITHMS = (
    "lp,basis,ordered,a43,a43-order,a43-tie,a44,a44-paper,grouped,recursive,btulshor,"
    "legacy-shorikov,legacy-goranov,legacy-bulaev,legacy-kalev"
)
APPROXIMATE_ALGORITHMS = {
    "btulshor", "legacy-shorikov", "legacy-goranov", "legacy-bulaev", "legacy-kalev",
}
LEGACY_ALGORITHMS = {
    "legacy-shorikov", "legacy-goranov", "legacy-bulaev", "legacy-kalev",
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def main() -> int:
    if len(sys.argv) != 3:
        print("usage: test_hull_reducer_benchmark.py BINARY OUTPUT_DIR", file=sys.stderr)
        return 2
    binary = Path(sys.argv[1])
    output = Path(sys.argv[2])
    subprocess.run(
        [
            str(binary),
            "--dimensions",
            "3",
            "--points",
            "24",
            "--repeats",
            "1",
            "--timeout-ms",
            "10000",
            "--families",
            "simplex,crosspolytope,sphere",
            "--orders",
            "shuffled,vertices-first,vertices-last",
            "--algorithms",
            ALGORITHMS,
            "--output-dir",
            str(output),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
    )

    datasets = read_rows(output / "datasets.csv")
    raw = read_rows(output / "raw_results.csv")
    summary = read_rows(output / "summary.csv")
    require(len(datasets) == 9, "expected three families times three input orders")
    require(len(raw) == 135, "expected nine datasets times fifteen algorithms")
    require(len(summary) == 135, "expected 135 summary rows")
    require(all(int(row["points"]) >= 24 for row in datasets), "dataset point target was not met")
    require(all(int(row["true_vertices"]) >= 4 for row in datasets), "missing ground-truth vertices")

    geometry_by_family: dict[str, list[tuple[str, ...]]] = {}
    seeds_by_family: dict[str, set[str]] = {}
    for metadata in datasets:
        points = read_rows(output / "datasets" / metadata["file"])
        dimension = int(metadata["dimension"])
        coordinates = [tuple(row[f"x{axis}"] for axis in range(dimension)) for row in points]
        labeled_extremes = {coordinate for coordinate, row in zip(coordinates, points)
                            if row["extreme_coordinate"] == "1"}
        require(len(coordinates) == int(metadata["points"]), "dataset metadata point count mismatch")
        require(len(set(coordinates)) < len(coordinates), "dataset has no duplicate coordinates")
        require(len(labeled_extremes) == int(metadata["true_vertices"]),
                "dataset ground-truth coordinate count mismatch")
        family = metadata["family"]
        sorted_coordinates = sorted(coordinates)
        if family in geometry_by_family:
            require(geometry_by_family[family] == sorted_coordinates,
                    f"input orders do not share the same geometry for {family}")
        else:
            geometry_by_family[family] = sorted_coordinates
        seeds_by_family.setdefault(family, set()).add(metadata["seed"])
    require(all(len(seeds) == 1 for seeds in seeds_by_family.values()),
            "input orders use different geometry seeds")

    for row in raw:
        stopped = row["status"] == "stopped"
        if stopped:
            require(row["algorithm"] in APPROXIMATE_ALGORITHMS,
                    f"exact reducer stopped unexpectedly: {row}")
            require(bool(row["diagnostic"]), f"stopped run has no diagnostic: {row}")
            require(int(row["retained"]) == 0 and int(row["removed"]) == 0,
                    f"stopped run must not claim a partial reduction: {row}")
        else:
            require(int(row["missing_extremes"]) == 0, f"lost a true vertex: {row}")
            require(row["hull_preserved"] == "1", f"hull was not preserved: {row}")
            require(int(row["retained"]) + int(row["removed"]) == int(row["points"]),
                    f"reduction did not partition the input: {row}")
        require(int(row["highs_iteration_reports"]) <= int(row["highs_calls"]),
                f"too many HiGHS iteration reports: {row}")
        if row["algorithm"] in APPROXIMATE_ALGORITHMS:
            require(row["certificates_valid"] == "na",
                    f"approximate method claimed exact certificates: {row}")
        else:
            require(row["certificates_valid"] == "1", f"invalid reducer certificate: {row}")
        require(
            row["status"] in {"complete", "incomplete", "completed", "stopped",
                              "complete-epsilon", "incomplete-epsilon", "stopped-epsilon"},
            f"unexpected status: {row}",
        )
        require(row["epsilon_finish_used"] == "0", f"unexpected default epsilon cleanup: {row}")
        require(row["native_status"] == row["status"] and
                int(row["native_retained"]) == int(row["retained"]),
                f"default native accounting mismatch: {row}")
        require(float(row["native_ms"]) == float(row["milliseconds"]) and
                float(row["finish_ms"]) == 0.0,
                f"default native timing mismatch: {row}")

    require(any(row["algorithm"] == "btulshor" and int(row["btulshor_pivots"]) > 0 for row in raw),
            "BTULSHOR pivot work was not recorded")
    require(any(row["algorithm"] == "a44" and int(row["highs_simplex_iterations"]) > 0 for row in raw),
            "HiGHS pivot work was not recorded")
    require(any(row["algorithm"] == "a43-order" and int(row["phase_one_pivots"]) > 0 for row in raw),
            "phase-I pivot work was not recorded")
    for algorithm in LEGACY_ALGORITHMS:
        require(any(row["algorithm"] == algorithm and row["status"] == "completed" and
                    int(row["legacy_simplex_calls"]) > 0 for row in raw),
                f"{algorithm} did not record simplex work")
    require(any(row["algorithm"] == "legacy-bulaev" and
                int(row["legacy_batch_removals"]) > 0 for row in raw),
            "Bulaev batch removals were not recorded")
    completed_kalev = [row for row in raw if row["algorithm"] == "legacy-kalev"]
    require(len(completed_kalev) == 9 and
            all(row["status"] == "completed" and row["minimal"] == "1"
                for row in completed_kalev),
            "legacy-kalev did not finish with minimal outputs")
    for row in raw:
        if row["algorithm"] in LEGACY_ALGORITHMS and row["status"] == "completed":
            require(int(row["feasible_attempts"]) + int(row["infeasible_attempts"]) ==
                    int(row["legacy_simplex_calls"]),
                    f"legacy simplex accounting mismatch: {row}")

    grouped: dict[tuple[str, str], list[dict[str, str]]] = {}
    for row in raw:
        grouped.setdefault((row["dataset"], row["algorithm"]), []).append(row)
    for key, repetitions in grouped.items():
        summary_row = next(row for row in summary
                           if (row["dataset"], row["algorithm"]) == key)
        expected_median = statistics.median(float(row["milliseconds"]) for row in repetitions)
        require(abs(float(summary_row["median_ms"]) - expected_median) < 1e-6,
                f"summary median mismatch for {key}")
        require(summary_row["quality_consistent"] == "1", f"quality varied across repetitions for {key}")
        require(summary_row["work_consistent"] == "1", f"work varied across repetitions for {key}")

    report = (output / "report.md").read_text(encoding="utf-8")
    require("## Aggregate" in report and "uncertain" in report, "benchmark report is incomplete")

    epsilon_output = output / "epsilon"
    subprocess.run(
        [
            str(binary),
            "--dimensions", "3",
            "--points", "24",
            "--repeats", "1",
            "--timeout-ms", "10000",
            "--families", "simplex,crosspolytope,sphere",
            "--orders", "shuffled,vertices-first,vertices-last",
            "--algorithms", ALGORITHMS,
            "--epsilon-finish",
            "--epsilon", "1e-5",
            "--output-dir", str(epsilon_output),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
    )
    epsilon_raw = read_rows(epsilon_output / "raw_results.csv")
    epsilon_summary = read_rows(epsilon_output / "summary.csv")
    require(len(epsilon_raw) == 135, "expected 135 epsilon-finish runs")
    require(len(epsilon_summary) == 135, "expected 135 epsilon-finish summaries")
    require(any(int(row["epsilon_removals"]) > 0 for row in epsilon_raw),
            "epsilon cleanup did not remove any native leftovers")
    for row in epsilon_raw:
        require(int(row["epsilon_lp_calls"]) <= int(row["highs_calls"]),
                f"epsilon cleanup calls exceed HiGHS calls: {row}")
        require(int(row["epsilon_fallback_calls"]) <= int(row["epsilon_lp_calls"]),
                f"epsilon fallback calls exceed cleanup calls: {row}")
        if row["epsilon_finish_used"] == "0":
            require(int(row["epsilon_removals"]) == 0 and int(row["epsilon_lp_calls"]) == 0 and
                    int(row["epsilon_fallback_calls"]) == 0 and float(row["finish_ms"]) == 0.0,
                    f"unused epsilon finish has recorded work: {row}")
        require(int(row["native_retained"]) - int(row["epsilon_removals"]) == int(row["retained"]),
                f"native/epsilon retained accounting mismatch: {row}")
        require(abs(float(row["milliseconds"]) - float(row["native_ms"]) -
                    float(row["finish_ms"])) < 1e-5,
                f"native/finish timing accounting mismatch: {row}")
        require(row["native_status"] in {"complete", "incomplete", "completed", "stopped"},
                f"missing native status: {row}")
        require(row["certificates_valid"] == row["native_certificates_valid"],
                f"epsilon cleanup changed native certificate reporting: {row}")
        if row["algorithm"] in APPROXIMATE_ALGORITHMS:
            require(row["native_certificates_valid"] == "na",
                    f"approximate method claimed native exact certificates: {row}")
        else:
            require(row["native_certificates_valid"] == "1",
                    f"invalid native reducer certificate: {row}")
        if row["native_status"] == "stopped":
            require(row["status"] == "stopped" and row["epsilon_finish_used"] == "0",
                    f"stopped native run entered epsilon cleanup: {row}")
            require(int(row["retained"]) == 0 and int(row["removed"]) == 0,
                    f"stopped epsilon run claimed a partial reduction: {row}")
            continue
        require(int(row["missing_extremes"]) == 0, f"epsilon finish lost a true vertex: {row}")
        require(row["minimal"] == "1", f"epsilon finish was not minimal: {row}")
        require(row["hull_preserved"] == "1", f"epsilon finish changed the hull: {row}")
        require(int(row["retained"]) + int(row["removed"]) == int(row["points"]),
                f"epsilon finish did not partition the input: {row}")
        if int(row["epsilon_removals"]) > 0:
            require(row["epsilon_finish_used"] == "1", f"unrecorded epsilon cleanup: {row}")
            require(row["status"] in {"complete-epsilon", "incomplete-epsilon"},
                    f"epsilon cleanup did not finish: {row}")
            if row["status"] == "incomplete-epsilon":
                require(int(row["epsilon_uncertain"]) > 0,
                        f"incomplete epsilon status without uncertainty: {row}")
    epsilon_report = (epsilon_output / "report.md").read_text(encoding="utf-8")
    require("Epsilon finish: enabled" in epsilon_report and "epsilon removed" in epsilon_report,
            "epsilon-finish report is incomplete")

    fallback_output = output / "epsilon-fallback"
    subprocess.run(
        [
            str(binary),
            "--dimensions", "8",
            "--points", "96",
            "--repeats", "1",
            "--timeout-ms", "10000",
            "--families", "ill-conditioned-simplex",
            "--orders", "shuffled",
            "--algorithms", "ordered,recursive",
            "--epsilon-finish",
            "--epsilon", "1e-5",
            "--output-dir", str(fallback_output),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
    )
    fallback_raw = read_rows(fallback_output / "raw_results.csv")
    require(len(fallback_raw) == 2, "expected two near-singular epsilon fallback regressions")
    for row in fallback_raw:
        require(row["minimal"] == "1" and int(row["missing_extremes"]) == 0,
                f"near-singular epsilon finish was not safe and minimal: {row}")
        require(int(row["epsilon_fallback_calls"]) <= int(row["epsilon_lp_calls"]),
                f"invalid near-singular fallback accounting: {row}")
        require(int(row["native_retained"]) - int(row["epsilon_removals"]) == int(row["retained"]),
                f"near-singular native/epsilon accounting mismatch: {row}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
