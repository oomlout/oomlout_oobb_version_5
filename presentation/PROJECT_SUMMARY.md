# One OOBB design per print plate

A project summary lets someone choose a design in their slicer and print the parts needed to build one copy. Use the active catalogue in its stable build order. Give each plate a distinct name including size and variant. Keep tools, example loads, assembly poses and hardware references out of the print inventory.

Publish up to nine plates per file in `output/project_summary/`. Name the files `working.3mf`, `working_2.3mf`, `working_3.3mf` and so on. Preserve catalogue order and restart the slicer plate numbers at 1 in each file. Generate `plates.yaml` beside the files, grouping the local and catalogue plate numbers, part IDs, plate names, source STL paths relative to the repository root, printed piece counts and construction notes under their filename.

## Add a builder to another project

Use [project_summary.py](scripts/project_summary.py) with its sibling [editable-object writer](scripts/p1s_print_kit.py). The writer uses Python, NumPy, Pillow and PyYAML. The example also uses trimesh. Put the base checkout's `presentation/scripts` on the Python path, or vendor the two modules together. Start with a version-controlled Bambu 3MF for the intended printer. Only its project settings are reused. The writer uses filament slot 1, respects rectangular bed dimensions, exclusion areas and height, and produces fresh previews from the actual geometry.

Define a project-specific `working_project_summary.py` that reads the canonical print inventory and passes each plate with its source STL paths, construction notes and ordered list of printable pieces. For example:

```python
from pathlib import Path
import trimesh
from project_summary import SummaryPlate, publish_summary

root = Path(__file__).resolve().parent
plates = []
for part_id in (root / "parts_source/catalogue.txt").read_text().splitlines():
    source = f"parts/{part_id}/3dpr.stl"
    mesh = trimesh.load_mesh(root / source)
    # This example catalogue uses one print-ready solid per design.
    plates.append(SummaryPlate(part_id=part_id, name=part_id, pieces=[(part_id, mesh)],
                               source_stls=[source], notes="Print one copy."))

publish_summary(
    plates=plates,
    template=root / "source_file/default.3mf",
    folder=root / "output/project_summary",
    title="OOBB parts",
    repo_root=root,
)
```

Supply one positive-volume mesh in millimetres per physical piece, already rotated to its print orientation. Repeat pieces according to the printable BOM. For paired production STLs, split and retain both actual bodies. Each piece gets its own editable object. The writer moves pieces onto Z=0, centres a row or column on the bed and leaves 6 mm between bounding boxes. If the layout cannot fit, review the arrangement. Designs requiring aligned multi-material volumes need their own multipart layout.

Run the builder after the full STL export. A filtered build should leave the complete summary alone. Each 3MF is written to a temporary archive and checked for ZIP integrity, object assignments and plate membership before replacement. The publisher stages the entire series and index before replacing the outputs, then retires obsolete numbered and legacy plate-range files in the summary directory.

## Check the listing files

Open the intended print profiles in Bambu Studio. Check plate names, quantities, orientation, filament and bed clearance. Slice every plate using the embedded defaults, inspect slicer warnings and confirm that there is one G-code result per plate. For example:

```powershell
& "C:/Program Files/Bambu Studio/bambu-studio.exe" --slice 0 --outputdir <temporary-output-directory> output/project_summary/working.3mf
```

The holder catalogue uses 54 repeated-half designs, six two-body layouts, three bit blocks and one stand. Its 64 plates and 124 printable objects occupy eight files. The first seven each contain nine plates. Catalogue plate 64 becomes plate 1 in `working_8.3mf`.
