from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from typing import Any, cast

from scripts.reports import stage_kalev_hull

ROOT = Path(__file__).resolve().parents[2]
BUNDLE = ROOT / "reports/algorithm-results/kalev-hull-reducer-20261202-v1"


class KalevHullBundleTests(unittest.TestCase):
    def test_saved_bundle_manifest_hashes_and_contract(self) -> None:
        checked = stage_kalev_hull.validate(BUNDLE)
        self.assertEqual(checked["manifest"]["report_id"], stage_kalev_hull.REPORT_ID)
        self.assertEqual(
            checked["manifest"]["source_commit"], "9afd7ac5cc5c1c44d0d73eeff9fcf81b5df98e2b"
        )
        self.assertIn("index.html", checked["files"])
        self.assertIn("kalev-example-2d.svg", checked["files"])
        self.assertIn("datasets/d3-simplex-shuffled-n96-s4954169985132507243.csv", checked["files"])

    def test_saved_renderer_matches_committed_report(self) -> None:
        namespace: dict[str, object] = {"__name__": "kalev_render"}
        exec(
            compile((BUNDLE / "render_saved.py").read_text(), "render_saved.py", "exec"), namespace
        )
        rendered = cast(Any, namespace["render"])(BUNDLE)
        self.assertEqual((BUNDLE / "index.html").read_bytes(), rendered["index.html"])
        self.assertEqual(
            (BUNDLE / "kalev-example-2d.svg").read_bytes(), rendered["kalev-example-2d.svg"]
        )
        self.assertEqual(
            (BUNDLE / "timing-comparison.svg").read_bytes(), rendered["timing-comparison.svg"]
        )

    def test_stage_requires_a_fresh_site_and_inserts_one_link(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            site = Path(temporary) / "site"
            site.mkdir()
            (site / "index.html").write_text(
                '<!doctype html><html lang="en"><body><ul><li>existing</li></ul></body></html>',
                encoding="utf-8",
            )
            route = stage_kalev_hull.stage(BUNDLE, site)
            self.assertEqual(route, stage_kalev_hull.REPORT_ID)
            self.assertTrue((site / route / "index.html").is_file())
            self.assertTrue((site / route / (route + ".zip")).is_file())
            index = (site / "index.html").read_text(encoding="utf-8")
            self.assertIn(f'href="{route}/index.html"', index)
            self.assertIn(f'href="{route}/{route}.zip"', index)
            with self.assertRaises(ValueError):
                stage_kalev_hull.stage(BUNDLE, site)


if __name__ == "__main__":
    unittest.main()
