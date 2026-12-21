# OOBB project presentation workflow

Create a technical README, CAD illustrations and a short assembly manual for an OOBB project. This folder is a reusable repository template and agent handoff, not an installed Codex skill.

**AI-generated workflow and example.** The documentation, scripts and example images were created with AI assistance and may contain mistakes. Digital checks do not establish a successful physical build.

Read [STYLE.md](STYLE.md), [the research notes](research.md) and the parent [render rules](../RENDER_STYLE.md) before starting. The current reference implementation is [the KALLAX example](examples/kallax/README.md). Preserve user-specified colours and assembly details even when they differ from the default palette.

For a catalogue of individual mounting plates, use [the catalogue workflow](CATALOGUE.md). The root `oobb-present.bat` command runs from a part folder through PATH; `oobb-present --all` builds the tracked catalogue and its README index.

For a compact version-five OOBB catalogue refresh, follow [CATALOGUE_REFRESH.md](CATALOGUE_REFRESH.md) and its [project rollout notes](CATALOGUE_REFRESH_PROJECTS.md). That standard uses folder-based discovery, no full part/file inventory in public READMEs, and one canonical copy of each finished render. It also covers generation-code repairs and full-catalogue validation; [history replacement](CATALOGUE_HISTORY_RESET.md) is a separate final phase when authorized. Its catalogue-specific rules take precedence over the older catalogue index and duplicate-image layout described here; multipart assembly packages keep their existing workflow.

## Deliverables

Choose the outputs that fit the project. A flat-plate catalogue can stop at individual printable files and part pages. A multipart kit can also supply an assembly book, an offline viewer and an editable slicer project.

