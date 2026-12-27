# OOBB project README guidelines

For project overviews, use the [workshop templates and reviewed examples](presentation/workshop/README.md). Keep real photographs first and include a separate Blender scene in use. Use actual OOMP hardware models. Default to M6 hex bolts and select M3 countersunk screws for countersinks or socket caps for flat seats. Show general plates as building elements in mechanical constructions. In each AI guide give the exact full-ID recipe, input dimensions, expected outputs and checks. Preserve existing local credits, notices and assembly downloads.

Start with the project name and a plain description of the object: what it does, what it fits and what files the repository provides. Credit the inspiration immediately afterwards, linking both the specific source and its creator. Verify the creator's name rather than inferring it from a URL.

Keep paired `README.md` and `README_AI.md` files at the project root and in generated canonical part folders. The overview shows the purpose, images, fitting guidance and downloads. The AI guide links the `config/part_details/<full-id>/working.yaml` inputs, reproducible commands, design evidence and open checks. Keep handwritten notes outside the generated README markers. Provide `python action_generate_readmes.py` for refreshing documentation from existing outputs. [Modular project workflow](PROJECT_WORKFLOW.md#modular-source-and-build)

In the design README, show each [indexed printed piece](PRINTED_PIECES.md) under **Parts** with a linked thumbnail, name, plate, six-character MD5 alpha link followed by `_N` and direct SCAD and STL downloads. Show the four-word BIP39 link on each child README with `_N` after the last word. Keep the full kit link above the table. Repeat the relevant printed links with each assembly action. Keep the combined printer project under **3D Print** on the root README.

Include this standard message near the description:

> This is an entirely AI-generated coding project. The source code is largely unreadable by humans, but usable generated files are included. It is published so others can use their own AI tools to understand, modify and regenerate the design.

Describe any untested physical properties accurately for that project. Retain the separate notice: “AI-generated CAD images and instructions. Errors possible.” Do not claim generated files or hardware have been validated beyond the checks actually completed.

When a project has a workshop photo, use a resized copy as the main image and link it to the original. Credit related designs pictured in the photo. Keep a representative CAD render linked to its part folder. When the models come from a separate repository, name and link that source, such as the [OOMP tool catalogue](https://github.com/oomlout/oomp_tool_version_5) for workshop tools.

## Main image

Store the original workshop photo at `source_file/image_main/working.jpg`.
Run the shared image generator with the target project directory.

```sh
python presentation/scripts/working_image_main.py /path/to/project
```

The generator writes three JPEGs to `presentation/images/image_main/`.

| File | Use |
| --- | --- |
| `readme.jpg` | Full frame, resized to fit 960 × 600 px without upscaling |
| `catalogue.jpg` | Centered 4:3 crop at 560 × 420 px |
| `thumbnail.jpg` | Centered 4:3 crop at 280 × 210 px |

Commit the original and the generated images. The shared README template
generates and links the hero automatically. For a project with its own README
generator, vendor `working_image_main.py` and call
`main_image_markdown(root=project_root, alt=description)` from the README stage.
Use the CAD hero when the photo is absent. [Shared image generator](presentation/scripts/working_image_main.py)

## Catalogue layout

For every complete assembly, show a direct **Assembly guide (PDF)** link above the first large image in the generated root and part READMEs. For any design with cut stock, add **Cut sheet (PDF)** and **Cut list (CSV)** alongside it. Use one labelled row per design or size, including single-design repositories. Link each committed file directly. Keep the online viewer, print list and CAD links distinct. Check exact case, verify the links resolve from each README and fail make-all when a required target is missing. See [Cut stock and assembly publishing](ASSEMBLY_INSTRUCTIONS_GUIDE.md#cut-stock-and-assembly-publishing).

For projects with assembly instructions and multiple design versions, use a compact landing README with a versions table. Start with one row and add rows as versions become available:

| Image | Version and description | Version folder | HTML assembly instructions | PDF download |
| --- | --- | --- | --- | --- |
| Linked CAD thumbnail | Version name and essential differences | Version-specific design and build notes | Hosted browser viewer | Direct PDF download |

Link project, version and part names and CAD examples to their folders so GitHub displays the files above the README. Use an absolute GitHub Pages URL for every primary assembly viewer link, both in generated READMEs and in the templates that produce them. Open the published URL anonymously and check that it opens the interactive guide. Label printable PDFs and offline HTML downloads separately. [GitHub Pages assembly workflow](presentation/README.md#host-the-assembly-viewer-on-github-pages)

For a catalogue with illustrated guides, give Assembly one short introductory sentence and a table with the part folder, hosted viewer and printable PDF for each guided layout. End the section at the last row. Put preparation, numbered steps, illustrations and fit notes in each part or version README.

The primary HTML assembly link opens the landscape A4 viewer on page 1, the front cover. Its pages must match the PDF. Keep the four-step grid on instruction pages and provide individual panel images from the detailed written instructions.

When the project publishes editable printer files, generate a **3D Print** heading in the root README. Place it before Assembly in projects that publish assembly guides. Link the combined project directory and its readable `output/main/README.md`, generated from `output/main/plates.yaml`. Store each design's 3MFs and `plates.yaml` alongside its STL and README in `parts/<id>/`. In **Parts**, use the shared renderer to show the download, printer, nozzle, material, local plate numbers, piece counts and short print notes. Link the YAML for source hashes, filament assignments and slice checks.

Keep variant descriptions and part-specific references in the source definitions. Generate the landing README after population, materialisation and asset generation. Store graphics and instructions inside each version's parts directory.

Link directly to the part folder and its individual manufacturing files. Publish models, artwork and instructions as loose files and omit generated ZIP downloads.
