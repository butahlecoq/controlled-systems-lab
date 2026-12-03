from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from typing import Any, cast

from scripts.reports import stage_kalev_reachability

ROOT = Path(__file__).resolve().parents[2]
BUNDLE = ROOT / "reports/algorithm-results/kalev-reachability-milestone-1-20261203-v1"


class KalevReachabilityBundleTests(unittest.TestCase):
    def test_saved_bundle_manifest_hashes_and_contract(self) -> None:
        checked = stage_kalev_reachability.validate(BUNDLE)
        self.assertEqual(checked["manifest"]["report_id"], stage_kalev_reachability.REPORT_ID)
        self.assertEqual(checked["manifest"]["milestone"], 1)
        self.assertTrue(
            checked["manifest"]["source_commit"].startswith(stage_kalev_reachability.SOURCE_COMMIT)
        )
        self.assertIn("index.html", checked["files"])
        self.assertIn("data/finite-v-stages.csv", checked["files"])
        self.assertIn("finite-v-speedup.svg", checked["files"])
        self.assertIn("source/src/geometry/legacy_kalev_hull.cpp", checked["files"])

    def test_saved_renderer_matches_committed_report(self) -> None:
        namespace: dict[str, object] = {
            "__name__": "kalev_reachability_render",
            "__file__": str(BUNDLE / "render_saved.py"),
        }
        exec(
            compile((BUNDLE / "render_saved.py").read_text(), "render_saved.py", "exec"), namespace
        )
        rendered = cast(Any, namespace["render"])()
        self.assertEqual((BUNDLE / "index.html").read_bytes(), rendered["index.html"])
        for figure in (
            "finite-v-speedup.svg",
            "highdim-time.svg",
            "buryatia-time.svg",
        ):
            self.assertEqual((BUNDLE / figure).read_bytes(), rendered[figure])

    def test_stage_requires_a_fresh_site_and_inserts_one_link(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            site = Path(temporary) / "site"
            site.mkdir()
            (site / "index.html").write_text(
                '<!doctype html><html lang="en"><body><ul><li>existing</li></ul></body></html>',
                encoding="utf-8",
            )
            route = stage_kalev_reachability.stage(BUNDLE, site)
            self.assertEqual(route, stage_kalev_reachability.REPORT_ID)
            self.assertTrue((site / route / "index.html").is_file())
            self.assertTrue((site / route / (route + ".zip")).is_file())
            index = (site / "index.html").read_text(encoding="utf-8")
            self.assertIn(f'href="{route}/index.html"', index)
            self.assertIn(f'href="{route}/{route}.zip"', index)
            with self.assertRaises(ValueError):
                stage_kalev_reachability.stage(BUNDLE, site)


if __name__ == "__main__":
    unittest.main()
