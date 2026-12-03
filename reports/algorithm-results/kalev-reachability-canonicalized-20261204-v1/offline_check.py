#!/usr/bin/env python3
"""Verify the saved Kalev canonicalization follow-up bundle offline."""

from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent
REPORT_ID = "kalev-reachability-canonicalized-20261204-v1"
SCHEMA = "csl.kalev-reachability.canonicalized.publication/1"
ZIP_NAME = REPORT_ID + ".zip"
REQUIRED = {
    "index.html",
    "summary.json",
    "provenance.json",
    "offline_check.py",
    "render_saved.py",
    "input/reduce_csv.cpp",
    "16d-resolution.svg",
    "dedup-impact.svg",
    "data/16d-resolution.csv",
    "data/finite-v-dedup.csv",
    "data/buryatia-dedup.csv",
    "data/normalization-study.csv",
}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def safe(name: str) -> PurePosixPath:
    path = PurePosixPath(name)
    if (
        not name
        or path.is_absolute()
        or path.as_posix() != name
        or "\\" in name
        or any(part in ("", ".", "..") for part in path.parts)
    ):
        raise ValueError("unsafe bundle path: " + repr(name))
    return path


def read(name: str) -> bytes:
    path = ROOT.joinpath(*safe(name).parts)
    if path.is_symlink() or not path.is_file():
        raise ValueError("missing or unsafe bundle file: " + name)
    return path.read_bytes()


def rows(name: str) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(read(name).decode("utf-8"))))


def check() -> dict:
    manifest = json.loads(read("manifest.json"))
    if manifest.get("schema") != SCHEMA:
        raise ValueError("bundle schema differs")
    if manifest.get("report_id") != REPORT_ID or manifest.get("milestone") != 1:
        raise ValueError("bundle identity differs")
    if manifest.get("source_commit") != "d166cea0":
        raise ValueError("source commit differs")
    listed = manifest.get("files")
    if not isinstance(listed, dict) or not listed or not REQUIRED <= set(listed):
        raise ValueError("required bundle files are missing")
    actual = {
        path.relative_to(ROOT).as_posix()
        for path in ROOT.rglob("*")
        if path.is_file() and path.name != ZIP_NAME
    }
    if actual != set(listed) | {"manifest.json", "SHA256SUMS"}:
        raise ValueError("bundle inventory differs from manifest")
    for name, expected in listed.items():
        if digest(read(name)) != expected:
            raise ValueError("manifest hash mismatch: " + name)
    sums = {}
    for line in read("SHA256SUMS").decode("ascii").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if match is None:
            raise ValueError("malformed SHA256SUMS")
        value, name = match.groups()
        safe(name)
        if name in sums:
            raise ValueError("duplicate SHA256SUMS entry: " + name)
        sums[name] = value
    if set(sums) != set(listed) | {"manifest.json"}:
        raise ValueError("SHA256SUMS inventory differs")
    if sums["manifest.json"] != digest(read("manifest.json")):
        raise ValueError("manifest hash mismatch in SHA256SUMS")

    index = read("index.html").decode("utf-8")
    for phrase in (
        "Milestone 1 · v2",
        "Canonicalization resolves",
        "762",
        "Normalization study",
        "Evidence limits",
    ):
        if phrase not in index:
            raise ValueError("report does not disclose: " + phrase)
    for figure, phrase in (
        ("16d-resolution.svg", "16-state"),
        ("dedup-impact.svg", "canonicalization"),
    ):
        if phrase not in read(figure).decode("utf-8"):
            raise ValueError("figure content differs: " + figure)

    resolution = rows("data/16d-resolution.csv")
    if len(resolution) != 5:
        raise ValueError("16-state resolution table differs")
    dedup = next(row for row in resolution if row["variant"] == "dedup")
    if dedup["unique_points"] != "762" or dedup["retained_vertices"] != "762":
        raise ValueError("16-state dedup result differs")
    finite = rows("data/finite-v-dedup.csv")
    if len(finite) != 4:
        raise ValueError("finite-vertex table differs")
    slide33 = next(
        row for row in finite if row["dataset"] == "slide33-literal" and row["stage"] == "8"
    )
    if slide33["unique_points"] != "64" or float(slide33["v2_kalev_ms"]) >= float(
        slide33["v1_kalev_ms"]
    ):
        raise ValueError("Slide 33 canonicalization result differs")
    buryatia = rows("data/buryatia-dedup.csv")
    if len(buryatia) != 5:
        raise ValueError("Buryatia table differs")
    kalev = next(row for row in buryatia if row["method"] == "legacy-kalev")
    if kalev["terminal_vertices"] != "756":
        raise ValueError("Buryatia retained-vertex count differs")
    normalization = rows("data/normalization-study.csv")
    if len(normalization) != 11:
        raise ValueError("normalization table differs")

    archive_path = ROOT / ZIP_NAME
    if archive_path.is_symlink() or not archive_path.is_file():
        raise ValueError("offline ZIP is missing")
    expected_members = {
        f"{REPORT_ID}/{name}" for name in set(listed) | {"manifest.json", "SHA256SUMS"}
    }
    with zipfile.ZipFile(archive_path) as archive:
        names = [item.filename for item in archive.infolist()]
        if len(names) != len(set(names)) or set(names) != expected_members:
            raise ValueError("offline ZIP inventory differs")
        if archive.testzip() is not None:
            raise ValueError("offline ZIP has a CRC failure")
        for name in expected_members:
            relative = name[len(REPORT_ID) + 1 :]
            safe(relative)
            if archive.read(name) != read(relative):
                raise ValueError("offline ZIP content differs: " + relative)

    return {
        "report_id": REPORT_ID,
        "milestone": 1,
        "16d_unique": dedup["unique_points"],
        "slide33_unique": slide33["unique_points"],
        "normalization_rows": len(normalization),
        "manifest_files": len(listed),
        "status": "ok",
    }


if __name__ == "__main__":
    print(json.dumps(check(), sort_keys=True))
