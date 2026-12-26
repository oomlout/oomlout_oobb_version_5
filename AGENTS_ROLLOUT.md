# OOBB v5 rollout runbook

Use this file to refresh one named OOBB v5 repository. Work through the sections in order. Read the target's `AGENTS.md` and build guide first, then use the linked standards for details you need. Follow the user's requested scope and publishing instructions.

## 1. Choose the outputs before building

| What the design needs | What to generate |
| --- | --- |
| A standalone printable part, such as a plate, bracket or gear | Production CAD and STL, studio render, catalogue and part READMEs, navigation STL, editable 3MFs and print indexes. Skip the assembly pipeline. |
| A design with an authored sequence for joining printed pieces, hardware or a device | The same catalogue and print outputs, plus illustrated assembly steps, the booklet, inventory and hosted viewer. |
| A part or kit that requires cutting stock | Cut list CSV, printable cut sheet, applicable full-size outlines and a PDF guide containing the list and drawings. Include these even if no guide exists yet. |
| A mixed catalogue | Check each complete ID for cut stock and assembly operations. Author missing steps and generate all applicable outputs during make-all. |

For plain parts, skip assembly renders, steps, inventories, PDF/HTML, viewer links and Pages setup. A family with many sizes still uses the plain-part path when each size is a standalone part. Put ordinary mounting notes in the README. Use an actual build sequence to decide whether a multi-piece print needs assembly instructions. After the catalogue checks, go straight to handoff. [Catalogue refresh standard](presentation/CATALOGUE_REFRESH.md)

## 2. Identify the source and run a pilot

