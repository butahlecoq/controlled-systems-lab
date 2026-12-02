#!/usr/bin/env python3
"""Verify the saved Kalev hull-reducer report bundle without rerunning the benchmark."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import zipfile
from pathlib import Path

REPORT_ID = "kalev-hull-reducer-20261202-v1"


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_manifest(bundle: Path) -> dict:
    manifest = json.loads((bundle / "manifest.json").read_text(encoding="utf-8"))
    if manifest.get("schema") != "csl.kalev-hull.publication/1":
        raise ValueError("unexpected manifest schema")
    if manifest.get("report_id") != REPORT_ID:
        raise ValueError("unexpected report id")
    if not re.fullmatch(r"[0-9a-f]{40}", manifest.get("source_commit", "")):
        raise ValueError("source commit is not a full SHA-1")
    return manifest


def read_sums(bundle: Path) -> dict[str, str]:
    result = {}
    for line in (bundle / "SHA256SUMS").read_text(encoding="ascii").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if match is None:
            raise ValueError("malformed SHA256SUMS line")
        value, name = match.groups()
        if name in result:
            raise ValueError("duplicate SHA256SUMS entry: " + name)
        result[name] = value
    return result


def check() -> dict:
    bundle = Path(__file__).resolve().parent
    manifest = read_manifest(bundle)
    listed = manifest["files"]
    sums = read_sums(bundle)
    if set(sums) != set(listed) | {"manifest.json"}:
        raise ValueError("SHA256SUMS inventory differs from manifest")
    for name, expected in listed.items():
        data = bundle.joinpath(name).read_bytes()
        if digest(data) != expected:
            raise ValueError("manifest hash mismatch: " + name)
    if sums["manifest.json"] != digest((bundle / "manifest.json").read_bytes()):
        raise ValueError("manifest hash mismatch in SHA256SUMS")

    actual = {
        path.relative_to(bundle).as_posix()
        for path in bundle.rglob("*")
        if path.is_file() and path.name != REPORT_ID + ".zip"
    }
    if actual != set(listed) | {"manifest.json", "SHA256SUMS"}:
        raise ValueError("bundle inventory differs from manifest")

    archive_path = bundle / (REPORT_ID + ".zip")
    expected_members = {
        f"{REPORT_ID}/{name}" for name in set(listed) | {"manifest.json", "SHA256SUMS"}
    }
    with zipfile.ZipFile(archive_path) as archive:
        if archive.testzip() is not None:
            raise ValueError("offline ZIP has a CRC failure")
        if set(archive.namelist()) != expected_members:
            raise ValueError("offline ZIP inventory differs")
        for name in expected_members:
            relative = name[len(REPORT_ID) + 1 :]
            if archive.read(name) != (bundle / relative).read_bytes():
                raise ValueError("offline ZIP content differs: " + relative)

    def rows(relative: str) -> list[dict[str, str]]:
        with (bundle / relative).open(newline="", encoding="utf-8") as stream:
            return list(csv.DictReader(stream))

    final = rows("summary.csv")
    final_raw = rows("raw_results.csv")
    native = rows("native/summary.csv")
    epsilon = rows("epsilon/summary.csv")
    if len(final) != 360 or len(final_raw) != 1080:
        raise ValueError("final matrix dimensions differ")
    if len(native) != 1260 or len(epsilon) != 1260:
        raise ValueError("integrated matrix dimensions differ")
    if {row["algorithm"] for row in final} != {
        "legacy-bulaev",
        "legacy-kalev",
        "legacy-goranov",
        "legacy-shorikov",
    }:
        raise ValueError("final method set differs")
    kalev = [row for row in final if row["algorithm"] == "legacy-kalev"]
    if len(kalev) != 90 or any(
        int(row["minimal"]) != 1
        or int(row["missing_extremes"]) != 0
        or int(row["extra_retained"]) != 0
        or int(row["duplicate_retained"]) != 0
        for row in kalev
    ):
        raise ValueError("Kalev does not satisfy the saved 90/90 minimal contract")
    if sum(int(row["minimal"]) for row in epsilon) != 1260:
        raise ValueError("epsilon matrix is not minimal on all rows")
    if sum(int(row["missing_extremes"]) for row in epsilon) != 0:
        raise ValueError("epsilon matrix lost a true vertex")

    import render_saved

    for name, data in render_saved.render(bundle).items():
        if (bundle / name).read_bytes() != data:
            raise ValueError("saved renderer differs: " + name)

    return {
        "report_id": REPORT_ID,
        "manifest_files": len(listed),
        "final_rows": len(final_raw),
        "integrated_rows": len(native),
        "epsilon_rows": len(epsilon),
        "kalev_minimal": len(kalev),
        "status": "ok",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    print(json.dumps(check(), sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
