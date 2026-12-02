"""Refresh the indexed PDF copies from a populated tool-holder checkout."""

import argparse
import filecmp
import hashlib
from io import BytesIO
import json
from pathlib import Path
import re
import shutil
from tempfile import TemporaryDirectory

import fitz
from reportlab.lib.units import mm
from reportlab.pdfgen.canvas import Canvas

from assembly_book_pages import page_plan
from assembly_book_sheets import draw_parts_page, draw_workshop_page


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "presentation/tool-holders"
ALIASES = {
    "oobb_part_holder_tool_driver_bit_driver_bit_60mm_1_place_3x3x10": "driver_bit_60mm",
    "oobb_part_holder_tool_side_cutters_generic_110mm_1_place_5x5x13": "generic_110mm",
    "oobb_part_holder_tool_wire_strippers_generic_120mm_1_place_5x5x13": "generic_120mm",
    "oobb_part_holder_tool_spanner_m10_1_place_3x5x9": "m10",
    "oobb_part_holder_tool_spanner_m13_1_place_3x5x10": "m13",
    "oobb_part_holder_tool_pliers_needle_nose_130mm_1_place_5x5x12": "needle_nose_130mm",
    "oobb_part_holder_tool_screwdriver_picquic_teeny_turner_1_place_3x3x31": "picquic_teeny_turner",
    "oobb_part_holder_tool_knife_utility_17mm_1_place_3x5x29d5": "utility_17mm",
}


def stage_book(assembly, target):
    manifest = json.loads((assembly / "assembly_manifest.json").read_bytes())
    validation = json.loads((assembly / "validation.json").read_bytes())
    original = manifest["book_pages"]
    if [page["kind"] for page in original] != validation["page_roles"]:
        raise ValueError(f"Manifest and validated page roles differ in {assembly}")
    desired = page_plan(
        step_count=len(manifest["steps"]),
        steps_per_page=manifest["style"]["rows"] * manifest["style"]["columns"],
        signature_pages=manifest["book"]["signature_pages"],
        summary_step=manifest["book"]["summary_step"],
    )
    inventory = {"kind": "parts"}
    old_index = original.index(inventory)
    new_index = desired.index(inventory)
    reordered = original.copy()
    reordered.insert(new_index, reordered.pop(old_index))
    # Earlier manifests record the signature padding without a ruling or title.
    expected = [{"kind": "spacer"} if p["kind"] == "spacer" else p for p in desired]
    roles = [{"kind": "spacer"} if p["kind"] == "spacer" else p for p in reordered]
    if old_index < new_index or roles != expected:
        raise ValueError(f"Unexpected page sequence in {assembly}")

    shutil.copyfile(assembly / "assembly_instructions.pdf", target)
    if hashlib.sha256(target.read_bytes()).hexdigest() != validation["pdf_sha256"]:
        raise ValueError(f"PDF differs from its validated build in {assembly}")
    with fitz.open(target) as pdf:
        if len(pdf) != len(original):
            raise ValueError(f"PDF and manifest page counts differ in {assembly}")
        if old_index != new_index:
            pdf.move_page(old_index, new_index)
        buffer = BytesIO()
        size = [v*mm for v in manifest["style"]["page_mm"]]
        sheets = Canvas(buffer, pagesize=size, invariant=True)
        positions = []
        for index, page in enumerate(desired):
            if page["kind"] == "parts":
                draw_parts_page(sheets, data=manifest, raw=assembly / "render/raw")
            elif page["kind"] == "spacer":
                draw_workshop_page(sheets, data=manifest, page=page)
            else:
                continue
            sheets.showPage()
            positions.append(index)
        sheets.save()
        with fitz.open(stream=buffer.getvalue(), filetype="pdf") as replacements:
            for source, index in enumerate(positions):
                pdf.delete_page(index)
                pdf.insert_pdf(replacements, from_page=source, to_page=source, start_at=index,
                               final=int(source == len(positions)-1))
        pdf.save(target, incremental=True, no_new_id=True, encryption=fitz.PDF_ENCRYPT_KEEP)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=ROOT.parent / "oomlout_oobb_part_holder_tool_version_5")
    args = parser.parse_args()
    index = (OUTPUT / "README.md").read_text(encoding="utf-8")
    names = re.findall(r"\]\((oobb_part_holder_tool_[\w-]+)\.pdf\)", index)
    if not names or len(names) != len(set(names)) or not ALIASES.keys() <= set(names):
        raise ValueError("Check the booklet links in the tool-holder index")
    with TemporaryDirectory(dir=OUTPUT) as staging:
        folder = Path(staging)
        for name in names:
            target = folder / (name + ".pdf")
            stage_book(args.project / "parts" / name / "assembly", target)
            if name in ALIASES:
                shutil.copyfile(target, folder / (ALIASES[name] + ".pdf"))
        with fitz.open(folder / "m10.pdf") as example:
            example[3].get_pixmap(matrix=fitz.Matrix(1.5, 1.5)).save(folder / "m10-steps.png")
        for source in folder.iterdir():
            target = OUTPUT / source.name
            if not target.exists() or not filecmp.cmp(source, target, shallow=False):
                source.replace(target)
    print(f"Refreshed {len(names)} indexed booklets and {len(ALIASES)} short-filename copies.")


if __name__ == "__main__":
    main()
