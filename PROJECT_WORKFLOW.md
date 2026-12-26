# Defining an OOBB part in a project

Start from project_base. Read the project's AGENTS.md, its active populate records and the source definition for the size you are changing. Follow the project's existing taxonomy for that family.

## Modular source and build

Classify each full ID by the materials and work it requires. Apply the [required outputs for every build](AGENTS.md#required-outputs-for-every-build). If the builder cuts stock, carry the cut records from populate into the standalone list, dimensioned sheet and the assembly PDF. Publish direct GitHub links from both README generators. Test regeneration with the documents absent.

1. Keep one `config/part_details/<full-id>/working.yaml` per complete part and size. The taxonomy fields joined with underscores must match the directory name. Keep part-specific geometry, assembly actions, hardware identifiers, tolerances, units, evidence and open fit checks in that definition.
2. Run `python working_oomp_populate.py` to check the definitions and propagate their values. Top-level geometry fields feed `oobb_details`. Check explicit overrides before changing geometry. Materialise the same ID into `parts_source/<full-id>/working.yaml` and `parts/<full-id>/working.yaml`.
3. Run the project's `action_make_all.py` to generate CAD, print projects and publication assets through its `working_<function>.py` stages. Use the checked-in templates and retained source assets so the build works from a clean checkout. Run `action_generate_readmes.py` to refresh documentation for existing outputs.
4. Use paired overviews and AI guides for the root and canonical part folders. Link the authoritative YAML and published files. Preserve handwritten text outside `<!-- oomp:readme:start -->` and `<!-- oomp:readme:end -->`. See [README guidelines](README_GUIDELINES.md).

When migrating a populated project, copy each existing active option into its own definition and preserve the full ID, published paths, CAD inputs and kit order. Compare the generated records, STL hashes and print project contents before and after. Record intentional changes with the new definition.

## A seven-field example

A concealed six-bar hinge with two 3 × 4 mounting plates, each 3 mm thick, has one catalogue entry.

| Field | Value | Meaning |
| --- | --- | --- |
| taxonomy_1 | oobb | System |
| taxonomy_2 | part | Catalogue |
| taxonomy_3 | hinge | Function |
| taxonomy_4 | concealed_six_bar | Mechanism type |
| taxonomy_5 | 3_width | Plate width in 15 mm grid units |
| taxonomy_6 | 4_height | Plate height in grid units |
| taxonomy_7 | 3_depth | Attachment plate depth in mm |

The full ID is `oobb_part_hinge_concealed_six_bar_3_width_4_height_3_depth`. The pivot stack has a separate dimension. Use the OOMP ID builder to validate the result.

## Ownership and coding style

1. In definition-backed projects, keep one `config/part_details/<full-id>/working.yaml` per size. Record measurements, units, tolerances, proposed values, evidence and open checks. Check any existing `oobb_details` overrides.
2. Declare part-specific roles and quantities in the YAML. Derive reusable design data in `working_oomp_populate.py`. Put editable keyword defaults at the start of generation routines. Use explicit multiline dictionaries and append each record to a named list. Give each role a stable index and quantity. For example, a populate recipe can derive these two hinge roles from its source.

```python
def get_parts(**kwargs):
    source = kwargs["source"]
    width = kwargs.get("width", source["width"])
    height = kwargs.get("height", source["height"])
    depth = kwargs.get("depth", source["depth"])
    pieces = []
    pieces.append({
        "index": 1,
        "role": "frame_AB",
        "quantity": 1,
    })
    pieces.append({
        "index": 2,
        "role": "door_FG",
        "quantity": 1,
    })
    # Append each additional printable role here.
    ddict_parts = []
    ddict_parts.append({
        **source,
        "taxonomy_1": "oobb",
        "taxonomy_2": "part",
        "taxonomy_3": "hinge",
        "taxonomy_4": source["taxonomy_4"],
        "taxonomy_5": f"{width}_width",
        "taxonomy_6": f"{height}_height",
        "taxonomy_7": f"{depth}_depth",
        "width": width,
        "height": height,
        "depth": depth,
        "oobb_type": "hinge",
        "hinge_pieces": pieces,
    })
    return ddict_parts
```

3. Have populate pass the fields through to `oobb_details` and write `parts_source/<full-id>/working.yaml`. Materialise the parent with `working_oomp.py` into `parts/<full-id>/`. Verify both records. Treat both directories as generated output.
4. Let `working_scad.py` consume the populated fields and call a reusable geometry recipe. Prefer OOBB primitives. For a plate printed with its mating face down use `oobb_rounded_rectangle_rounded` with `radius=7, radius_top=1.5, radius_bottom=0`. Keep mating edges square and round exposed edges. Use `oobb_holes` with `both_holes=True`, documenting exclusions. Pass `overhang=True` on every `oobb_nut`. See [Plate and nut details](README_GENERATOR.md#plate-and-nut-details).
5. Publish the individual files under one design folder. Follow the [catalogue and assembly guidance](AGENTS.md) for indexed children and navigation. Lay the complete printable quantity out on Z=0 in `3dpr.scad`, `3dpr.stl` and `working.3mf`. Keep purchased hardware in assembly views and out of the print bed.
6. Add each output stage as `working_<function>.py` and wire it into `action_make_all.py` after its inputs. Use shared presentation materials and styles. Keep the two project and part README files current and link each finished file.

## Acceptance checks

Run populate, materialisation, the production build and a clean make-all. Check the exported solids, hole centres, back face, exposed radii, nut insertion path, screw engagement and the actual print layout. For mechanisms, generate assembled, exploded, animated and interference-test SCAD from the same geometry. Compare the moving pivots to the independent drawing or measurement model. Sweep the clearance envelopes between endpoints, including fasteners. Record sampled angles, limits and any manual slicer steps. Keep physical testing separate from calculated fit.
