#!/usr/bin/env python3
"""Verify the saved Kalev reachability milestone bundle without network access."""

from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent
REPORT_ID = "kalev-reachability-milestone-1-20261203-v1"
SCHEMA = "csl.kalev-reachability.publication/1"
SOURCE_COMMIT = "cbbfccb8"
ZIP_NAME = REPORT_ID + ".zip"
REQUIRED = {
    "index.html",
    "summary.json",
    "provenance.json",
    "offline_check.py",
    "render_saved.py",
    "input/reduce_csv.cpp",
    "finite-v-speedup.svg",
    "highdim-time.svg",
    "buryatia-time.svg",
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
    if manifest.get("report_id") != REPORT_ID:
        raise ValueError("bundle identity differs")
    if manifest.get("milestone") != 1:
        raise ValueError("milestone marker differs")
    if not str(manifest.get("source_commit", "")).startswith(SOURCE_COMMIT):
        raise ValueError("source commit differs")
    listed = manifest.get("files")
    if not isinstance(listed, dict) or not listed:
        raise ValueError("manifest files must be a nonempty mapping")
    if not REQUIRED <= set(listed):
        raise ValueError("required report files are missing from the manifest")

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
        "Milestone 1",
        "2,199x",
        "Buryatia",
        "16-state limit",
        "Evidence limits",
        "Reproduction",
    ):
        if phrase not in index:
            raise ValueError("report does not disclose: " + phrase)
    for figure, phrase in (
        ("finite-v-speedup.svg", "speedup"),
        ("highdim-time.svg", "Reducer time"),
        ("buryatia-time.svg", "Buryatia"),
    ):
        if phrase not in read(figure).decode("utf-8"):
            raise ValueError("figure content differs: " + figure)

    systems = rows("data/systems.csv")
    if len(systems) != 10:
        raise ValueError("published-system inventory differs")
    stages = rows("data/finite-v-stages.csv")
    if len(stages) != 30:
        raise ValueError("finite-vertex stage inventory differs")
    terminal = rows("data/finite-v-terminal-quality.csv")
    if len(terminal) != 4 or any(row["kalev_matches_sequential"] != "true" for row in terminal):
        raise ValueError("finite-vertex terminal quality differs")
    if any(float(row["max_support_difference"]) != 0.0 for row in terminal):
        raise ValueError("finite-vertex terminal support differs")
    buryatia = rows("data/buryatia-end-to-end.csv")
    if len(buryatia) != 5:
        raise ValueError("Buryatia method inventory differs")
    if (
        next(row for row in buryatia if row["method"] == "legacy-kalev")["terminal_vertices"]
        != "756"
    ):
        raise ValueError("Buryatia Kalev vertex count differs")
    if next(row for row in buryatia if row["method"] == "lp")["terminal_vertices"] != "16384":
        raise ValueError("Buryatia LP vertex count differs")
    four = rows("data/four-state-corners.csv")
    if len(four) != 2 or any(
        float(row["max_support_difference_vs_generator"]) > 1e-12 for row in four
    ):
        raise ValueError("four-state quality differs")
    high = rows("data/highdim-witnesses.csv")
    if len(high) != 3 or any(float(row["max_support_difference"]) != 0.0 for row in high):
        raise ValueError("high-dimensional witness quality differs")
    limit = rows("data/highdim-16d-limit.csv")
    if len(limit) != 3 or any(row["status"] != "pivot budget exhausted" for row in limit):
        raise ValueError("16-state limit record differs")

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
        "systems": len(systems),
        "finite_v_stages": len(stages),
        "buryatia_methods": len(buryatia),
        "highdim_rows": len(high),
        "manifest_files": len(listed),
        "status": "ok",
    }


if __name__ == "__main__":
    print(json.dumps(check(), sort_keys=True))
