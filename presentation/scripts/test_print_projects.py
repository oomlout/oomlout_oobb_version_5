"""Regression checks for scope, pagination, atomic staging and repeatable output."""
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import unittest

import trimesh
import yaml

from project_summary import SummaryPlate, publish_summary
from print_projects import publish_print_projects
from print_project_readmes import update_print_links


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
            self.assertNotIn("category", index["makerworld"])
            self.assertNotIn("field_inputs", index["makerworld"])
            readme = main.with_name("README.md")
            text = readme.read_text(encoding="utf-8")
            self.assertIn("[working_2.3mf](working_2.3mf)", text)
            self.assertIn("| 1 | [Plate 10](../../parts/alpha) | 1 | Print one cube. |", text)
            self.assertIn("[Plate details (YAML)](plates.yaml)", text)
            self.assertNotIn("cube.stl", text)
            self.assertNotIn("MakerWorld", text)
            readme.write_text("Project notes.\n\n" + text, encoding="utf-8")
            part = root / "parts" / "alpha"
            part_data = yaml.safe_load((part/"plates.yaml").read_bytes())
            self.assertEqual(len(part_data["files"]), 2)
            self.assertEqual(part_data["print_setup"]["filaments"][0]["slot"], 2)
            self.assertNotIn("makerworld", part_data)
            self.assertNotIn("description", part_data)
            publish_print_projects(plates=plates, **settings)
            self.assertEqual(main.read_bytes(), original)
            self.assertEqual(readme.read_text(encoding="utf-8"), "Project notes.\n\n" + text)

            # First rebuild from the former per-design directory.
            legacy = out / "alpha_main"
            part.rename(legacy)
            index_path = legacy / "plates.yaml"
            index = yaml.safe_load(index_path.read_bytes())
            index["slice_validation"] = [
                dict(file=f["file"], sha256=f["sha256"], slicer="Test slicer",
                     plates=[dict(warnings="") for p in f["plates"]])
                for f in index["files"]
            ]
            index_path.write_text(yaml.safe_dump(index))
            (legacy/"local.txt").write_text("user notes")
            publish_print_projects(plates=plates[:10], full_catalogue=False, **settings)
            self.assertEqual(yaml.safe_load((part/"plates.yaml").read_bytes())["slice_validation"],
                             index["slice_validation"])
            self.assertFalse((legacy/"plates.yaml").exists())
            self.assertFalse((legacy/"working.3mf").exists())
            self.assertEqual((legacy/"local.txt").read_text(), "user notes")

            part_readme = part / "README.md"
            part_readme.write_text("# Test design\n\n## Details\n\nDesign note.\n\n## Assembly\n\nFit the cube.\n",
                                   encoding="utf-8")
            update_print_links(root, [part/"plates.yaml"])
            text = part_readme.read_text(encoding="utf-8")
            self.assertLess(text.index("## Parts"), text.index("### Print plates"))
            self.assertLess(text.index("### Print plates"), text.index("## Assembly"))
            self.assertIn("Design note.", text)
            self.assertIn("Fit the cube.", text)
            self.assertIn("0.4 mm nozzle · PLA", text)
            self.assertIn("[working.3mf](working.3mf)", text)
            self.assertNotIn("Filament slot", text)
            self.assertNotIn("slice verification", text)
            update_print_links(root, [part/"plates.yaml"])
            self.assertEqual(part_readme.read_text(encoding="utf-8"), text)

            publish_print_projects(plates=plates[:1], full_catalogue=False, **settings)
            self.assertEqual(main.read_bytes(), original)
            self.assertFalse((part/"working_2.3mf").exists())
            plates[-1].source_stls = ["missing.stl"]
            with self.assertRaises(ValueError):
                publish_print_projects(plates=plates, **settings)
            self.assertEqual(main.read_bytes(), original)
            self.assertFalse((part/"working_2.3mf").exists())
            keep = root/"parts/beta/local.txt"
            keep.write_text("user notes")
            publish_print_projects(plates=plates[:1], **settings)
            self.assertEqual(keep.read_text(), "user notes")
            self.assertFalse((root/"parts/beta/working.3mf").exists())
            self.assertFalse((out/"main/working_2.3mf").exists())

            kit = root/"parts/beta/working.3mf"
            kit.write_bytes(b"existing part kit")
            with self.assertRaises(FileExistsError):
                publish_print_projects(plates=plates[1:2] + [
                    SummaryPlate("beta", "Replacement", [("Cube", cube)], ["cube.stl"], "Print one cube.")
                ], **settings)
            self.assertEqual(kit.read_bytes(), b"existing part kit")

    def test_standalone_summary_defaults_to_main(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            template = Path(__file__).resolve().parents[1] / "templates/p1s-default.3mf"
            cube = trimesh.creation.box(extents=(8, 8, 8))
            cube.export(root / "cube.stl")
            plate = SummaryPlate("cube", "Cube", [("Cube", cube)], ["cube.stl"], "Print one cube.")
            publish_summary(plates=[plate], template=template, title="Test catalogue", repo_root=root)
            main = root / "output/main"
            self.assertTrue((main / "working.3mf").is_file())
            self.assertIn("## Plates by file", (main / "README.md").read_text(encoding="utf-8"))
            index = yaml.safe_load((main / "plates.yaml").read_bytes())
            self.assertEqual(index["makerworld"]["print_profiles"][0]["file"], "working.3mf")
