"""Project adapter for catalogues with one print-ready solid per design."""
import argparse
from pathlib import Path
import sys

import trimesh

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "components/print_profiles"))
from print_projects import publish_print_projects, slice_print_projects
from print_project_readmes import update_print_links
from project_summary import SummaryPlate


def main(**kwargs):
    kwargs.setdefault("filter", "")
    kwargs.setdefault("slice_profiles", False)
    plates = []
    # Replace this list reader with the project's active populate definitions if needed.
    for part_id in (ROOT / "parts_source/catalogue.txt").read_text(encoding="utf-8").splitlines():
        if not part_id or kwargs["filter"] not in part_id:
            continue
        source = Path("parts") / part_id / "3dpr.stl"
        mesh = trimesh.load_mesh(ROOT / source)
        if mesh.body_count != 1:
            raise ValueError(f"Map the separate physical pieces and quantities for {part_id} in working_3mf.py")
        name = part_id.replace("_", " ")
        plates.append(SummaryPlate(
            part_id=part_id,
            name=name,
            pieces=[(name, mesh)],
            source_stls=[source.as_posix()],
            notes="Print one copy in its supplied orientation.",
        ))
    indexes = publish_print_projects(
        repo_root=ROOT, title=ROOT.name.replace("_", " "), plates=plates,
        template=ROOT / "source_file/print_profiles/default.3mf", full_catalogue=not kwargs["filter"],
    )
    if kwargs["slice_profiles"]:
        slice_print_projects(indexes)
    update_print_links(ROOT, indexes)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="")
    parser.add_argument("--slice", action="store_true", dest="slice_profiles")
    main(**vars(parser.parse_args()))
