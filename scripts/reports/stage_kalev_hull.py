#!/usr/bin/env python3
"""Validate and stage the immutable saved Kalev hull-reducer report bundle."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import shutil
import zipfile
from html import escape
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[2]
REPORT_ID = "kalev-hull-reducer-20261202-v1"
SCHEMA = "csl.kalev-hull.publication/1"
SOURCE_COMMIT = "9afd7ac5cc5c1c44d0d73eeff9fcf81b5df98e2b"
ZIP_NAME = REPORT_ID + ".zip"
REQUIRED = {
    "index.html",
    "kalev-example-2d.svg",
    "timing-comparison.svg",
    "raw_results.csv",
    "summary.csv",
    "datasets.csv",
    "report.md",
    "provenance.json",
    "offline_check.py",
    "render_saved.py",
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
        raise ValueError("unsupported Kalev report schema")
    if manifest.get("report_id") != REPORT_ID:
        raise ValueError("Kalev report identity differs")
    if manifest.get("source_commit") != SOURCE_COMMIT:
        raise ValueError("Kalev source commit differs")
    if not re.fullmatch(r"[0-9a-f]{40}", manifest["source_commit"]):
        raise ValueError("Kalev source commit is not a full SHA-1")
    listed = manifest.get("files")
    if not isinstance(listed, dict) or not listed:
        raise ValueError("Kalev manifest files must be a nonempty mapping")
    return manifest


def validate(source: Path) -> dict:
    source = Path(source)
    if source.is_symlink() or not source.is_dir():
        raise ValueError("Kalev source must be a regular directory")
    if source.name != REPORT_ID:
        raise ValueError("Kalev source directory name differs")
    manifest = load_manifest(source)
    listed = manifest["files"]
    if not REQUIRED <= set(listed):
        raise ValueError("Kalev manifest is missing required report files")
    if not any(name.startswith("datasets/") for name in listed):
        raise ValueError("Kalev manifest must include dataset CSVs")
    if not any(name.startswith("source/") for name in listed):
        raise ValueError("Kalev manifest must include its source snapshot")
    if not any(name.startswith("input/") for name in listed):
        raise ValueError("Kalev manifest must include its measurement commands")

    actual = {
        path.relative_to(source).as_posix()
        for path in source.rglob("*")
        if path.is_file() and path.name != ZIP_NAME
    }
    if actual != set(listed) | {"manifest.json", "SHA256SUMS"}:
        raise ValueError("Kalev bundle inventory differs from manifest")
    for path in source.rglob("*"):
        if path.is_symlink():
            raise ValueError("symlink in Kalev bundle: " + path.relative_to(source).as_posix())
    for name, expected in listed.items():
        if digest(read_regular(source, name)) != expected:
            raise ValueError("Kalev manifest hash mismatch: " + name)
    sums = {}
    for line in read_regular(source, "SHA256SUMS").decode("ascii").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if match is None:
            raise ValueError("malformed Kalev SHA256SUMS")
        value, name = match.groups()
        safe_name(name)
        if name in sums:
            raise ValueError("duplicate Kalev SHA256SUMS entry: " + name)
        sums[name] = value
    if set(sums) != set(listed) | {"manifest.json"}:
        raise ValueError("Kalev SHA256SUMS inventory differs")
    for name, expected in listed.items():
        if sums[name] != expected:
            raise ValueError("Kalev SHA256SUMS hash mismatch: " + name)
    if sums["manifest.json"] != digest(read_regular(source, "manifest.json")):
        raise ValueError("Kalev manifest hash mismatch in SHA256SUMS")

    index = read_regular(source, "index.html")
    if b'lang="en"' not in index:
        raise ValueError("Kalev report is not English HTML")
    for phrase in (b"not a formal exactness certificate", b"Evidence limits", b"Reproduction"):
        if phrase not in index:
            raise ValueError("Kalev report does not disclose: " + phrase.decode())
    if b"Kalev" not in read_regular(source, "kalev-example-2d.svg"):
        raise ValueError("Kalev 2D illustration does not name the method")

    archive_path = source / ZIP_NAME
    if archive_path.is_symlink() or not archive_path.is_file():
        raise ValueError("Kalev offline ZIP is missing")
    expected_members = {
        f"{REPORT_ID}/{name}" for name in set(listed) | {"manifest.json", "SHA256SUMS"}
    }
    with zipfile.ZipFile(archive_path) as archive:
        names = [item.filename for item in archive.infolist()]
        if len(names) != len(set(names)) or set(names) != expected_members:
            raise ValueError("Kalev offline ZIP inventory differs")
        if archive.testzip() is not None:
            raise ValueError("Kalev offline ZIP has a CRC failure")
        for name in expected_members:
            relative = name[len(REPORT_ID) + 1 :]
            safe_name(relative)
            if archive.read(name) != read_regular(source, relative):
                raise ValueError("Kalev offline ZIP content differs: " + relative)

    def rows(name: str) -> list[dict[str, str]]:
        with source.joinpath(*PurePosixPath(name).parts).open(
            newline="", encoding="utf-8"
        ) as stream:
            return list(csv.DictReader(stream))

    final = rows("summary.csv")
    final_raw = rows("raw_results.csv")
    native = rows("native/summary.csv")
    epsilon = rows("epsilon/summary.csv")
    if len(final) != 360 or len(final_raw) != 1080:
        raise ValueError("Kalev final matrix dimensions differ")
    if len(native) != 1260 or len(epsilon) != 1260:
        raise ValueError("Kalev integrated matrix dimensions differ")
    kalev = [row for row in final if row["algorithm"] == "legacy-kalev"]
    if len(kalev) != 90 or any(
        int(row["minimal"]) != 1
        or int(row["missing_extremes"]) != 0
        or int(row["extra_retained"]) != 0
        or int(row["duplicate_retained"]) != 0
        for row in kalev
    ):
        raise ValueError("Kalev does not satisfy its saved 90/90 minimal contract")
    if sum(int(row["minimal"]) for row in epsilon) != 1260:
        raise ValueError("Kalev epsilon matrix is not minimal on all rows")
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
        raise ValueError("Kalev route must be staged into a fresh site directory")
    index_path = site_dir / "index.html"
    index = index_path.read_text(encoding="utf-8")
    if index.count("</ul>") != 1 or REPORT_ID in index:
        raise ValueError("algorithm report index insertion point differs")
    link = (
        f'<li><a href="{escape(REPORT_ID)}/index.html">Kalev approximate hull reducer benchmark</a>'
        f' · <a href="{escape(REPORT_ID)}/kalev-example-2d.svg">2D regression</a>'
        f' · <a href="{escape(REPORT_ID)}/timing-comparison.svg">Timing figure</a>'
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
