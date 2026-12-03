from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from typing import Any, cast

from scripts.reports import stage_kalev_reachability_v2

ROOT = Path(__file__).resolve().parents[2]
BUNDLE = ROOT / "reports/algorithm-results/kalev-reachability-canonicalized-20261204-v1"


class KalevReachabilityV2BundleTests(unittest.TestCase):
    def test_saved_bundle_manifest_hashes_and_contract(self) -> None:
        checked = stage_kalev_reachability_v2.validate(BUNDLE)
        self.assertEqual(checked["manifest"]["report_id"], stage_kalev_reachability_v2.REPORT_ID)
        self.assertEqual(checked["manifest"]["milestone"], 1)
        self.assertEqual(
            checked["manifest"]["source_commit"], stage_kalev_reachability_v2.SOURCE_COMMIT
        )
        self.assertIn("index.html", checked["files"])
        self.assertIn("data/16d-resolution.csv", checked["files"])
        self.assertIn("16d-resolution.svg", checked["files"])

    def test_saved_renderer_matches_committed_report(self) -> None:
        namespace: dict[str, object] = {
            "__name__": "kalev_reachability_v2_render",
            "__file__": str(BUNDLE / "render_saved.py"),
        }
        exec(
            compile((BUNDLE / "render_saved.py").read_text(), "render_saved.py", "exec"), namespace
        )
        rendered = cast(Any, namespace["render"])()
        self.assertEqual((BUNDLE / "index.html").read_bytes(), rendered["index.html"])
        for figure in ("16d-resolution.svg", "dedup-impact.svg"):
            self.assertEqual((BUNDLE / figure).read_bytes(), rendered[figure])

    def test_stage_requires_a_fresh_site_and_inserts_one_link(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            site = Path(temporary) / "site"
            site.mkdir()
            (site / "index.html").write_text(
                '<!doctype html><html lang="en"><body><ul><li>existing</li></ul></body></html>',
                encoding="utf-8",
            )
            route = stage_kalev_reachability_v2.stage(BUNDLE, site)
            self.assertEqual(route, stage_kalev_reachability_v2.REPORT_ID)
            self.assertTrue((site / route / "index.html").is_file())
            self.assertTrue((site / route / (route + ".zip")).is_file())
            index = (site / "index.html").read_text(encoding="utf-8")
            self.assertIn(f'href="{route}/index.html"', index)
            self.assertIn(f'href="{route}/{route}.zip"', index)
            with self.assertRaises(ValueError):
                stage_kalev_reachability_v2.stage(BUNDLE, site)


if __name__ == "__main__":
    unittest.main()
