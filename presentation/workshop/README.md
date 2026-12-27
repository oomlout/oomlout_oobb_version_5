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

1. **Overview**. Use [overview.md](overview.md) below the existing title. Name what fits and link the featured design, printer files and applicable guides. Keep verified credits and original notes. A real photo remains first. Give the Blender example a caption that distinguishes the printed objects from contextual props. Keep dimension sheets and size selectors below it.
2. **Reproduction**. Use [recreate.md](recreate.md) at the project root for the featured ID and at each canonical design for that specific ID. Include the actual inputs and units, source, populated record, working record, executable Python, generated paths and a measurable check. Identify the authoritative CAD backend. Explain when SCAD just imports an existing STL. Record incomplete evidence explicitly.
3. **Agent instructions**. Merge [agents.md](agents.md) with local instructions. Keep source-of-truth and project-specific exceptions close to the code. Avoid repeating a general repository tour in every file.

## Adopt and maintain

Copy the three Markdown templates and [studio.py](studio.py) into the project's `showcase/` folder. Put [working_showcase.py](working_showcase.py) at its root. Copy [the example manifest](brief.json) and [scene recipe](setup.py) into `showcase/` and replace their example, model paths, checks and build commands. A project with an existing in-use scene can point directly to it. For a new scene, compose the actual production meshes in millimetres, restore assembly transforms and use physical OOMP fasteners. Archive model source URLs by revision. Use hex-head bolts for M6 by default. M3 countersunk screws fit conical seats, socket caps fit flat ones. Show a mechanical construction for general-purpose plates. Use electronic equipment in the dedicated equipment projects.

Run `python working_showcase.py --render` to rebuild the scene and guides. Use `python working_showcase.py` for text changes, then `python working_showcase.py --check`. Call the stage after the local publisher in make-all. Preserve other text outside the workshop markers. Inspect the render at README size, check focal objects and mounting points against source geometry and test the example on a clean checkout before publishing. Physical fit still requires a real build.

## Why the AI guide is selective

[GitHub's repository instruction guidance](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) emphasizes testing commands and their prerequisites. [Gloaguen and colleagues](https://arxiv.org/abs/2602.11988) found that unnecessary repository context can raise inference costs and hurt performance. The [Agentic AI Foundation guidance](https://aaif.io/blog/writing-an-effective-agents-md) recommends specific instructions for conventions an agent would otherwise miss. Those studies concern software tasks. For CAD, test the practical inference by handing a reader one part ID and asking them to reproduce only that output, locate editable dimensions and name one unverified fit assumption.
