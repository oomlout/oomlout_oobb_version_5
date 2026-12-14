"""Build editable P1S projects for a materialized OOBB catalogue."""
import argparse
import json
from pathlib import Path
import sys
from zipfile import ZipFile

import trimesh
import yaml

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "components/print_profiles"))
from print_projects import publish_print_projects, slice_print_projects
from project_summary import SummaryPlate, arrange, xy

from catalogue import config, records


def printer_limits(template):
    with ZipFile(template) as project:
        printer = json.loads(project.read("Metadata/project_settings.config"))
    corners = xy(printer["printable_area"])
    bed = corners.max(axis=0) - corners.min(axis=0)
    excluded = [(p.min(axis=0), p.max(axis=0))
                for p in xy(printer.get("bed_exclude_area", [])).reshape(-1, 4, 2)]
    return bed, excluded, float(printer["printable_height"])


def main(**kwargs):
    kwargs.setdefault("filter", "")
    kwargs.setdefault("slice_profiles", False)
    settings = config(ROOT)
    filename = "3dpr_solidcraft.stl" if settings.get("native_primary") else "3dpr.stl"
    template = ROOT / "source_file/print_profiles/default.3mf"
    limits = printer_limits(template)
    allow_exclusions = settings.get("report_incompatible_p1s_parts", False)
    plates = []
    excluded = []
    for folder, record in records(ROOT):
        identity = record["id"]
        if not record.get("oobb_details") or kwargs["filter"] not in identity:
            continue
        source = folder / filename
        relative_source = source.relative_to(ROOT).as_posix()
        mesh = trimesh.load_mesh(source)
        label = record.get("name_proper") or identity.replace("_", " ")
        pieces = [(label, mesh)]
        try:
            if mesh.body_count != 1 or not mesh.is_volume:
                raise ValueError("Production STL requires a closed, single-piece mesh")
            arrange(pieces, *limits)
        except ValueError as error:
            if not allow_exclusions:
                raise ValueError(f"{identity}: {error}") from error
            excluded.append({"part_id": identity, "source_stl": relative_source,
                             "extents_mm": mesh.extents.round(3).tolist(), "reason": str(error)})
            print(f"Review {identity}: {error}", flush=True)
            continue
        plates.append(SummaryPlate(
            part_id=identity, name=label, pieces=pieces,
            source_stls=[relative_source],
            notes="Print one copy in the supplied production orientation.",
        ))
    indexes = publish_print_projects(
        plates=plates, template=template,
        repo_root=ROOT, title=settings["title"], description=settings["summary"],
        full_catalogue=not kwargs["filter"],
    )
    if kwargs["slice_profiles"]:
        slice_print_projects(indexes)
    if allow_exclusions and not kwargs["filter"]:
        report = ROOT / "output/main/p1s_compatibility.yaml"
        report.write_text(yaml.safe_dump({"included": len(plates), "requires_review": excluded},
                                         sort_keys=False), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="")
    parser.add_argument("--slice", action="store_true", dest="slice_profiles")
    main(**vars(parser.parse_args()))
