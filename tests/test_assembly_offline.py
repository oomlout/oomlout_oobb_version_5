"""Run with python -m unittest tests.test_assembly_offline."""
import base64
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

import pymupdf
from presentation.scripts.assembly_offline import publish_offline_guide

SCRIPTS = Path(__file__).resolve().parents[1] / "presentation" / "scripts"


class OfflineGuideTest(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        self.pdf = self.root / "assembly_instructions.pdf"
        self.cut = self.root / "cutting.pdf"
        self.csv = self.root / "cut_list.csv"
        self.csv.write_bytes(b"count,length_mm\r\n2,400\r\n")
        slides = []
        with pymupdf.open() as doc:
            for number, kind in enumerate(("cover", "details", "parts", "cut_list", "cut_sheet",
                                            "instructions", "summary", "back"), 1):
                page = doc.new_page(width=842, height=595)
                page.insert_text((80, 80), kind)
                page.insert_link({"kind": pymupdf.LINK_URI, "from": pymupdf.Rect(80, 64, 160, 80),
                                  "uri": f"https://example.org/{number}"})
                slides.append({
                    "number": number, "id": f"page-{number:02d}", "kind": kind,
                    "label": kind, "steps": [1] if kind == "instructions" else [],
                })
            doc.save(self.pdf)
            doc.select([4])
            doc.save(self.cut)
        self.options = dict(
            pdf=self.pdf, title="A </title> & B", project_url="https://example.org",
            slides=slides, step_count=1, attachments={"Cut sheet": self.cut, "Cut list": self.csv},
            dpi=72,
        )

    def test_downloads_and_order(self):
        self.options["slides"][2]["label"] = "</script> & parts"
        output = publish_offline_guide(**self.options)
        html = output.read_text(encoding="utf8")
        self.assertIn("A &lt;/title&gt; &amp; B", html)
        source = re.search(r'<script id="viewer-data" type="application/json">(.*?)</script>', html)[1]
        data = json.loads(source)
        self.assertEqual(data["slides"][2]["label"], "</script> & parts")
        self.assertEqual(data["start"], "page-01")
        self.assertEqual(len(data["downloads"]), 3)
        for item, path in zip(data["downloads"], (self.pdf, self.cut, self.csv)):
            self.assertEqual(item["name"], path.name)
            self.assertEqual(base64.b64decode(item["base64"], validate=True), path.read_bytes())
        with pymupdf.open(self.pdf) as doc:
            self.assertEqual(len(data["slides"]), len(doc))
            for slide, page in zip(data["slides"], doc):
                self.assertEqual(slide["links"][0]["url"], f"https://example.org/{page.number+1}")
                image = base64.b64decode(data["images"][slide["image"]].split(",")[1])
                self.assertEqual(image, page.get_pixmap(dpi=72).tobytes("png"))

    def test_reject_incomplete_builds(self):
        for override in (dict(step_count=2), dict(slides=self.options["slides"][:-1]),
                         dict(project_url="javascript:void(0)")):
            with self.assertRaises(ValueError):
                publish_offline_guide(**(self.options | override))
        self.options["slides"][2]["number"] = 4
        with self.assertRaises(ValueError):
            publish_offline_guide(**self.options)
        self.csv.write_bytes(b"")
        with self.assertRaisesRegex(ValueError, "Empty attachment"):
            publish_offline_guide(**self.options)
        self.assertFalse(self.pdf.with_suffix(".html").exists())

    def test_vendored_publisher(self):
        subprocess.run([sys.executable, str(SCRIPTS / "adopt_template.py"), str(self.root)],
                       check=True, capture_output=True)
        for path in ("scripts/lib/assembly_offline.py", "templates/assembly_page_viewer.html"):
            self.assertTrue((self.root / "presentation" / path).is_file())
        subprocess.run([sys.executable, "-c",
                        "from presentation.scripts.lib.assembly_offline import viewer_template; "
                        "assert viewer_template().is_file()"], cwd=self.root, check=True)
