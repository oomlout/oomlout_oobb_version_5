# OOBB assembly instructions guide

Use a signature-padded assembly book with four pictorial panels on each landscape A4 instruction page. The [10 mm spanner holder booklet](presentation/tool-holders/m10.pdf) demonstrates the reading order, with its printed halves and OOMP tool together on page 3. The [wave-drive manual](../oomlout_oobb_part_motor_gearbox_wave_drive_version_5/parts/oobb_part_motor_gearbox_wave_drive_version_5_12_to_1_reduction/assembly/assembly_instructions.pdf) illustrates the panel style for a multipart mechanism.

## Cut stock and assembly publishing

The default make-all and every selected-part build must publish the guide for each assembly and for any part that requires cutting stock. Use the resolved design and BOM to decide what applies, including plywood wraps, panels, rails, rods and other material supplied by length. For an assembly made entirely from finished pieces, include the complete parts and print lists and omit the cutting pages. A standalone print with no cutting or joining only needs its ordinary print documentation.

### Files for each design

Keep the source records in the full ID's definition. Include stable piece IDs, material, stock section or thickness, quantity, finished dimensions, units, optional grain or handedness, datum edges and machining operations. Specify whether kerf, trimming and end allowances are included. Generate all formats from the same resolved records.

- **Cut list (CSV)**. Give every cut piece or identical group a row. Include the ID shown on the drawing, quantity, material, finished length and, as applicable, width, thickness and orientation. Use explicit units. Pieces with different drill patterns need different labels.
- **Cut sheet (PDF)**. Show a printable, dimensioned layout, part labels, counts, stock specification, datum and front edges, drilling centres, diameters and depths, and any parts to trim before fitting. Identify schematic views and scale. Supply full-size SVG or DXF outlines for machine cutting where applicable. Separate outlines, holes and annotations. Give the builder a dimension to check after import.
- **Assembly guide (PDF)**. Include the actual readable cut list, all cutting diagrams, drilling detail and stock preparation in the PDF itself, before the operations that use them. Include printed, purchased and cut items in the inventory. Show the same piece IDs in the steps. Keep the standalone cut sheet and list available separately, even when they also appear in the book. A hyperlink, an inventory total or an image of the completed unit alone is insufficient.

For new projects use `parts/<full-id>/assembly/` with `assembly_instructions.pdf`, `cut_sheet.pdf`, `cut_list.csv` and the companion files below. Preserve established filenames in existing projects. Record the actual paths and page roles in the manifest. Keep the guide and drawings available as individual files.

### Build and check

