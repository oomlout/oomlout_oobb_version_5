# One OOBB design per print plate

For new printer-file builds, use [the main and per-design workflow](PRINT_PROJECTS.md). It uses this nine-plate scheme and the MakerWorld fields below in both `output/main/` and `output/<part-id>_main/`. The `output/project_summary/` examples below describe existing summary-only projects.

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

### MakerWorld draft data

Every new OOBB project that publishes a project summary must include the top-level `makerworld` mapping in its generated `output/project_summary/plates.yaml`. Use the shared `publish_summary` writer so each rebuild includes the listing fields and one print-profile entry per generated 3MF. Projects that vendor the writer should copy the current version when adopting this format.

Read the `makerworld` mapping in `output/project_summary/plates.yaml` to prepare a listing. Edit project-specific defaults in `working_makerworld.yaml` at the project root and rerun the summary builder. The OOBB default upload type is `Original`; override `design_type` for a remix and supply its `original_model_url`. Set the publication license per project. Keep source credits for the description separate from the remix URL.

Leave `category` null until the external category picker supplies its selection. The YAML links to the [MakerWorld category browser](https://makerworld.com/en/3d-models) and a [public snapshot of category labels and IDs](https://github.com/iamdjem/modelprep/blob/main/deploy/src/data/makerworld-categories.json). Treat the live options as authoritative.

| Draft field | How to use it |
| --- | --- |
| Category and upload type | Choose one category and the appropriate upload type. |
| License | Match MakerWorld’s permission choices to the requested license and check the resulting label. |
| Credits and original model URL | Include the credits in the description. Supply the source link in the remix flow when applicable. |
| Printer, nozzle, filament and settings | Upload the referenced 3MF for each profile. The YAML describes the embedded presets and the filament actually assigned by this writer. |
| Profile name and description | Use the editable text supplied for that specific 3MF. Resolve its filename relative to `plates.yaml`. |
| Assembly and hardware | Use the supplied description text and linked guides. Additional parts or illustrated guide attachments can be added separately. |

The field mapping describes choices, text and file-derived values for a draft consumer. See the [firsthand upload walkthrough](https://note.com/yuri_lilium_log/n/n0f30423f197a?hl=en) and [documented web flow](https://github.com/iamdjem/modelprep/blob/main/backend/docs/makerworld-web-flow.md). The live uploader can change its labels or controls.

### Slice the files

Open the intended print profiles in Bambu Studio. Check plate names, quantities, orientation, filament and bed clearance. Slice every plate using the embedded defaults, inspect slicer warnings and confirm that there is one G-code result per plate. For example:

```powershell
& "C:/Program Files/Bambu Studio/bambu-studio.exe" --slice 0 --outputdir <temporary-output-directory> output/project_summary/working.3mf
```

The holder catalogue uses 54 repeated-half designs, six two-body layouts, three bit blocks and one stand. Its 64 plates and 124 printable objects occupy eight files. The first seven each contain nine plates. Catalogue plate 64 becomes plate 1 in `working_8.3mf`.
