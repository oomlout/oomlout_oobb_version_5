"""Present the plate index as download links, print settings and plate tables."""
import os
from pathlib import Path
import re
from urllib.parse import quote

import yaml


START = "<!-- oobb-print-projects:start -->"
END = "<!-- oobb-print-projects:end -->"
BLOCK = re.compile(rf"{START}.*?{END}\n?", re.DOTALL)
SECTION = re.compile(r"^## [^\n]+", re.MULTILINE)


def cell(value):
    return " ".join(str(value).split()).replace("|", "\\|").replace("<", "&lt;")


def link(label, path, folder):
    target = Path(os.path.relpath(path, folder)).as_posix()
    return f"[{cell(label)}]({quote(target, safe='/')})"


def table(headers, rows):
    lines = ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |"]
    lines.extend("| " + " | ".join(map(cell, row)) + " |" for row in rows)
    return "\n".join(lines)


def printer_details(listing):
    settings = listing["print_settings"]
    supports = "Off"
    if settings["supports_enabled"]:
        supports = settings.get("support_type") or "On"
    rows = [
        ("Printer", listing["printer"]),
        ("Nozzle", f"{listing['nozzle_diameter_mm']:g} mm"),
        ("Build plate", settings["build_plate"]),
        ("Process preset", settings["process"]),
        ("Layer height", f"{settings['layer_height_mm']:g} mm"),
        ("Walls", settings["wall_loops"]),
        ("Infill", f"{settings['infill_density']} {settings['infill_pattern']}"),
        ("Supports", supports),
    ]
    filaments = [(f["slot"], f["material"], f"`{f['colour']}`", f["preset"]) for f in listing["filaments"]]
    return table(("Setting", "Value"), rows) + "\n\n" + table(("Slot", "Material", "Colour", "Filament preset"), filaments)


def plate_table(data, *, project, folder, root, catalogue=False):
    columns = ("3MF", "Plate")
    if catalogue:
        columns += ("Catalogue plate", "Design")
    else:
        columns += ("Plate name",)
    columns += ("Pieces", "Filament slots", "Source STL", "Print notes")
    rows = []
    for volume in data["files"]:
        download = link(volume["file"], project / volume["file"], folder)
        for plate in volume["plates"]:
            row = (download, plate["plate"])
            if catalogue:
                part = root / "parts" / plate["part_id"]
                design = link(plate["name"], part, folder) if part.is_dir() else cell(plate["name"])
                row += (plate["catalogue_plate"], design)
            else:
                row += (plate["name"],)
            sources = [link(Path(src).name, root / src, folder) for src in plate["source_stls"]]
            slots = ", ".join(str(slot) for slot in sorted({obj["filament"] for obj in plate["objects"]}))
            rows.append(row + (plate["printed_pieces"], slots, " · ".join(sources), plate["notes"]))
    return table(columns, rows)


def slice_summary(data):
    hashes = {volume["file"]: volume["sha256"] for volume in data["files"]}
    reports = [report for report in data.get("slice_validation", [])
               if hashes.get(report["file"]) == report["sha256"]]
    if not reports:
        return "Slice verification pending."
    plates = [plate for report in reports for plate in report["plates"]]
    versions = ", ".join(dict.fromkeys(report["slicer"] for report in reports))
    warnings = [plate["warnings"] for plate in plates if plate["warnings"]]
    summary = f"{versions} sliced {len(plates)} of {data['total_plates']} plates."
    return summary + (" Warnings reported. See the YAML for details." if warnings else " No plate warnings.")


def render_part_print_summary(project, folder, repo_root):
    index = project / "plates.yaml"
    if not index.is_file():
        return ""
    data = yaml.safe_load(index.read_bytes())
    objects = [
        (volume["file"], plate["plate"], obj["name"], obj["filament"])
        for volume in data["files"] for plate in volume["plates"] for obj in plate["objects"]
    ]
    return "\n\n".join([
        "### Print plates",
        link("Plate descriptions (YAML)", index, folder),
        plate_table(data, project=project, folder=folder, root=repo_root),
        printer_details(data["makerworld"]),
        "<details>\n<summary>Printable objects and slice verification</summary>",
        table(("3MF", "Plate", "Object", "Filament slot"), objects),
        slice_summary(data), "</details>",
    ])


def catalogue_readme(data, *, folder, repo_root, existing=""):
    listing = data["makerworld"]
    draft_fields = [
        ("Upload type", listing.get("design_type")),
        ("Category", listing.get("category") or "Select when publishing"),
        ("License", listing.get("license")),
        ("Credits", listing.get("design_credits")),
        ("Original model", listing.get("original_model_url")),
        ("Assembly", listing.get("assembly")),
        ("Hardware", listing.get("hardware")),
    ]
    draft = table(("Listing field", "Draft value"), ((k, v) for k, v in draft_fields if v))
    profiles = [(link(profile["file"], folder / profile["file"], folder),
                 profile["name"], profile["description"]) for profile in listing["print_profiles"]]
    first = f"Open a numbered 3MF in Bambu Studio and select the local plate from the table. This project contains {data['total_plates']} plates."
    links = "[Plate descriptions (YAML)](plates.yaml)"
    if (repo_root / "README.md").is_file():
        links += " · " + link("Project README", repo_root / "README.md", folder)
    content = "\n\n".join([
        f"# {cell(data['project'])} print projects", first, links,
        "## Printer and settings", printer_details(listing),
        "## Plates by file", plate_table(data, project=folder, folder=folder, root=repo_root, catalogue=True),
        slice_summary(data),
        "## MakerWorld draft", draft,
        table(("3MF", "Profile name", "Profile description"), profiles),
    ])
    return replace_block(existing, content)


def replace_block(text, content, *, before=None, within=None):
    if not within and not before and BLOCK.search(text):
        return BLOCK.sub(lambda _: f"{START}\n{content}\n{END}\n", text, count=1)
    text = BLOCK.sub("", text).rstrip()
    section = re.search(before, text, re.MULTILINE) if before else None
    if within:
        heading = re.search(rf"^## {re.escape(within)}[ \t]*$", text, re.MULTILINE)
        if heading:
            section = SECTION.search(text, heading.end())
        else:
            content = f"## {within}\n\n" + content
    block = f"{START}\n{content}\n{END}\n"
    if section:
        return text[:section.start()].rstrip() + "\n\n" + block + "\n" + text[section.start():] + "\n"
    return (text + "\n\n" if text else "") + block


def update_print_links(repo_root, indexes):
    """Update print sections in READMEs that do not have a project-specific generator."""
    for index in indexes:
        data = yaml.safe_load(index.read_bytes())
        if data["scope"] == "catalogue":
            readme = repo_root / "README.md"
            content = ("The combined 3MFs and plate summary are in "
                       "[`output/main/`](output/main/). Each design has its own printer files in `parts/<id>/`.")
            within = "3D Print"
        else:
            readme = index.parent / "README.md"
            content = render_part_print_summary(index.parent, readme.parent, repo_root)
            within = "Parts"
        if not readme.is_file():
            continue
        text = readme.read_text(encoding="utf-8")
        updated = replace_block(text, content, before=r"^## Assembly[ \t]*$", within=within)
        if updated != text:
            readme.write_text(updated, encoding="utf-8")