1. Check `git status --short --branch`, the target remote and the normal build entry point. Trace `config/part_details/<full-id>/working.yaml` → `working_oomp_populate.py` → `working_oomp.py` → the production exporter → publication. Follow [the modular migration steps](PROJECT_WORKFLOW.md#modular-source-and-build) for legacy definitions. Record the active full OOMP IDs, production STL filenames and hashes, and existing print and guide locations. Keep fit samples, obsolete variants and user edits outside the generated active set.
2. Build one representative design with the project's actual filter. For a large catalogue, also try the extremes before the batch. Compare the rebuilt CAD and STL with the published geometry. If a shared default moved, find the difference and make the established design value explicit in the owning recipe. Retain existing project-specific dimensions and printer settings.
3. Edit the owning definitions and reusable generators. Put part-specific dimensions, variant descriptions and authored steps in the source YAML. Wire print generation after the production export and README generation after the outputs they link. Keep the target's normal entry points working. Use existing verified production meshes when the task covers documentation alone. [Render rules](RENDER_STYLE.md) · [README guide](README_GUIDELINES.md)

Before generating the print projects, map the physical BOM to [indexed printed pieces](PRINTED_PIECES.md). Copy `oomp_labels.py` and `bip_39_wordlist.txt` with the publisher. Regenerate labels from the full record. Check for six MD5 alpha characters and four BIP39 words before the piece suffix in the README, YAML, CSV and book manifest. Publish the child files, check each `_N` link and preserve all existing indexes. Verify the design README and, for assemblies, both the Parts page and the corresponding instruction panels.

## 3. Generate and slice the print projects

1. From the target root with the base checkout alongside it, run the installer below. Omit `--update-tools` for a first adoption. The installer preserves the target's existing `working_3mf.py` and printer template. If the base helper files have unrelated edits, take the helpers from a reviewed commit using `git show <ref>:presentation/scripts/<file>` and copy the bytes into `components/print_profiles/`. Commit the vendored files so regeneration works from a clean checkout.

   ```powershell
   python ../oomlout_oobb_version_5/presentation/scripts/adopt_print_projects.py . --update-tools
   python -m pip install -r components/print_profiles/requirements.txt
   ```

2. Feed `publish_print_projects` one ordered list of `SummaryPlate` records. Use one named plate per printable design or configuration. A plain part normally contributes one solid and one selectable object. Split kits into one object per physical piece, including repeated copies, and reconcile their counts with the printable BOM. Preserve scale, production orientation, validated relative placement (`keep_layout=True`), and existing one-based filament assignments. Split a kit that exceeds the bed across named plates for the same ID. Retain the project's dedicated writer for aligned multipart colour inlays.

For a very large catalogue, process individual projects incrementally and compose the summary in batches of at most nine meshes; validate hashes before reusing a completed result. Pagination cannot make one solid fit a smaller bed. Record oversized designs and ask which printer or explicit exclusion to use; never scale or split their geometry silently. Test the largest fitting and a representative small part as well as an oversized rejection. Flat plates may not need supports: verify that with the slicer before disabling them.

If an existing kit has its own validated machine or filament settings, keep that archive as the part's `working.3mf` and check its saved validation hashes before writing `plates.yaml`. Build the separate combined summary from its source recipe; do not overwrite the production kit with a generic profile. Check that the project build invokes both steps.
3. Put the combined files in `output/main/` and each design's files beside its STL in `parts/<id>/`. In both scopes use `working.3mf`, then `working_2.3mf` and so on, at most nine plates per file. Catalogue plate 10 is plate 1 in `working_2.3mf`. A filtered build updates the selected design files and leaves the combined set intact.
4. Let the publisher migrate `output/<id>_main/` files it identifies as generated. If an unindexed `parts/<id>/working.3mf` blocks publication, inspect its settings and provenance. A different hand-saved project can be moved byte intact to a documented reference path after checking its hash. Generate the canonical project once its path is available.
5. Slice a pilot with `python working_3mf.py --filter <id-fragment> --slice`. For release, use `python working.py --slice` where the target provides it, or the target's normal CAD build followed by `python working_3mf.py --slice`. Set `BAMBU_STUDIO_EXE` if required. Match the delivered archive and source hashes to `plates.yaml`. Check every local plate number, object count, filament assignment, G-code result and slicer warning. [Shared print writer](presentation/PRINT_PROJECTS.md)

## 4. Publish the catalogue and navigation

- Put **3D Print** in the root README and link the combined folder and `output/main/README.md`. Under **Parts** in each part README, call `render_part_print_summary()` or use the starter's `update_print_links()`. Show the 3MF link, printer, nozzle, material, plate choice, piece count and short print note. Keep source hashes, object and filament assignments and slice evidence in `plates.yaml`. Put the MakerWorld draft in the combined index.
- Lead the root README with what the design does, its verified credits and the standard AI notice. Link catalogue names and thumbnails to their part folders. Preserve handwritten content outside generated blocks. Copy the canonical STL byte for byte beside `oomp_id.txt` and the README at each `navigation_oobb/` leaf. Publish manufacturing files individually and omit ZIP bundles.
- Check the active ID set in the catalogue and per-part print scope. Check combined print coverage against the `source_stls` in each part index, as well as the complete design configurations: a kit plate may use the assembly ID while containing several other part IDs. Do not add duplicate component plates just to make the ID sets match. Investigate any missing source or configuration. Audit relative links and verify navigation STL hashes. Spot-check studio renders and thumbnails. Keep equivalent published images if a rerender differs only in encoding or negligible pixel noise. Keep caches, logs and temporary G-code out of the commit. Mark 3MF and PDF as binary in Git when publishing them.

## 5. Build assembly guides for the designs that need them

Apply the [required outputs](AGENTS.md#required-outputs-for-every-build) to each active ID. For cut stock, insert the list and all dimensioned sheets between Parts and the first operation. Generate direct links to the PDF guide, cut sheet and CSV above the hero in both READMEs. Verify all three from an empty output folder and again at the published revision.

1. Generate the manifest, inventory, component renders, book and viewer from the same source. Use the shared page plan. Page 1 is the cover, page 2 is technical details and page 3 is **Parts**. Start the 2 × 2 landscape A4 instruction grid after Parts and any cutting pages. Show cumulative CAD without arrows. Count each physical item at the step that introduces it. Follow the finished assembly with the planned **Build notes** and **Sketches** pages before the back cover. Keep the sequence and step images in the canonical part README. End the root **Assembly** section with its guide table.
2. Publish the part's HTML and PDF side by side. Set the viewer default to `page-01` in the composer. Link the cover back to the project's own GitHub repo and use the actual GitHub Pages URL for primary viewer links. Reuse the project's Pages workflow or adapt the phone-holder example. Inspect every rendered page. Check the public viewer anonymously at desktop and phone widths after deployment. Test cover, Parts, step navigation, printed-piece and hardware links and zoom. If deployment fails because the just-uploaded artifact is temporarily unavailable, inspect the run and retry it. [Assembly guide](ASSEMBLY_INSTRUCTIONS_GUIDE.md) · [Phone-holder Pages workflow](https://github.com/oomlout/oomlout_oobb_part_holder_phone_version_5/blob/4d5b03c67dd533e7ff055184617faecc55e12973/.github/workflows/assembly-viewer.yml)

Put Pages artifact upload and deployment in separate jobs. If the deployment temporarily cannot find its artifact, retry only the failed deploy job; rerunning a combined job can upload a duplicate artifact and make subsequent attempts fail.

## 6. Verify and hand off

Run the target's existing tests and check the staged diff. Stage only the current repo's scoped changes. On an authorized `main` rollout, push a normal commit, verify the remote revision and finish the live checks. Report the rebuild command, counts, links, slicer results and any checks still pending. Describe physical testing separately if any was done.

| Recent reference | Reuse this lesson |
| --- | --- |
| [Panel mount](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_panel_mount_version_5/commit/f333410421b8ca81b09fc22aa71fc2bdb1a4ec1b) | Four design folders supply six plates. Each box option includes the body and one rear plate. The optional cutter gets its own plate. Three designs get books. |
| [Turret](https://github.com/oomlout/oomlout_oobb_part_turret_version_5/commit/24d69844888e638c5934f3574ff399c285ed79a7) | Three layouts each contain ten selectable pieces. Preserve their nesting and two-colour roles. Keep the earlier 7 × 7 project with its distinct infill preset as a reference. |
| [Phone holders](https://github.com/oomlout/oomlout_oobb_part_holder_phone_version_5/commit/4d5b03c67dd533e7ff055184617faecc55e12973) | Four five-piece layouts retain their single-filament preset. Explicitly setting the original 5 mm shell corner radius restored byte-identical CAD, STLs and 3MFs after a library default changed. |
| [90-degree plates](https://github.com/oomlout/oomlout_oobb_part_plate_90_degree_version_5) | Use the plain-part path. The 13-design catalogue exercises pagination without an assembly stage. |
