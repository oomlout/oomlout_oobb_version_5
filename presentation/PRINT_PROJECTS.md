# Editable 3D printer files

An OOBB printer file is an editable Bambu Studio project for a named printer and nozzle. A builder opens a named plate and prints the physical pieces for one design. The publisher writes the repository collection and its individual designs from the same ordered list of plates.

| Location | Contents |
| --- | --- |
| `output/main/working.3mf` | The first nine plates, in active catalogue order. Continue with `working_2.3mf`, `working_3.3mf` and so on. |
| `parts/<full-part-id>/working.3mf` | The plates for that design alone, beside the production STL and part README. Apply the same nine-plate limit and filenames within this folder. |
| `plates.yaml` beside each set | Printer setup, local and collection plate numbers, source STL paths and hashes, objects, filament assignments and print notes. Slicing adds the slicer version and per-plate results. The MakerWorld draft lives in the combined index. |
| `output/main/README.md` | 3MF downloads with local plate numbers, design links, piece counts, short print notes and a link to the YAML. Show the printer, nozzle and material on one line. Use the same format in the part README under **Parts**. |

Use `output/main/` for the combined print project and the project summary. The `makerworld` mapping in its `plates.yaml` supplies the draft listing. [Project summary workflow](PROJECT_SUMMARY.md)

Give each design one complete named plate when it fits. For a larger kit, supply additional named plates with the same part ID in build order. Local plate numbering starts at 1 in every file. Each physical copy has its own selectable object at its production orientation, seated on Z=0. Include the printable assembly BOM. Keep bearings, tools, fit samples, obsolete versions and alternative builds out of that BOM unless explicitly selected as designs.

## Keep a multipart design together

Each size of a complete part has one populate record and one `parts/<full-part-id>/` folder. Keep all pieces and their individual exports together in that folder. Do not create separate part folders for constituent pieces. Give a different size its own full ID.

Generate `3dpr.scad` and `3dpr.stl` as the complete print layout for that size, with each required copy separated in its production orientation on Z=0. Exclude purchased hardware. Build the editable `working.3mf` and `plates.yaml` alongside them in make-all. Check that the print layout and selectable 3MF objects match the same quantities. Keep extra plates for the same design under its original ID.

## Adopt the writer

1. From the OOBB base checkout, install the [shared writer](scripts/print_projects.py), [editable object writer](scripts/p1s_print_kit.py), [P1S starter](templates/p1s-default.3mf) and [project adapter](templates/working_3mf.py).

   ```powershell
   python presentation/scripts/adopt_print_projects.py C:/path/to/project
   ```

2. In the destination, install the Python dependencies and open `working_3mf.py`. For a single-solid catalogue with `parts_source/catalogue.txt` and `parts/<id>/3dpr.stl`, the starter runs directly. Otherwise replace the catalogue reader and plate definition with the project's populate order and printable BOM. Keep the vendored writer and README modules together. On a later adoption, `--update-tools` refreshes the helpers and preserves the project's adapter and printer template.

   ```powershell
   python -m pip install -r components/print_profiles/requirements.txt
   python working_3mf.py
   ```

3. Construct one `SummaryPlate` for each physical plate. Use a unique, readable `name`, the canonical `part_id`, `pieces=[(label, mesh), ...]`, repository-relative `source_stls` and short `notes`. For repeat copies give each one a label. Supply one one-based `filaments` entry per piece when assigning colours. The default is slot 1. See the [turret adapter](../../oomlout_oobb_part_turret_version_5/working_3mf.py) for a complete design split into ten editable pieces and checked against its populate BOM.

4. Use the default row/column placement for simple pieces. With a reviewed production print layout, split the STL into its physical solids, keep their original coordinates, and set `keep_layout=True`. The writer centres the whole layout, checks bed margins, exclusion zones and overlapping footprints, and allows a disc to occupy a real opening. Projects with aligned multi-material inlays should retain their multipart object writer and validation. The standard adapter handles one mesh and filament per physical piece.

   For a captive-hardware print, set `SummaryPlate.pause_after_mm` to the completed layer height. The writer saves the pause on that Bambu Studio plate and disables supports for its insertion pockets. The STL contains the geometry. Slice the 3MF with its intended layer heights and check that the resulting G-code pauses after the specified layer.

5. Call `working_3mf.main()` after successful STL export in the normal make-all path. A filtered run updates the selected part folders. A full run stages every file and index before updating the collection and retires generated volumes for removed designs. On migration, the publisher retires files identified by the old per-design index and carries forward slice records when the archive hashes match. If a part already has its own editable kit, use its existing writer and connect that kit to the catalogue workflow.

6. Slice the actual delivery files before release. The command checks each saved object, assigned plate and G-code result, then records the results against the file hashes in `plates.yaml`. Set `BAMBU_STUDIO_EXE` if the desktop slicer is outside its usual location. Link the combined README from the root README's **3D Print** section. The starter uses `update_print_links()` to add a generated plate section to each existing part README under **Parts**. Projects with their own README generator can call `render_part_print_summary(part_folder, readme_folder, repo_root)` in that section. [Shared README renderer](scripts/print_project_readmes.py)

   ```powershell
   python working_3mf.py --slice
   python working_3mf.py --filter <part-id-fragment>
   ```

## Conventions taken from existing builds

| Project | Reused practice |
| --- | --- |
| [Cycloidal gearbox](../../oomlout_oobb_part_motor_gearbox_cycloidal_version_5/working_3mf.py) | Start from the same P1S 0.4 mm template, preserve its settings bytes, assign filaments by role, verify serialized mesh sizes and transforms, and compare sliced objects with the saved project. The starter SHA-256 is `2dbe41cec9ed16e34dbe2c74a136f2b2d7bc7ec4a4ba0353d2cfd04c581c8d9e`. |
| [Tool holders](../../oomlout_oobb_part_holder_tool_version_5/working_project_summary.py) | Build in catalogue order and distinguish repeated, paired and handed pieces using the production BOM. |
| [Electronics](../../oomlout_oobb_electronic_version_5/working_project_summary.py) | Carry source and archive hashes, check inventory coverage, and use reviewed placements where the design needs them. |
| [Ribbon reels](../../oomlout_oobb_part_organize_ribbon_reel_version_5/working_project_summary.py) | Put the complete build and construction notes on each named plate and slice every numbered file. |

The [project summary guide](PROJECT_SUMMARY.md) covers the YAML listing fields. The [P1S kit guide](P1S_PRINT_KITS.md) covers the separate canonical kit in a part folder and multipart colour labels.