1. After geometry validation, generate the cut data and diagrams. Render the guide, standalone sheets, contact sheet and viewer from that plan. Use `page_plan(step_count=..., cut_sheet_count=N)` in the shared composer. With N positive, render one `cut_list` page and N numbered `cut_sheet` records after Parts. Add these handlers to local composers before passing the count. A native composer may keep its layout if it includes the same content.
2. Generate direct links above the main image in the root and part READMEs, including a labelled row per variant. Link to the committed files with exact case. Link any hosted viewer separately. Follow the [README guidelines](README_GUIDELINES.md#catalogue-layout).
3. Run a clean make-all and a selected-ID rebuild with the documents initially absent. Verify paths, nonzero file sizes, CSV rows, cut lengths and counts against the resolved BOM. Check drawing extents and hole datums against production geometry. Verify the expected PDF pages in the manifest, extract the list text and render the pages to inspect the diagrams. Check sheet labels, step references, page order and viewer parity. Regenerate documentation when dimensions or quantities change.
4. Add a regression for missing assets, stale dimensions and broken links. Fail publication if any required output or section is missing. Check every linked file is staged, and after an authorized push open the GitHub README links at the published revision. Report direct PDF, sheet and list links in the handoff.

## Single-file offline guide

Use the [offline publisher](presentation/scripts/assembly_offline.py) after saving the final PDF. Install PyMuPDF and run the [template installer](presentation/scripts/adopt_template.py) from the target repository. For an existing project, refresh the publisher, verifier and HTML template together. Check local changes before using `--update-tools`.

```python
from presentation.scripts.lib.assembly_offline import publish_offline_guide

html = publish_offline_guide(
    pdf=folder / "assembly_instructions.pdf",
    title=title, project_url=github_url,
    slides=slides, step_count=step_count,
    attachments={"Cut sheet": cut_sheet_path, "Cut list": cut_list_path},
)
```

Omit the attachments argument for a book with no companion documents. Each slide needs a sequential ID (`page-01` onwards), one-based number, label, kind and list of assembly step numbers (empty on non-instruction pages). The publisher renders each PDF page and extracts its web links directly. It rejects mismatched page and step sequences. Preserve the source documents and link the generated HTML and PDF individually.

For an isolated browser check, install Playwright and Chromium with `python -m pip install playwright` and `python -m playwright install chromium`. Run `python presentation/scripts/lib/verify_offline.py assembly_instructions.html assembly_instructions.pdf cutting.pdf cut_list.csv` with the actual paths in download order. Omit unused attachments. The check opens a copy of the HTML alone, navigates desktop and phone layouts offline, checks print output and compares every downloaded file byte for byte.

Every assembly build publishes two complete individual files. Supply the full printable PDF and a self-contained HTML edition with every PDF page in order. Embed the page artwork, styles, scripts, fonts or glyph paths, and a downloadable byte-identical copy of the complete PDF. Embed the cutting and print documents when applicable. Keep original individual downloads available. A hosted viewer is an additional option.

Copy only the HTML file to an empty folder and open it with networking disabled. Start on the cover. Check navigation, zoom, printing every page and saving the embedded PDF. Compare the saved bytes to the published PDF and check that the cut list, cutting diagrams, assembly sequence and final pages match. Fail publication if the page count, order or downloads differ or the guide needs adjacent files or a network connection. Include direct **Offline assembly guide (HTML)** and **Full assembly guide (PDF)** links in the root and part READMEs.

## Page and typography

- A4 landscape: 297 x 210 mm, 6 mm outer margins, 4 mm gutters.
- Four panels in a 2 x 2 grid, read left to right, then top to bottom. Each panel is 140.5 x 97 mm.
- The landscape A4 page is the default presentation unit in both the PDF and HTML viewer. Show steps 1-4 together, then 5-8, then 9-12. Do not substitute one-step screens for these pages. A final incomplete instruction page retains the same grid with unused positions blank; covers, details, the completed view and inventories remain separate pages.
- White paper, heavy 3 pt pure-black (#000000) outer borders and 1.1 pt pure-black component-box borders, 3 mm outer corner radius. All text is black. Do not draw insertion arrows. Do not use teal or yellow for typography.
- A plain 27 pt Consolas black step number is the only heading. No title, action sentence, captions, legend, parts-box heading, page footer or other explanatory text on the panels. Put preparation, numbered actions, step illustrations and notices under Assembly in the project, version or part's main README.
- Use Segoe UI Semibold for part names and cover headings, Consolas for step numbers and URL prefixes, and Consolas Bold for URL codes. Use Helvetica and Courier fallbacks where needed. Part names remain 7 pt. URL codes are smaller at 6.4 pt bold, with a still smaller 4.8 pt regular prefix. Quantities are 5.8 pt regular. Step thumbnails are 8.5 mm high, reduced from 10 mm.
- Place the large assembly diagram to the left. The small parts box sits at the top right, 34 mm wide. Its height follows the number of part types, up to four.
- Each parts entry shows its image first. For quantities above one, set the small black count (`x2`, `x12`) just outside the lower-right edge of the thumbnail. Leave 1 mm between the image and the **left** edge of the text. Reserve the gap and measured label width inside the cell before fitting the image. Apply this to both step panels and the parts inventory. Omit `x1`. Use no spaces, no badge, and no coloured or oversized quantity.
- Put the part name just below the thumbnail. Put a clickable compact alpha link below each printed piece and hardware item. Use the [indexed piece convention](PRINTED_PIECES.md) for prints. Omit QR codes. Measure the wrapped name height and leave only 0.65 mm before the URL text box. Keep the URL on a shared baseline: the prefix is small and regular; the code is larger and bold, with optical emphasis comparable to the heavier part name above it. Preserve thread, length and head form in screw names. Include spacer dimensions in its visible name: `Spacer 7mm OD 12mm depth`. Keep other secondary dimensions in companion notes.
- Keep text at the specified readable size. Split overfull operations rather than squeezing or clipping text. Hardware thumbnails identify parts; they are not to a common scale.

## Assembly diagrams and step grouping

Use actual current OpenSCAD production meshes rendered in Blender, with orthographic projection and soft lighting. Preserve the established material colours in the CAD, including the previously assembled parts. The black-text rule does not recolour the physical parts.

Keep the complete assembly-so-far in every panel. Its motor, base, installed fasteners and other fitted parts stay in their proper positions, even when naturally hidden by later parts. Do not repeatedly switch to isolated parts or omit the motor. Keep the camera consistent. Use a supplementary inset only when the cumulative view cannot show an essential operation clearly.

Combine related actions. For example, load the cage's twelve captive nuts and lower the cage in one panel: draw the cage exploded above the assembly, and the nuts exploded underneath that cage. Show every instance, not one representative roller with an implied quantity. The inventory box counts each newly added physical item once.

Align each fastener with its hole. Show direction through alignment and clear separation, without arrows. Multiply the authored explosion offsets by 1.35 by default, and use tighter camera framing to keep the parts readable. Expose the nuts below the receiving part before that part is lowered; preserve radial alignment for side-loading clamp nuts and screws.

Do not combine steps that conceal required access. Tighten cage screws before fitting the output bearing. Load base nuts before closing the case. For this drive, the six M3 x 30 case socket caps enter from the top, into nuts underneath the base; the four motor screws are M3 x 8 countersunk, flush with the plate. Cage screws are now M2 x 20; their raised seats leave 1.6 mm nominal tip clearance above the lower cage face.

## OOM.LT part links

For purchased hardware, pass the verified OOMP record to `oomp_labels.printed_codes(record)`. It returns the six-character MD5 alpha code and the four-word BIP39 phrase. Draw `oom.lt/a/{code}` and link it to `https://oom.lt/a/{code}`. Retain `https://oom.lt/bip/{word1_word2_word3_word4}` in the CSV and manifest. Do not truncate either label or append a piece index to purchased hardware.

Reuse an exact existing OOMP identity where available. For a printed piece, append `_N` to the parent alpha code without rehashing. Keep its child folder ID, indexed alpha link, BIP39, MD5 and OOMP links in the manifest and CSV. Show the alpha link under its thumbnail on the Parts page and in the step introducing it. Preserve separate entries for repeated prints. Hardware without an exact matching catalogue record uses an explicitly project-local identity. Preserve the full ID, MD5, alpha code, URL and identity provenance in the manifest and CSV. Generating a code or a PDF hyperlink does not register a redirect with oom.lt. Do not claim local codes are already published; keep redirect verification separate from code generation. Never substitute a different screw head or drive just to get a catalogue match.

Identical purchased items in different roles may share a code, such as the motor and shaft-clamp M3 x 8 countersunk screws. Reject only collisions between different full identities. Count one complete motor, not its six render meshes.

## Editable source and regeneration

Author the style, part labels and complete step sequence in `working_oomp_populate.py`, using explicit multiline dictionaries. Continue through `working_oomp.py` and `working_scad.py`. Reusable helpers use `copy.deepcopy`, `kwargs.setdefault` and `**kwargs`. Do not edit generated PDF or PNG files by hand.

The reference functions are `define_assembly_card_style()`, `define_assembly_part_labels()` and `define_assembly_cards()`. The panel recipe has:

- Use `title` and `action` for the main README's written sequence. Keep the print panels pictorial.
- `add`: named CAD instances consumed for the first time in this step.
- `move`: XYZ explosion offsets in millimetres from final assembly coordinates.
- `targets`: optional retained intermediate insertion offsets for mechanical explanation; version 4 does not render arrows.
- `eye` or `underside`: optional camera changes when genuinely required.

The renderer includes the cumulative set of added instances automatically. `components/wave_drive/assembly_cards.py` audits inventory, resolves alpha labels, stages Blender, composes the PDF and renders review PNGs. `render_studio.py` uses the production meshes and renders the cumulative views plus an assembled book-cover image.

Store everything under `parts/<configuration-id>/assembly/`: `assembly_instructions.pdf`, `assembly_manifest.json`, `parts.csv`, `cards/`, `pages/`, `contact_sheet.png`, `validation.json`, and `render/` for mesh cache, raw renders and editable scenes. Keep old styles under `parts/_archive/`; do not create a root presentation folder.

`python working.py` regenerates geometry, validation, renders and instructions. `python working.py --assembly-only` rebuilds instructions from validated current meshes and rejects mechanical changes that need a full build. `--scad-only` and `--no-renders` skip graphical manuals. The print pack includes the current PDF, inventory, manifest and individual panels.

## Book structure and printing

Keep part-specific text and options in `config/part_details/<full-id>/working.yaml` and pass them through populate to `define_assembly_book()`. A separate reusable `assembly_booklet.py` composes the book from the audited production inventory and rendered diagrams.

Use the [shared page plan](presentation/scripts/assembly_book_pages.py) when composing the PDF. Save its ordered page records in the assembly manifest and use them for the viewer, page images and validation report. The cover is page 1 and technical project details are on page 2. Put the printed-parts and OOMP inventory together on page 3 so the builder can gather everything before step 1. Instruction pages start on page 4 for designs without cuts, or after the last cutting page for designs with stock preparation. Follow the last instruction with the full-page, numbered finished-assembly view. Use write-in pages immediately before the back cover for the padding needed to bring the total to a multiple of four.

| Page | Example with twelve assembly operations |
| --- | --- |
| 1 | Front cover |
| 2 | Project details |
| 3 | Printed parts and OOMP hardware |
| 4 | Steps 1–4 |
| 5 | Steps 5–8 |
| 6 | Steps 9–12 |
| 7 | Step 13, completed assembly |
| 8 | Back cover |

A four-operation book uses page 4 for steps 1–4 and page 5 for the completed assembly. Page 6 is **Build notes**, with 9 mm writing lines. Page 7 is **Sketches**, with a 5 mm dot grid. Both carry the project name and fields for the date and build revision. Page 8 is the back cover. With one padding page use Build notes, with three use notes, sketches, notes. A complete signature needs no extra pages.

When adapting an existing composer, import `page_plan` in place of its local page-order routine. Pass the number of authored operations as `step_count`. The `parts` record is the inventory and the `summary` record is the completed view. Derive `parts_summary_page` from the one-based position of `parts` in the manifest. Check the opening roles (`cover`, `details`, `parts`, any cutting pages, then `instructions`) in the PDF review and rebuild the page images, contact sheet and viewer from that PDF.

Use a print-oriented cover with a heavy perimeter rule, the solid black Oomlout symbol without lettering, a clear title, one technical subtitle and the GitHub project name. The reference title is `Wave drive`, with `{reduction}:1 reduction / NEMA 17 drive` underneath. Centre the actual assembled CAD below the header rule. The back cover contains the same symbol and border, without repeating the title and subtitle.

Use the unshaded vector artwork from `C:/gh/oomlout_media/logos/logo_vector_unshaded/oomlout-LOGO-unshaded-vector.svg`. Keep an unchanged source copy inside the project. The source symbol occupies the first three compound subpaths; the later subpaths form lettering. Preserve those first three paths, remove lettering and render the symbol in pure black. Save the derived vector in the part's assembly/assets folder and track the source hash. This is vector processing, not an AI-generated substitute logo.

Write part-specific inner-cover details in the source definition. Use direct technical bullets for the reduction, motor dimensions, roller, bearings, screw joints, build command and verification status where relevant.

Title page 3 **Parts**. Use the booklet’s black outer rule, heading type and running project name on both the inventory and write-in pages. Inside the inventory, give printed and purchased OOMP items separately outlined panels. Fit the panels and grid to their contents. Crop transparent margins on the source CAD thumbnails so a two-item inventory can show two large, recognizable objects and a long list can use additional rows. Keep names directly under each image, repeated quantities at its lower right and clickable codes under both printed and purchased items. Derive both panels from the same production manifest and merge identical purchased items by full identity across different roles. Count a complete motor once and reconcile the quantities against the physical assembly inventory.

Use the [shared ReportLab sheets](presentation/scripts/assembly_book_sheets.py) in the book composer. For `parts`, call `draw_parts_page(pdf, data=data, raw=output/"render/raw")` after creating `summary_inventory`. For `spacer`, call `draw_workshop_page(pdf, data=data, page=page)` and use that record’s title in the HTML selector. A partially filled instruction page keeps its empty grid positions.

The finished-assembly page shows the result after the final operation. Draw the step number and the boxed view, keep the motor visible and count each component only at the step that introduces it. The twelve-operation example includes this view in `cards/step_13.png`.

The PDF contains landscape A4 logical pages in reading order. Apply booklet imposition once in the print workflow. The multiple-of-four page count places the covers correctly. Printer paper size and scaling determine the folded booklet size. To preserve the full A4 instruction-page size, choose a suitable larger sheet or print the logical pages as a bound document at 100%.

## Review

Audit that every printed part, bearing, roller and fastener is introduced exactly once. Confirm all previous instances persist in every following panel. Check insertion directions, underside nut pockets, screw head forms and screw length conventions against the CAD.

Render every PDF sheet and inspect at its actual printed size. Check all four panels, inventory text, quantities, links, the gap between each thumbnail and its quantity and the visibility of the receiving parts. Automated checks must reject overflow, wrong paper orientation, coloured text, unexpected prose, missing part codes and stale geometry hashes. Keep a page contact sheet and individual panel PNGs.

Written notes retain the AI-generated notice and physical validation status. The panels intentionally omit those extra words at the user's request. A digital fit check does not establish a successful physical build.

[![Steps 1–4 of the 10 mm spanner holder on one landscape A4 page](presentation/tool-holders/m10-steps.png)](presentation/tool-holders/m10.pdf#page=4)

## Standalone instruction viewer

Use [the reusable page-viewer template](presentation/templates/assembly_page_viewer.html). Populate `__TITLE__`, `__PROJECT_URL__` and `__DATA__` from the same audited book manifest. The payload contains `slides` (page ID, label, number, kind, step numbers, image key and normalized link rectangles), embedded `images`, `start`, `layout`, `paper_mm` and `step_count`. Set `start` to the ID of page 1 and `layout` to `a4-landscape-four-step`. The KALLAX `components/kallax/assembly_viewer.py` is a working page-export adapter.

Generate assembly_instructions.html beside the PDF. Embed the exact rendered PDF pages as data URIs, with inline CSS and JavaScript and no CDN dependencies. The default view is the front cover. Next advances to technical details, then Parts, then the first instruction page. Navigate by whole pages, using labels such as "Steps 1-4" and "Steps 5-8". Keep the same page order, borders, typography, inventories and spacing as the PDF. Extract PDF hyperlink rectangles into clickable HTML overlays so printed-piece and hardware links remain usable. Compare the link targets on each slide with its PDF page.

Provide previous/next page controls, arrow keys, touch swipes, a page selector, zoom and a user-activated full-screen button. Include every manifest page once, including spacers. On narrow screens retain the landscape sheet and provide zoom/pan; do not reflow the four panels into single-step screens. Individual panel PNGs remain secondary assets for written instructions and close inspection. Browser printing must produce the same A4 landscape pages, with navigation hidden. Verify the front cover opens first, then check the inventory and its links, page ranges, keyboard navigation, endpoints, zoom and narrow layouts in a real browser.

On the cover use one technical subtitle, such as 12:1 reduction / NEMA 17. Put the full GitHub URL underneath the project name, with both inside the print margin. Link the catalogue name and thumbnail to the part or version folder containing the complete written sequence. Link each viewer to the deployed GitHub Pages guide. Check that opening the anonymous public URL shows the front cover and that page navigation works. Label the offline download and PDF separately. Publish only when authorized.
