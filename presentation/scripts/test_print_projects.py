"""Regression checks for scope, pagination, atomic staging and repeatable output."""
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import unittest

import trimesh
import yaml

from project_summary import SummaryPlate
from print_projects import publish_print_projects


class PrintProjectTests(unittest.TestCase):
    def test_catalogue_and_part_pagination(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            template = root / "default.3mf"
            shutil.copyfile(Path(__file__).resolve().parents[1] / "templates/p1s-default.3mf", template)
            cube = trimesh.creation.box(extents=(8, 8, 8))
            cube.export(root / "cube.stl")
            plates = []
            for number in range(11):
                part_id = "alpha" if number < 10 else "beta"
                plates.append(SummaryPlate(part_id, f"Plate {number+1}", [("Cube", cube)], ["cube.stl"],
                                          "Print one cube.", filaments=[2]))
            settings = dict(template=template, repo_root=root, title="Test catalogue")
            publish_print_projects(plates=plates, **settings)
            out = root / "output"
            main = out / "main/plates.yaml"
            original = main.read_bytes()
            index = yaml.safe_load(original)
            self.assertEqual([len(v["plates"]) for v in index["files"]], [9, 2])
            self.assertEqual(index["files"][1]["plates"][0]["plate"], 1)
            self.assertEqual(index["files"][1]["plates"][0]["catalogue_plate"], 10)
            self.assertEqual(index["makerworld"]["filaments"][0]["slot"], 2)
            self.assertEqual(len(yaml.safe_load((out/"alpha_main/plates.yaml").read_bytes())["files"]), 2)
            publish_print_projects(plates=plates, **settings)
            self.assertEqual(main.read_bytes(), original)
            publish_print_projects(plates=plates[:1], full_catalogue=False, **settings)
            self.assertEqual(main.read_bytes(), original)
            self.assertFalse((out/"alpha_main/working_2.3mf").exists())
            plates[-1].source_stls = ["missing.stl"]
            with self.assertRaises(ValueError):
                publish_print_projects(plates=plates, **settings)
            self.assertEqual(main.read_bytes(), original)
            self.assertFalse((out/"alpha_main/working_2.3mf").exists())
            keep = out/"beta_main/local.txt"
            keep.write_text("user notes")
            publish_print_projects(plates=plates[:1], **settings)
            self.assertEqual(keep.read_text(), "user notes")
            self.assertFalse((out/"beta_main/working.3mf").exists())
            self.assertFalse((out/"main/working_2.3mf").exists())