| Output | What the project provides | Workflow |
| --- | --- | --- |
| Landing and version READMEs | The landing page explains the design, credits its inspiration and identifies its AI origin. Each version row links a thumbnail, build folder, hosted HTML guide and printable PDF. The part or version README contains preparation, numbered actions, clickable step images and fit notes. | [README guidelines](../README_GUIDELINES.md) |
| Part catalogue and manufacturing files | A folder tree leads to each full OOMP ID. The part folder holds its dimensions, metadata, render and individual STL, SCAD, DXF or artwork as applicable. Every printable navigation leaf also holds a byte-identical copy of the production STL. | [Catalogue refresh](CATALOGUE_REFRESH.md) |
| CAD illustrations | Production geometry supplies the studio, assembled, exploded and detail views. Use a workshop photo as the lead image when available. Link small step images to the full-size illustrations. | [Render style](../RENDER_STYLE.md) and [technical presentation style](STYLE.md) |
| Assembly book and viewer | `parts/<configuration-id>/assembly/assembly_instructions.pdf` places printed parts and OOMP items on page 3. Numbered instructions follow in a 2 × 2 landscape A4 grid. The adjacent `assembly_instructions.html` opens on the front cover and embeds the same pages and hardware links. It supports zoom, navigation and offline printing. | [Assembly book guide](../ASSEMBLY_INSTRUCTIONS_GUIDE.md) and [viewer template](templates/assembly_page_viewer.html) |
| Parts list and build records | `parts.csv` carries printable and purchased quantities. The assembly manifest records identities, [indexed printed-piece links](../PRINTED_PIECES.md), hardware links and the step sequence. Editable scenes, page and panel PNGs, a contact sheet and validation results support review and regeneration. | [Assembly inventory](../ASSEMBLY_INSTRUCTIONS_GUIDE.md#oomlt-part-links) and [presentation data contract](DATA.md) |
| Editable P1S print kit | `parts/<kit-id>/working.3mf` contains the pieces for a complete kit on named plates. Each physical copy is selectable, filament follows its role, and multipart labels stay aligned. Validate the object and plate assignments and slice the kit before release. | [P1S print kits](P1S_PRINT_KITS.md) |
| Repository and per-design printer files | `output/main/` contains all printable designs. Each `parts/<id>/` contains its own `working.3mf` and `plates.yaml` beside the STL and README. Both projects use up to nine plates per numbered 3MF. The YAML lists sources, assignments and slice results. | [3D printer file workflow](PRINT_PROJECTS.md) |
| Project summary and MakerWorld draft | Browse the compact plate table in `output/main/README.md`. Find the MakerWorld draft in `output/main/plates.yaml`. Each part README shows that design's download and plate choices under **Parts**. | [Project summaries](PROJECT_SUMMARY.md) |
| Generator component reference | The shared library provides a browsable HTML index, per-component detail pages and READMEs, preview images and a JSON index for tools. | [Component documentation generator](../README_GENERATOR.md#documentation-generation) |

Use the [shared page plan](scripts/assembly_book_pages.py) and [Parts, Build notes and Sketches layouts](scripts/assembly_book_sheets.py) in a project’s booklet composer. For the [tool-holder PDFs distributed here](tool-holders/README.md), run `python presentation/scripts/build_tool_holder_booklets.py` after the holder project's normal build or guide export. The command reads each design's validated PDF, manifest and part renders, lays out its inventory and write-in sheets, and refreshes the short-filename copies and example image. Use `--project PATH` for a different location of the populated holder checkout.

For multipart assembly project landing pages, follow the newer [README guidelines](../README_GUIDELINES.md): description, inspiration credit, standard AI notice and a versions table linking each build's README, hosted HTML instructions and PDF. That layout takes precedence over the four-section landing layout below.

The general presentation package used by the KALLAX example has this layout. Multipart book builds use the version-specific assembly directory above.

```text
presentation/
  README.md                    # assumptions, status, rebuild commands
  project.json                 # reviewed quantities, paths, links and text
  assembly-guide.pdf           # published manual
  parts.csv                    # portable quantities and part references
  research.md                  # primary sources and resulting decisions
  images/                      # published PNGs, visibly labelled AI-generated
  raw/                         # unlabelled CAD render intermediates
  scenes/                      # editable Blender scenes
  scripts/                     # project build and assembly audit
    lib/                       # vendored helpers from this folder
  templates/README.template.md
  qa/                          # reports, logs and contact sheets
```

The root README uses relative image and STL paths so it works in a clone and on a branch. It contains one generated block between `<!-- oobb-presentation:start -->` and `<!-- oobb-presentation:end -->`. Content outside that block is preserved. A first build prepends the block; inspect the existing README and explicitly remove obsolete boilerplate or broken links during migration.

The four-section README template uses **Summary**, **Details**, **Parts** and **Assembly**. Summary shows the finished project in use and explains that this is an entirely AI-generated coding project: the included outputs usually work, but the main reason for publishing is to provide a starting point for others' modifications with their own AI tools. Details shows assembled printed parts only; Parts shows an exploded assembly or a named catalogue sample. Assembly has no hero: each numbered step contains a generated thumbnail linked to its full-size image. Follow [STYLE.md](STYLE.md#readme-design) for hardware-only tables and complete versus representative lists.

Keep production geometry in its existing folders. Copy the final relevant PNGs beside the actual catalogue STLs as required by the render rules. Treat `presentation/` as the published package; `raw/`, scenes and QA files are working assets.

## Agent procedure

1. Inspect the project, its `AGENTS.md`, the production STL/SCAD files, print-plate information and earlier user corrections. Record an assembly inventory. Count repeated pieces explicitly. Never infer a quantity from the number of part types.
2. Check how the fasteners seat. Measure hole axes, pocket depth, hex orientation and contact faces in source geometry. Write an axial or dimensional stack before rendering. Distinguish a rod, screw, bolt, ordinary nut and coupling nut. List what is confirmed by the user, derived from CAD, selected from a catalogue and still assumed.
3. Verify hardware links. Use local OOMP records for discovery, then inspect the public repository entry. Record the exact ID, URL, date and any mismatch. A reachable URL alone is insufficient. For M6 fully threaded hex-head fasteners, the current OOMP catalogue uses `hardware_set_screw_...`; `hardware_bolt_...` denotes partial thread. Never substitute a grub screw based on the phrase "set screw". Do not invent an OOMP ID when no suitable entry is found.
4. Research two or three relevant primary examples. Record what is adopted and why. Keep the writing specific to the build; avoid copying navigation chrome or marketing language from the reference websites.
5. Run `python presentation/scripts/adopt_template.py <project-directory>` from this base repository. It copies helpers and a README template; it does not replace CAD or the project README. Use `--update-tools` only when refreshing an existing vendored copy intentionally.
6. Create `presentation/project.json` using [the data contract](DATA.md) and the worked example. Add a project-specific CAD renderer and manual builder. Keep original meshes intact. Use generic hardware only when its assumed dimensions and simplifications are disclosed.
7. Render the finished object in use, assembled printed parts without hardware, an exploded assembly or named sample, and the individual assembly stages. Use an orthographic camera and actual source meshes. Adjust camera aspect ratio so small hardware is legible. Use a section drawing where a render cannot show a captive nut. Generate actual thumbnail files for the numbered Assembly steps.
8. Build the README, CSV, PDF and published image variants. Include the AI notice in the README, the manual, every published image and the build notes. Use the same part references and quantities throughout. Generate the BOM from the manifest rather than manually retyping it.
9. Audit the scene counts and hardware positions with a project-specific read-only script. Run the generic validator. Render every PDF page and visually inspect it at readable size. Check the actual README preview, image captions, table wrapping, long links and the mobile-width fallback. Fix defects and rebuild only what changed.
10. Hand off the local files, not a claim of physical validation. Document build commands, software versions, assumptions, superseded variants, source hashes and remaining checks. Do not commit, push or publish unless requested.

## Reusable commands

```powershell
python presentation/scripts/adopt_template.py 'C:/path/to/project'
python presentation/scripts/build_readme.py 'C:/path/to/project'
python presentation/scripts/validate_presentation.py 'C:/path/to/project'
```

`build_readme.py` uses Pillow to generate assembly thumbnails; `adopt_template.py` uses the Python standard library. `manual_layout.py` needs ReportLab. Validation needs Pillow and PyMuPDF. Blender runs the project renderer with its bundled Python. The example used Blender 5.2 with Cycles/OptiX and a Windows Segoe UI font; the manual helper falls back to Helvetica if Segoe UI is unavailable.

The main README table lists hardware only. State whether quantities cover one complete assembly or a named sample. Keep the complete printed/hardware inventory in the CSV and manifest. Hardware names and OOMP IDs link to canonical OOMP pages; six-character MD5 alpha codes derived from the catalogue record link to `https://oom.lt/a/{code}`. Use four words for BIP39 links. Follow [indexed printed pieces](../PRINTED_PIECES.md) for child labels. Record redirect verification separately from code identity. Do not substitute supplier links. Missing records remain pending only with an accepted draft exception.

Write in two passes: retain the full technical draft as source notes, then reduce published text to short actions and essential dimensions. Use "Installation", not "Installation and checks". Keep validation records in the agent handoff; omit testing commentary from the public instructions.

## Review checklist

- Assembly quantities match the user-confirmed arrangement.
- Summary includes the AI-generated coding origin, included outputs and purpose as a starting point for others' AI modifications.
- Recessed heads, retaining nuts, spacers and couplings are geometrically present, not merely named in captions.
- Nominal, measured, inferred and tested statements are clearly distinguished.
- Purchased part identity, thread, head form and length are checked against the linked record.
- Published images carry an AI-generated notice; raw intermediates are not used as public README images.
- Every part link and local image target resolves. Catalogue links have recorded inspection evidence.
- Guide pages are visually checked, with no overlaps or clipping.
- No physical fit, torque, print strength or load claim is made without evidence.
- Scripts can run from a different working directory and return a nonzero exit code on failed validation.

## Host the assembly viewer on GitHub Pages

Keep the standalone `assembly_instructions.html` in the part or version folder.
Use the project's existing Pages workflow and public route when present. For
a project without a Pages workflow, use [the assembly viewer workflow](templates/github_pages_assembly.yml)
as `.github/workflows/assembly-viewer.yml` and select GitHub Actions as the
Pages publishing source. It deploys the tracked standalone viewer files and
an index. The default public path mirrors the file path, for example
`https://<owner>.github.io/<repo>/parts/<id>/assembly/assembly_instructions.html`.

Update the README generator or template with the final absolute Pages URL
and regenerate the root and part READMEs. Verify that each URL serves the
interactive viewer anonymously. Check that it opens on the cover and that the
Parts page is accessible through the page selector. Use separate, clearly
labelled links for offline HTML downloads and PDFs.

## Updating an existing presentation

Make an assembly correction before a cosmetic revision if the correction affects the images. Update the manifest, renderer, diagrams and instructions together. Re-render all affected views; do not leave a visually unchanged hero based on an obsolete assembly. Preserve previous source files but mark superseded variants clearly. Refresh copied images in the active part folders and redirect old top-level build commands to the current workflow.
