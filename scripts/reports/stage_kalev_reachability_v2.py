#!/usr/bin/env python3
"""Validate and stage the Kalev reachability canonicalization follow-up bundle."""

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
REPORT_ID = "kalev-reachability-canonicalized-20261204-v1"
SCHEMA = "csl.kalev-reachability.canonicalized.publication/1"
SOURCE_COMMIT = "d166cea0"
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
        raise ValueError("unsupported Kalev canonicalization schema")
    if manifest.get("report_id") != REPORT_ID or manifest.get("milestone") != 1:
        raise ValueError("Kalev canonicalization identity differs")
    if manifest.get("source_commit") != SOURCE_COMMIT:
        raise ValueError("Kalev canonicalization source commit differs")
    if not isinstance(manifest.get("files"), dict) or not manifest["files"]:
        raise ValueError("Kalev canonicalization manifest files must be nonempty")
    return manifest


def validate(source: Path) -> dict:
    source = Path(source)
    if source.is_symlink() or not source.is_dir() or source.name != REPORT_ID:
        raise ValueError("Kalev canonicalization source differs")
    manifest = load_manifest(source)
    listed = manifest["files"]
    if not REQUIRED <= set(listed):
        raise ValueError("Kalev canonicalization manifest is missing required files")
    actual = {
        path.relative_to(source).as_posix()
        for path in source.rglob("*")
        if path.is_file() and path.name != ZIP_NAME
    }
    if actual != set(listed) | {"manifest.json", "SHA256SUMS"}:
        raise ValueError("Kalev canonicalization inventory differs")
    for path in source.rglob("*"):
        if path.is_symlink():
            raise ValueError("symlink in Kalev canonicalization bundle")
    for name, expected in listed.items():
        if digest(read_regular(source, name)) != expected:
            raise ValueError("Kalev canonicalization hash mismatch: " + name)
    sums = {}
    for line in read_regular(source, "SHA256SUMS").decode("ascii").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if match is None:
            raise ValueError("malformed Kalev canonicalization SHA256SUMS")
        value, name = match.groups()
        safe_name(name)
        sums[name] = value
    if set(sums) != set(listed) | {"manifest.json"}:
        raise ValueError("Kalev canonicalization SHA256SUMS inventory differs")
    if any(sums[name] != listed[name] for name in listed):
        raise ValueError("Kalev canonicalization SHA256SUMS mismatch")
    if sums["manifest.json"] != digest(read_regular(source, "manifest.json")):
        raise ValueError("Kalev canonicalization manifest hash mismatch")

    index = read_regular(source, "index.html")
    for phrase in (
        b"Milestone 1",
        b"Canonicalization resolves",
        b"Normalization study",
        b"Evidence limits",
    ):
        if phrase not in index:
            raise ValueError("Kalev canonicalization report does not disclose: " + phrase.decode())

    def rows(name: str) -> list[dict[str, str]]:
        return list(csv.DictReader(io.StringIO(read_regular(source, name).decode("utf-8"))))

    resolution = rows("data/16d-resolution.csv")
    finite = rows("data/finite-v-dedup.csv")
    buryatia = rows("data/buryatia-dedup.csv")
    normalization = rows("data/normalization-study.csv")
    if len(resolution) != 5 or len(finite) != 4 or len(buryatia) != 5 or len(normalization) != 11:
        raise ValueError("Kalev canonicalization tables differ")
    if next(row for row in resolution if row["variant"] == "dedup")["retained_vertices"] != "762":
        raise ValueError("Kalev 16-state dedup result differs")
    if (
        next(row for row in buryatia if row["method"] == "legacy-kalev")["terminal_vertices"]
        != "756"
    ):
        raise ValueError("Kalev Buryatia result differs")

    archive_path = source / ZIP_NAME
    if archive_path.is_symlink() or not archive_path.is_file():
        raise ValueError("Kalev canonicalization ZIP is missing")
    expected_members = {
        f"{REPORT_ID}/{name}" for name in set(listed) | {"manifest.json", "SHA256SUMS"}
    }
    with zipfile.ZipFile(archive_path) as archive:
        names = [item.filename for item in archive.infolist()]
        if len(names) != len(set(names)) or set(names) != expected_members:
            raise ValueError("Kalev canonicalization ZIP inventory differs")
        if archive.testzip() is not None:
            raise ValueError("Kalev canonicalization ZIP has a CRC failure")
        for name in expected_members:
            relative = name[len(REPORT_ID) + 1 :]
            safe_name(relative)
            if archive.read(name) != read_regular(source, relative):
                raise ValueError("Kalev canonicalization ZIP content differs")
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
        raise ValueError("Kalev canonicalization route must be staged into a fresh site")
    index_path = site_dir / "index.html"
    index = index_path.read_text(encoding="utf-8")
    if index.count("</ul>") != 1 or REPORT_ID in index:
        raise ValueError("algorithm report index insertion point differs")
    link = (
        f'<li><a href="{escape(REPORT_ID)}/index.html">'
        f"Kalev reachability milestone 1 · canonicalized follow-up</a>"
        f' · <a href="{escape(REPORT_ID)}/16d-resolution.svg">16-state figure</a>'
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
