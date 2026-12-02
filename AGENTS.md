# OOBB project instructions

Link catalogue names and thumbnails to project, version or part folders so GitHub shows the files and README together. Follow README_GUIDELINES.md for catalogue photography, CAD examples, source credits and assembly links. End the catalogue Assembly section with its guide table. Generate the full illustrated steps in each part or version README.

For illustrated step-by-step assembly manuals, follow [the assembly instructions guide](ASSEMBLY_INSTRUCTIONS_GUIDE.md): signature-padded books with four numbered panels per landscape A4 instruction page, cumulative CAD without arrows, quantity labels 1 mm outside each thumbnail’s lower-right edge and compact MD5-alpha typography, authored in the normal populate pipeline.

The HTML assembly viewer must default to those same four-step landscape A4 pages, starting with steps 1-4. Navigate by page and preserve the 2 x 2 grid on narrow screens with zoom/pan. Individual step images are secondary assets, not the default viewer layout.

Before creating or revising presentation renders, read the [OOBB render style guide](RENDER_STYLE.md). Apply it to renders made with this library in downstream OOBB projects as well.

For project README images, illustrated assembly instructions or repeatable presentation packages, also read [the presentation workflow](presentation/README.md) and [technical presentation style](presentation/STYLE.md). Use its AI-generated notice, verified hardware links, part manifest and render-and-review process. Preserve explicit user requirements.

For project READMEs, follow [the README guidelines](README_GUIDELINES.md). Place the project description and verified inspiration credit at the top. Explain that this is an entirely AI-generated coding project, the source is largely unreadable by humans, usable generated files are included, and publication lets others modify it with their own AI tools. The image/error notice alone does not replace this explanation. Multipart assembly projects use a versions table with an image, description, version README, hosted HTML instructions and PDF download.

Build new part projects through `working_oomp_populate.py`, `working_oomp.py` and a `working_<function>.py` module for each output (for example `working_scad.py` and `working_navigation.py`). Wire these stages into make_all so a clean checkout can regenerate the catalogue and printable files without an AI session or a previous build. Keep project dimensions in the populate definitions. Use editable `**kwargs` defaults at the top of routines, explicit multiline dictionaries and a named empty list followed by a separate `.append(...)` for each record.

For printable parts, copy the final production STL into its taxonomy leaf in `navigation_oobb` on every build. Keep its canonical filename and verify that the leaf copy matches the canonical STL byte for byte. Place the copy beside the leaf README and full OOMP ID after the STL export succeeds.

For a version-five catalogue refresh, read [the catalogue refresh standard](presentation/CATALOGUE_REFRESH.md), [project rollout notes](presentation/CATALOGUE_REFRESH_PROJECTS.md) and, when a history reset is authorized, [the Git reset procedure](presentation/CATALOGUE_HISTORY_RESET.md). The refresh includes focused generator/build-code repairs, compact READMEs without file inventories, directory-based discovery, printable STLs at navigation leaves and canonical studio images. These documents define planned work; they do not themselves authorize changing other repositories or resetting history.

For Bambu Studio P1S print kits, follow [the print kit workflow](presentation/P1S_PRINT_KITS.md) and use the [editable-copy writer and validator](presentation/scripts/p1s_print_kit.py). Publish the complete editable kit as `parts/<kit-id>/working.3mf`, replacing the existing file through a validated temporary archive. Give every physical piece its own selectable object and role-appropriate filament assignment; preserve aligned multipart labels. Keep generator, instructions, thumbnails, manifests and print-pack filenames consistent. The full workflow records the V9 colour mapping: black inner roller and bearing frame, teal shells/insert/spacers, yellow clamps. Validate the object/part/plate records and slice the intended deliverable before releasing the kit. Repeating the manual filament-change/save/reopen test is not required for this established writer.

For project summaries and MakerWorld print profiles, follow [the project summary workflow](presentation/PROJECT_SUMMARY.md). Generate one named plate per complete printable design, group at most nine per file (`working.3mf`, `working_2.3mf`, etc.), and generate `plates.yaml` with each file's plate numbers, source STL paths and print notes.

## Manufacturing files in Git

Publish SCAD, STL, DXF, artwork and instructions as individual files in their part folder. Link to those files or the folder from the README. Omit ZIP bundles from generation, staging and commits, including print kits, label packs and navigation copies.
