#!/usr/bin/env python3
"""Validate and stage the immutable Kalev reachability milestone bundle."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import shutil
import zipfile
from html import escape
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[2]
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
    "data/systems.csv",
    "data/finite-v-stages.csv",
    "data/finite-v-terminal-quality.csv",
    "data/buryatia-end-to-end.csv",
    "data/four-state-corners.csv",
    "data/highdim-witnesses.csv",
    "data/highdim-16d-limit.csv",
}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def safe_name(name: str) -> PurePosixPath:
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


def read_regular(root: Path, name: str) -> bytes:
    safe_name(name)
    path = root.joinpath(*PurePosixPath(name).parts)
    if path.is_symlink() or not path.is_file():
        raise ValueError("missing or unsafe bundle file: " + name)
    if root.resolve() not in path.resolve().parents:
        raise ValueError("bundle path escapes its root: " + name)
    return path.read_bytes()


def load_manifest(source: Path) -> dict:
    manifest = json.loads(read_regular(source, "manifest.json"))
    if manifest.get("schema") != SCHEMA:
        raise ValueError("unsupported Kalev reachability schema")
    if manifest.get("report_id") != REPORT_ID:
        raise ValueError("Kalev reachability identity differs")
    if manifest.get("milestone") != 1:
        raise ValueError("Kalev reachability milestone marker differs")
    commit = str(manifest.get("source_commit", ""))
    if not commit.startswith(SOURCE_COMMIT):
        raise ValueError("Kalev reachability source commit differs")
    listed = manifest.get("files")
    if not isinstance(listed, dict) or not listed:
        raise ValueError("Kalev reachability manifest files must be a nonempty mapping")
    return manifest


def validate(source: Path) -> dict:
    source = Path(source)
    if source.is_symlink() or not source.is_dir():
        raise ValueError("Kalev reachability source must be a regular directory")
    if source.name != REPORT_ID:
        raise ValueError("Kalev reachability source directory name differs")
    manifest = load_manifest(source)
    listed = manifest["files"]
    if not REQUIRED <= set(listed):
        raise ValueError("Kalev reachability manifest is missing required files")
    if not any(name.startswith("data/") for name in listed):
        raise ValueError("Kalev reachability bundle must include data CSVs")
    if not any(name.startswith("source/") for name in listed):
        raise ValueError("Kalev reachability bundle must include its source snapshot")
    if not any(name.startswith("input/") for name in listed):
        raise ValueError("Kalev reachability bundle must include its measurement inputs")

    actual = {
        path.relative_to(source).as_posix()
        for path in source.rglob("*")
        if path.is_file() and path.name != ZIP_NAME
    }
    if actual != set(listed) | {"manifest.json", "SHA256SUMS"}:
        raise ValueError("Kalev reachability bundle inventory differs from manifest")
    for path in source.rglob("*"):
        if path.is_symlink():
            raise ValueError(
                "symlink in Kalev reachability bundle: " + path.relative_to(source).as_posix()
            )
    for name, expected in listed.items():
        if digest(read_regular(source, name)) != expected:
            raise ValueError("Kalev reachability manifest hash mismatch: " + name)

    sums = {}
    for line in read_regular(source, "SHA256SUMS").decode("ascii").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if match is None:
            raise ValueError("malformed Kalev reachability SHA256SUMS")
        value, name = match.groups()
        safe_name(name)
        if name in sums:
            raise ValueError("duplicate Kalev reachability SHA256SUMS entry: " + name)
        sums[name] = value
    if set(sums) != set(listed) | {"manifest.json"}:
        raise ValueError("Kalev reachability SHA256SUMS inventory differs")
    for name, expected in listed.items():
        if sums[name] != expected:
            raise ValueError("Kalev reachability SHA256SUMS hash mismatch: " + name)
    if sums["manifest.json"] != digest(read_regular(source, "manifest.json")):
        raise ValueError("Kalev reachability manifest hash mismatch in SHA256SUMS")

    index = read_regular(source, "index.html")
    if b'lang="en"' not in index:
        raise ValueError("Kalev reachability report is not English HTML")
    for phrase in (b"Milestone 1", b"2,199x", b"Evidence limits", b"Reproduction"):
        if phrase not in index:
            raise ValueError("Kalev reachability report does not disclose: " + phrase.decode())
    for figure, phrase in (
        (b"finite-v-speedup.svg", b"speedup"),
        (b"highdim-time.svg", b"Reducer time"),
        (b"buryatia-time.svg", b"Buryatia"),
    ):
        if phrase not in read_regular(source, figure.decode()):
            raise ValueError("Kalev reachability figure content differs: " + figure.decode())

    def rows(name: str) -> list[dict[str, str]]:
        return list(csv.DictReader(io.StringIO(read_regular(source, name).decode("utf-8"))))

    systems = rows("data/systems.csv")
    stages = rows("data/finite-v-stages.csv")
    terminal = rows("data/finite-v-terminal-quality.csv")
    buryatia = rows("data/buryatia-end-to-end.csv")
    highdim = rows("data/highdim-witnesses.csv")
    limit = rows("data/highdim-16d-limit.csv")
    if len(systems) != 10 or len(stages) != 30 or len(terminal) != 4:
        raise ValueError("Kalev reachability finite-vertex tables differ")
    if any(row["kalev_matches_sequential"] != "true" for row in terminal):
        raise ValueError("Kalev does not match the sequential terminal hull")
    if len(buryatia) != 5:
        raise ValueError("Kalev reachability Buryatia table differs")
    kalev = next(row for row in buryatia if row["method"] == "legacy-kalev")
    if kalev["terminal_vertices"] != "756":
        raise ValueError("Kalev Buryatia retained-vertex count differs")
    if len(highdim) != 3 or any(row["status"] != "complete" for row in highdim):
        raise ValueError("Kalev reachability high-dimensional table differs")
    if len(limit) != 3 or any(row["status"] != "pivot budget exhausted" for row in limit):
        raise ValueError("Kalev reachability 16-state limit table differs")

    archive_path = source / ZIP_NAME
    if archive_path.is_symlink() or not archive_path.is_file():
        raise ValueError("Kalev reachability offline ZIP is missing")
    expected_members = {
        f"{REPORT_ID}/{name}" for name in set(listed) | {"manifest.json", "SHA256SUMS"}
    }
    with zipfile.ZipFile(archive_path) as archive:
        names = [item.filename for item in archive.infolist()]
        if len(names) != len(set(names)) or set(names) != expected_members:
            raise ValueError("Kalev reachability offline ZIP inventory differs")
        if archive.testzip() is not None:
            raise ValueError("Kalev reachability offline ZIP has a CRC failure")
        for name in expected_members:
            relative = name[len(REPORT_ID) + 1 :]
            safe_name(relative)
            if archive.read(name) != read_regular(source, relative):
                raise ValueError("Kalev reachability offline ZIP content differs: " + relative)

    return {
        "manifest": manifest,
        "files": {name: read_regular(source, name) for name in listed},
        "zip_bytes": archive_path.read_bytes(),
    }


def stage(source: Path, site_dir: Path) -> str:
    checked = validate(source)
    source = Path(source)
    site_dir = Path(site_dir)
    destination = site_dir / REPORT_ID
    if not site_dir.is_dir() or site_dir.is_symlink() or destination.exists():
        raise ValueError("Kalev reachability route must be staged into a fresh site directory")
    index_path = site_dir / "index.html"
    index = index_path.read_text(encoding="utf-8")
    if index.count("</ul>") != 1 or REPORT_ID in index:
        raise ValueError("algorithm report index insertion point differs")
    link = (
        f'<li><a href="{escape(REPORT_ID)}/index.html">'
        "Kalev reachability milestone 1</a>"
        f' · <a href="{escape(REPORT_ID)}/finite-v-speedup.svg">Speedup figure</a>'
        f' · <a href="{escape(REPORT_ID)}/{escape(ZIP_NAME)}">Offline bundle</a></li>'
    )
    destination.mkdir()
    try:
        for name in sorted(checked["files"]):
            path = destination.joinpath(*PurePosixPath(name).parts)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(checked["files"][name])
        destination.joinpath("manifest.json").write_bytes((source / "manifest.json").read_bytes())
        destination.joinpath("SHA256SUMS").write_bytes((source / "SHA256SUMS").read_bytes())
        destination.joinpath(ZIP_NAME).write_bytes(checked["zip_bytes"])
    except Exception:
        shutil.rmtree(destination, ignore_errors=True)
        raise
    index_path.write_text(index.replace("</ul>", link + "</ul>"), encoding="utf-8")
    return REPORT_ID


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--site", type=Path, required=True)
    args = parser.parse_args()
    print(stage(args.source, args.site))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
