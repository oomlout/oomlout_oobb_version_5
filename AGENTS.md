# OOBB project instructions

Author project copy and important links in [working_ai.yaml](presentation/workshop/working_ai.yaml). Keep dimensions in the design records. Use the [shared Jinja templates](presentation/workshop/templates/) and [sync command](presentation/workshop/sync.py) for layout changes. Start new repositories from [project_base](https://github.com/oomlout/project_base).

Use teal as the primary OOBB plate colour, black second and sunflower yellow third. Never use white for OOBB plates. Show OOBB mounting plates and adapters at real hole centres. Use wood screws with matching cosmetic adapters and caps on wall-mounted tool holders. Check bolt heads, nuts and the full path of moving parts for interference.

For project overviews, use the [workshop templates and reviewed examples](presentation/workshop/README.md). Keep real photographs first and include a separate Blender scene in use. Use actual OOMP hardware models. Default to M6 hex bolts and select M3 countersunk screws for countersinks or socket caps for flat seats. Show general plates as building elements in mechanical constructions. In each AI guide give the exact full-ID recipe, input dimensions, expected outputs and checks. Preserve existing local credits, notices and assembly downloads.

For a new part or size, start with [the project workflow and seven-field hinge example](PROJECT_WORKFLOW.md). It covers populate, OOMP materialisation, coding style and checks for moving assemblies.

Use project_base's modular definitions for new projects and requested migrations. Keep one authoritative `config/part_details/<full-id>/working.yaml` per complete design, and use paired `README.md` and `README_AI.md` files at the project root and in each canonical part folder.

Use this file when adding or updating outputs in an OOBB project. Start in the target checkout. Identify the requested output in the table, follow its recipe, then run its checks. The linked guides supply the layout measurements, data fields and specialist cases.

For a repository rollout, start with the [OOBB v5 rollout runbook](AGENTS_ROLLOUT.md). Classify each complete design from its materials and build operations. A standalone print with no cutting or joining can skip assembly publishing. A kit sold or filed as one part can still require a full guide.

## Required outputs for every build

1. For each active full ID, record whether the builder cuts stock, joins components or does both. Include purchased stock, frames and supports. Check the BOM even when no steps or previous PDFs exist. A missing recipe is work to complete.
2. For every design with cut stock, generate a **Cut list (CSV)**, a printable **Cut sheet (PDF)** and the applicable full-size individual SVG or DXF files. Include a printable list, stock preparation, dimensioned layouts and drilling details **inside the assembly guide PDF** as well. A single cut part still needs these cutting instructions. For every assembly also include the complete parts inventory and numbered assembly sequence. See [Cut stock and assembly publishing](ASSEMBLY_INSTRUCTIONS_GUIDE.md#cut-stock-and-assembly-publishing).
3. Wire these outputs into the default make-all and the selected-part build, after resolving geometry and before generating READMEs. Regenerate even on a clean checkout. Publish under the canonical part ID. For every guide put direct **Offline assembly guide (HTML)** and **Full assembly guide (PDF)** links above the main image in both the GitHub landing README and the relevant part README. Include **Cut sheet (PDF)** and **Cut list (CSV)** when applicable. Repeat these links in a version index when present.
4. Fail the build for an applicable missing, empty or stale file, an omitted guide section, mismatched dimensions or quantities, or a broken link. Compare the active ID list against the published files. Check the actual staged paths and the links on GitHub after an authorized push. Never mark a build complete just because CAD or slicing succeeded.

| Requested output | Where a builder finds it | Recipe |
| --- | --- | --- |
| Project overview, catalogue, CAD images or manufacturing files | Root README, `parts/<id>/` and `navigation_oobb/` | [Catalogue and README](#catalogue-and-readme) |
| Illustrated instructions, inventory, PDF or HTML | `parts/<id>/assembly/` and the part or version README | [Assembly book](#assembly-book) |
| Cut list, cut sheet and full-size patterns | Individual files in the design folder, embedded cutting pages in the guide and direct README links | [Cut stock](ASSEMBLY_INSTRUCTIONS_GUIDE.md#cut-stock-and-assembly-publishing) |
| Editable printer files for the repository and each design | `output/main/` and `parts/<id>/`, each with `working.3mf` and `plates.yaml` | [Printer files](#printer-files) |
| A combined P1S kit for one part, or a MakerWorld project summary | `parts/<kit-id>/working.3mf` or `output/main/plates.yaml` and the adjacent 3MFs | [Kit and project summary](#kit-and-project-summary) |

## One folder per complete part and size

Give each complete part at each size one full OOMP taxonomy ID, one populate record, one `parts_source/<full-id>/` and one `parts/<full-id>/`. Keep all its printable pieces in that same part folder. Do not split the pieces across sibling IDs or folders. For example, a 5×5 clamp has one folder containing the base, slider and retaining cover. A second clamp size gets its own folder.

Make `3dpr.scad` and `3dpr.stl` the complete ready-to-print layout. Include every required printed copy, separated, in its print orientation on Z=0. Keep purchased hardware out of the print layout. Put individual piece exports beside the combined files. Generate `working.3mf` and `plates.yaml` in the same folder through make-all, with each physical copy selectable. Use additional named plates under the same ID if needed. Check the layout and 3MF against the printable bill of materials. Follow [Printer files](#printer-files) for the collection and slice checks.

### Individual printed pieces

Use six lowercase characters for MD5 alpha (`md5_6_alpha`) and four English words for BIP39 (`bip_39_4_word_underscore`). Use spaces for readable phrases and underscores in links. Call `oomp_labels.printed_codes(record)` with the full parent record. Keep raw `md5_6` and OOMP IDs unchanged. Append `_N` after the entire code for each physical copy. Keep shorter codes for lookup only. If a code matches multiple parts, check the full ID and link the unique four-word label or canonical part page.

Follow [Indexed printed pieces](PRINTED_PIECES.md). Give each physical print a permanent one-based index in populate. Publish `parts/<full-id>/part_N/` through project_base's `working_printed_pieces.py` after STL export. Keep the parent OOMP folder and whole-kit files intact. Each child gets its own printable SCAD, STL, PNG, README and piece record. Derive the alpha, BIP39, MD5 and OOMP links by appending `_N` to the parent codes. Keep `_N` on labels and in generated links. Test redirects both with and without the final underscore. Never renumber existing links to match plate order.

Link each child from the design README and the assembly step that introduces it. Carry indexed links into the manifest, CSV, PDF and HTML. Test local redirects before release and public redirects after deployment. Standalone pieces still need no assembly assets.

## Development records

Keep `document_oobb_development` off by default. When enabled, regenerate after every small change and record the reason. Under `parts/<full-id>/history/`, archive only numbered SCAD sources in `3dpr/`, `assembled/` and `exploded/`. Use the same number for all three views. Distinguish recovered files from reconstructed revisions. Provision `history/make_animation.py` and the editable scene, style and helpers under `history/source_files/`. The launcher generates STL and PNG caches, three Blender timelines and separate captioned print, assembled and exploded movies. Use an angled view across a white landscape A2 mat on a matte teal desk. Give it a fine black centimetre grid with heavier lines every 5 cm, without numbers or millimetre ticks. Use only the black wordless logo with two cutouts, never lettering, URLs or a yellow fill. Place the symbol at the top. Keep narrow borders, a bold black grid and all resting models inside the grid. Use a higher camera angle with the notes and counter on the teal desk. Reserve yellow for the pencil in the films. Fix the current/total counter at bottom left and increment only the current number. Slide the title and notes with the models. Keep all text fully opaque. Slide the counter and caption off before the final zoom. Pause briefly after zooming in, then turn the model exactly once with no text. Hook it into make-all. See [Recording OOBB development](DOCUMENT_OOBB_DEVELOPMENT.md).

## Plate geometry

Use 7 mm plan radii at the ends of OOBB plates and 1.5 mm rounding on the upper and lower edges. Keep mating edges square at 90 degrees where plates meet. Round exposed edges only. Include the complete M6 grid and M3 half-grid by default. Use explicit exceptions for working mechanisms, such as M6-only blind holes above slideways. Set `overhang=True` on every nut pocket. For side insertion, guide the nut across its flats and verify the loading path. See [Plate and nut details](README_GENERATOR.md#plate-and-nut-details).

## Find the source and the build command

1. Start with `config/part_details/<full-id>/working.yaml` and trace the loader in `working_oomp_populate.py`, materialisation in `working_oomp.py`, the production exporter and `action_make_all.py`. Follow the actual calls in the target when tracing a legacy project. Archived versions and test prints often live beside active designs.
2. Trace one active ID from its populate record to its production STL and bill of materials (BOM). Record the printed quantity per role, purchased hardware, handed pieces and repeated copies. The book needs the complete assembly BOM. The printer project needs its printable subset. A multi-body STL may already contain the repeated copies.
3. Edit part-specific dimensions, labels, authored steps and evidence in the source definition. Let populate pass these values to reusable recipes. Use editable `**kwargs` defaults at the top of routines, explicit multiline dictionaries and a named empty list followed by a separate `.append(...)` for each declared record. Put each output in its own `working_<function>.py` stage and wire it into make-all after its inputs exist.
4. For a shared format change, edit the helper in this base repo first, then refresh the copy used by the target. Keep its helpers and source assets in the target so a clean checkout can regenerate the outputs. The adoption commands below run from the target root and assume the base checkout is its sibling. Adjust the base path if needed.

## Catalogue and README

1. Put each active design in `parts/<full-id>/`. After every successful STL export, copy the production STL with its canonical filename to its taxonomy leaf in `navigation_oobb/`, beside the leaf README and full ID. Publish SCAD, STL, DXF, artwork and instructions as individual files. Omit ZIP bundles from generation, staging and commits.
2. Lead the generated root README with what the design does, what it fits, and the verified inspiration and creator credit. Include the standard AI-generated coding-project paragraph from the README guidelines, including source readability, usable outputs and the purpose of AI-assisted modification. Keep the separate AI image and instruction error notice. [README guidelines](README_GUIDELINES.md)
3. Save the supplied workshop photo at `source_file/image_main/working.jpg`. Generate the README image and catalogue crops during the README stage, and link the hero to the original. [Main image workflow](README_GUIDELINES.md#main-image) Credit related projects or external models. Link catalogue names and CAD thumbnails to their project, version or part folders. For multipart projects, give each version a table row with an image, description, version folder, hosted HTML guide and downloadable PDF. End a catalogue's Assembly section with its guide table. Put preparation, numbered actions and linked step images in the part or version README.
4. Before creating renders, read the render and presentation guides. Use current production geometry, consistent cameras and actual thumbnail files. Check image and download links, compare the canonical and navigation STL hashes, and open the rendered README at desktop and narrow widths. Verify any viewer advertised as hosted from its public URL. [Render rules](RENDER_STYLE.md) · [Presentation workflow and output inventory](presentation/README.md) · [Technical style](presentation/STYLE.md)

For a version-five catalogue refresh, use directory discovery, compact READMEs, canonical studio images and the focused generator repairs in the [refresh standard](presentation/CATALOGUE_REFRESH.md) and [rollout notes](presentation/CATALOGUE_REFRESH_PROJECTS.md). A history reset requires explicit authorization for that repository. [Git reset procedure](presentation/CATALOGUE_HISTORY_RESET.md)

## Assembly book

1. Find the target's book composer and viewer exporter. For a first adoption, run `python ../oomlout_oobb_version_5/presentation/scripts/adopt_template.py .`. It installs the shared page plan and drawing helpers under `presentation/scripts/lib/`. Connect them to the target's renderer and composer. If the target already owns a native book module, use those helpers there. [Assembly instructions guide](ASSEMBLY_INSTRUCTIONS_GUIDE.md)
2. Author each operation in the part definition with its written action, newly added physical instances and any explosion offsets. Pass these through populate. Render the cumulative assembly from production CAD. Keep previously fitted pieces in place and align new pieces with their mounting points. Use the numbered pictorial panels without arrows. Count each physical item once, at the step that introduces it.
3. Call `page_plan(step_count=..., cut_sheet_count=...)` with the number of assembly operations and cutting diagrams. A positive sheet count inserts the cut list and all cut sheets after Parts. Save its records in the assembly manifest. Compose the PDF in this order and derive the viewer from the same plan. [Page planner](presentation/scripts/assembly_book_pages.py) · [Shared sheets](presentation/scripts/assembly_book_sheets.py)

   | Position | What to generate |
   | --- | --- |
   | Pages 1–2 | Front cover with assembled CAD, then technical details. |
   | Page 3 | Title it **Parts**. Pass the grouped `summary_inventory` and raw thumbnails to `draw_parts_page`. Use separate outlined panels for printed parts and purchased OOMP items. Crop empty image margins and size the grid to the inventory. Merge identical hardware by full ID. |
   | After Parts | Include the cut list and each cutting diagram when applicable, before the first operation. |
   | Instruction pages | Four numbered panels per landscape A4 page, read left to right in a 2 × 2 grid. Leave unused positions on the last instruction page empty. Follow it with the numbered finished assembly. |
   | Immediately before the back cover | Draw only the padding specified by the planner. Call `draw_workshop_page` for each spacer. Alternate **Build notes** (9 mm rules) and **Sketches** (5 mm dots), starting with notes. The back cover completes a multiple of four pages. |

4. Put repeated quantities such as `x4` 1 mm beyond the thumbnail's lower-right edge. Omit `x1`. Under each printed piece, link `oom.lt/a/{parent_alpha}_N`. Use the six-character alpha code without a piece suffix for purchased hardware. Match the hardware specification to the OOMP record and retain identity provenance. Record redirect verification separately from code generation.
5. Generate `assembly_instructions.pdf`, `assembly_instructions.html`, `parts.csv`, `assembly_manifest.json`, panel and page PNGs, `contact_sheet.png` and `validation.json` under the version's `assembly/` folder. Embed images of the PDF pages and their printed-piece and hardware link regions in the offline viewer. Open on page 1, the front cover. Preserve the 2 × 2 grid on narrow screens with zoom and pan. [Viewer template](presentation/templates/assembly_page_viewer.html)

**Check the book.** Reconcile inventory and cumulative steps against the BOM. Inspect every rendered page at reading size for clipping, readable labels and receiving parts visible in the CAD. Open the viewer at desktop and phone widths. It should open on the front cover and advance through details, Parts and any cutting sheets before the first instruction page. Check the page order, count and all component links in both formats. Verify the [self-contained offline copy](ASSEMBLY_INSTRUCTIONS_GUIDE.md#single-file-offline-guide) in isolation. For a hosted viewer, also verify the actual GitHub Pages URL anonymously after deployment. [GitHub Pages assembly workflow](presentation/README.md#host-the-assembly-viewer-on-github-pages)

**Worked example.** In the sibling `oomlout_oobb_part_motor_gearbox_cycloidal_version_5`, `gearbox_native/book/booklet.py` connects the shared helpers. With current production geometry, `python working.py --assembly-only` rebuilds the instructions. The V11 20:1 example has 19 operations, Parts on page 3, the finished assembly on page 9, notes and sketches on pages 10–11, and the back cover on page 12. Use the full project build after a geometry change.

## Printer files

1. Run `python ../oomlout_oobb_version_5/presentation/scripts/adopt_print_projects.py .`, then `python -m pip install -r components/print_profiles/requirements.txt`. The installer supplies the writers, P1S template and a starter `working_3mf.py`. On later updates, `--update-tools` refreshes the shared helpers and preserves the project's adapter and printer template. [Printer file workflow](presentation/PRINT_PROJECTS.md)
2. Adapt `working_3mf.py` to the active populate order and printable BOM. The starter handles one solid per design. For a multipart design, map each physical copy to its mesh, readable name and one-based filament slot. Check counts against the BOM. Keep the production print orientation. For an already arranged plate, preserve the pieces' relative coordinates and set `keep_layout=True`. Keep aligned colour inlays together using the project's multipart writer.
3. Create one `SummaryPlate` per named physical plate with `part_id`, `name`, `pieces`, repository-relative `source_stls` and `notes`. Supply `filaments` when assigning colours. Use additional named plates with the same ID when one design needs more room. Pass the ordered list to `publish_print_projects` once. Call the adapter after successful production STL export in make-all. [Starter adapter](presentation/templates/working_3mf.py) · [Publisher](presentation/scripts/print_projects.py)
4. Generate the combined project in `output/main/` and each design's project beside its STL and README in `parts/<id>/`. Each project starts with `working.3mf` and holds up to nine plates per file. Plate ten becomes plate one in `working_2.3mf`. Write `plates.yaml` alongside the 3MFs. Generate `output/main/README.md` from the combined index and link it from **3D Print** in the root README. In each part README's **Parts** section, show the 3MF download, printer, nozzle, material, plate choices, piece counts and short print notes. Link the YAML for the source hashes, filament assignments and slice checks. [Shared README renderer](presentation/scripts/print_project_readmes.py)
5. For a trial, filter on an actual ID fragment, e.g. `python working_3mf.py --filter turret_9_width` in the turret repo. This refreshes matching design folders only. For a complete delivery, run `python working_3mf.py --slice`. It builds both scopes, slices the actual archives with Bambu Studio, and records per-file and per-plate results in each YAML. Set `BAMBU_STUDIO_EXE` if the executable is outside its usual location.

**Check the files.** Compare the active IDs with the combined index and the per-design folders. Check local numbering, selectable object counts, filament assignments, bed clearance and source hashes. Match each delivered archive's SHA-256 to its `slice_validation` entry and check the G-code and warning results for every plate. If a count differs, inspect the source STL bodies and BOM quantities before changing the adapter. If a plate does not fit, review placement or divide the design across named plates.

**Worked example.** In the sibling `oomlout_oobb_part_turret_version_5`, `working_3mf.py` maps the nested production layout to one frame, one disc, four upper housings and four lower housings. The combined example has three size plates and 30 selectable objects. Each of the three design folders has one ten-object plate. The disc uses black slot 1 and the frame and housings use teal slot 2.

## Kit and project summary

- **Combined editable P1S kit.** Generate `parts/<kit-id>/working.3mf` with one selectable object per physical piece. Preserve aligned multipart labels. For the V9 rotary divider, use black for the inner roller and bearing frame, teal for shells, insert and spacers, and yellow for clamps. Validate object, part and plate records in a temporary archive before replacement. Sync references in the instructions, thumbnails and manifests and slice the delivery file. The writer's manual filament-edit test is already complete. [Kit workflow](presentation/P1S_PRINT_KITS.md) · [Editable-copy writer and validator](presentation/scripts/p1s_print_kit.py)
- **Project summary and MakerWorld draft.** Use the combined printer project in `output/main/` as the project summary. Give each complete printable design a named plate and group up to nine plates per file. Keep the draft listing in the `makerworld` mapping of `output/main/plates.yaml`. [Project summary workflow](presentation/PROJECT_SUMMARY.md)

## Handoff

Give the build command from the target root, link the requested files and report the checks actually run. For a book, show the rendered Parts page and link the PDF and viewer. For printer files, link the combined project, a per-design example and their YAML, with the number of designs, plates, objects and slicer warnings. Distinguish digital checks from any physical print or assembly test.

## Publishing a new OOBB family

Read the populated IDs and inspect the available exports before writing the overview. Show the current variants together in a Blender scene when their assembly or use differs. Check the installed meshes, including moving parts at both limits, and leave room for the fasteners. Keep a real photo first when available.

Set the featured ID and assembly site in `working_ai.yaml`. Verify the hosted HTML opens, then check the offline download separately. Keep design-specific uses, fit checks and exceptions in `overrides`. Document any solid centre, nonstandard bearing seat, special print setting or other choice that changes which file to print.

Put the verified print profile before any comparison project. The starter recognises `recommended.3mf` alongside `working.3mf`. Use the actual profile filename in the YAML and check the first layer preserves functional features. Test the exact ID's reproduction code and the exported file checks. Keep the native print mesh, nominal STEP and laser outline distinct. Publish the individual files and wire the build and documentation into make-all.
