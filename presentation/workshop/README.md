# Workshop READMEs

Start with a specific build and a real decision the builder faces. A cable entering a shortener, the axis of a moving hinge or the spacing between two plates tells more than a generic parts lineup.

## Examples behind the template

| Borrow this | Example | Reason |
| --- | --- | --- |
| A recognizable setting | [Cordless tool holders](https://github.com/oomlout/oomlout_oobb_part_holder_tool_cordless_version_5) | A loaded workshop shows how the battery, motor and tool versions differ. |
| Evidence at a joint | [Concealed hinges](https://github.com/oomlout/oomlout_oobb_part_hinge_version_5) | A door and wall establish the two moving faces. The travel and interference checks belong with the selected linkage. |
| A real task | [Captive-nut plates](https://github.com/oomlout/oomlout_oobb_part_plate_captive_nut_version_5) | A jig holding a tube explains why the nuts are captive. |
| A dimension that changes the choice | [TP-Link switch](https://github.com/oomlout/oomlout_oobb_holder_computer_network_switch_tp_link_ls1008g) | Compare case height including feet with the free gap before printing. |
| Evidence for variants | [Pan and tilt](https://github.com/oomlout/oomlout_oobb_holder_bearing_pan_tilt_version_5) | Keep motion checks and clearance data next to the exact geometry. |

## Reader and agent paths

1. **Overview**. Use [overview.md.j2](templates/overview.md.j2) below the existing title. Name what fits and link the featured design, printer files and applicable guides. Keep verified credits and original notes. A real photo remains first. Give the Blender example a caption that distinguishes the printed objects from contextual props. Keep dimension sheets and size selectors below it.
2. **Reproduction**. Use [ai.md.j2](templates/ai.md.j2) at the project root for the featured ID and at each canonical design for that specific ID. Include the actual inputs and units, source, populated record, working record, executable Python, generated paths and a measurable check. Identify the authoritative CAD backend. Explain when SCAD just imports an existing STL. Record incomplete evidence explicitly.
3. **Agent instructions**. Merge [agents.md.j2](templates/agents.md.j2) with local instructions. Keep source-of-truth and project-specific exceptions close to the code. Avoid repeating a general repository tour in every file.

## Adopt and maintain

Start new work in [project_base](https://github.com/oomlout/project_base). Install `showcase/requirements.txt`. The starter has a usable empty catalogue. Once a source definition has a matching record in `parts/`, the documentation command builds both pages. Choose a full ID for `project.featured` or let the starter select the first built record. Set a project title, purpose and the checks that matter for this family.

### What to edit

File | Purpose
---|---
[working_ai.yaml](working_ai.yaml) | Project text, featured design, optional photo, Blender scene, important links, part defaults, source instructions and checks. This example is for plates.
`config/part_details/<id>/working.yaml` | Authoritative taxonomy, design inputs, dimensions and evidence. Generated families may instead use their populate recipe and resolved records.
[Templates](templates/) | Jinja2 layouts for project, part, agent and AI pages. Missing template variables fail the build. The [dimensions block](templates/dimensions.md.j2) illustrates calculated values.
[showcase/brief.json](brief.json) | Technical settings for the home filename, family, render argument list and exceptional IDs. Keep commands out of editorial YAML.
[working_showcase.py](working_showcase.py) | Resolve files, calculate fields and generate executable per-ID examples. The local copy runs offline.

Use root-relative `path` values in project links and part-relative paths under `part.links` or `ai.links`. Use `url` for external HTTPS links. Use `optional: true` for a file only some designs have. A missing required link stops the build. In project paths `{id}` becomes the featured ID. In the AI source instructions `{id}` becomes the selected ID and `{root}` points back to the project.

To change just one design, add its full ID to `overrides`. The example below adds a local link, an application and a measurable check. Other supported fields are `verify`, `source` and `ai_links`. One override also feeds the featured guide if its ID is selected.

```yaml
overrides:
  oobb_part_plate_basic_5_width_5_height_3_depth:
    use: Stack two plates on spacers to make a two-level frame.
    check: Check the corner hole spacing before fitting the spacers.
    links:
      - {label: Nominal view, path: true_presentation.png}
```

### Native exports and profile choices

The workshop YAML includes optional links to print meshes, nominal STEP files, laser outlines, hole coordinates and measurements. A verified `recommended.3mf` appears before `working.3mf` when both exist. Change the path to match the project's actual profile. Check that each featured and part link points to the file the builder should use. Put profile-specific instructions under the corresponding full ID in `overrides`.

The generated AI notes include a Python example that reads the final mesh reports and checks the printer project and source mesh hashes in `plates.yaml`. Run it from the project root. It uses the OOBB manifest format with repository-relative mesh paths. For a different layout or CAD backend, adapt `ai.source` or the ID's `source` override. Recheck the sliced layers and mechanical fit separately.

### Hosted assembly guides

Set `guide_site` under `project` in the YAML to the published HTTPS site, for example `https://oomlout.github.io/your_repository/`. Publish standalone assembly HTML before enabling these links. The default route follows the file path from the repository root. Use `guide_routes` to map individual paths to custom site paths. Keep the local HTML as a self-contained file and check the public link in a browser.

### Regenerate

Run these commands from a project root. Use the first command for a complete documentation refresh and the second for a fast edit to the workshop sections alone.

```powershell
python action_generate_readmes.py
python working_showcase.py
python working_showcase.py --check
```

The publishing stage updates the sections between `<!-- workshop:start -->` and `<!-- workshop:end -->` and the project heading. Existing family publishers still own specialist galleries, parts indexes, assembly books and navigation. Use `python working_showcase.py --render` after changing a scene. The default make-all command includes publication.

### Share a change

Edit the master generator or templates here. Run [sync.py](sync.py) from this directory with one or more project paths. It copies only the generator, Jinja templates and documentation requirements and then rebuilds the pages. The check command detects outdated copies and stale pages without writing. Neither command pushes to Git.

```powershell
python sync.py C:/gh/project_base C:/gh/oomlout_oobb_part_plate_version_5
python sync.py --check C:/gh/project_base C:/gh/oomlout_oobb_part_plate_version_5
```

### Scene requirements

Use teal as the primary OOBB plate colour, black second and sunflower yellow third. Never use white for OOBB plates. Show OOBB mounting plates and adapters at real hole centres. Use wood screws with matching cosmetic adapters and caps on wall-mounted tool holders. Check bolt heads, nuts and the full path of moving parts for interference.

Use the [studio](studio.py) and [scene recipe](setup.py) as examples. Compose the production meshes in millimetres and restore the assembly transforms. Archive OOMP sources by revision. Default to M6 hex bolts. Use countersunk M3 screws on conical seats and socket caps on flat seats. Keep general plates mechanical. Show electronics in the dedicated equipment projects.

Keep a real photograph first and the Blender example underneath. A photo takes `alt`, `image` and `original`. A scene takes `alt`, `image`, `file` and `caption`. Use null for missing media in a new project. Inspect the scene at README size and check scale, seating and clearances. Run the selected design's example on a clean checkout. Digital checks alone cannot establish physical fit.

## Why the AI guide is selective

[GitHub's repository instruction guidance](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) emphasizes testing commands and their prerequisites. [Gloaguen and colleagues](https://arxiv.org/abs/2602.11988) found that unnecessary repository context can raise inference costs and hurt performance. The [Agentic AI Foundation guidance](https://aaif.io/blog/writing-an-effective-agents-md) recommends specific instructions for conventions an agent would otherwise miss. Those studies concern software tasks. For CAD, test the practical inference by handing a reader one part ID and asking them to reproduce only that output, locate editable dimensions and name one unverified fit assumption.
