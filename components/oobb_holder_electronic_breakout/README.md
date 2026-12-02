# OOBB breakout-board holder

A screw-mounted PCB carrier on a 15 mm OOBB grid. The PCB centre is the origin, with X to the right and Y up when viewed from above. All board measurements are in millimetres.

```python
import oobb
import opsc

components = oobb.oe(
    shape="oobb_holder_electronic_breakout",
    board_size=[30, 50],
    mounting_holes=[
        {"x_mm": -10, "y_mm": -20, "diameter_mm": 2.5},
        {"x_mm": 10, "y_mm": 20, "diameter_mm": 3.2},
    ],
    mounting_layout="short_sides",
    wire_adapter=False,
)
opsc.opsc_make_object("holder.scad", components, mode="3dpr", save_type="none")
```

Choose `full_wrap`, `short_sides` or `long_side`. The standard plate and lift are each 3 mm. The wire adapter adds 3 mm of lift and grid-aligned wire-holder attachment holes. Existing records can supply `breakout_pcb_width`, `breakout_pcb_height`, XY pairs, screw names, extra margins, lift and cable-hole offsets. A drill diameter selects the largest supported M2, M2.5 or M3 screw with 0.2 mm diametral clearance.

With this OOBB checkout on `PYTHONPATH`, any repository containing catalogue records can build its holders into a separate directory.

```shell
python -m components.oobb_holder_electronic_breakout.generate path/to/parts --output path/to/holders
```

The batch command also accepts a single record directory or `working.yaml`. It expands the declared families, preserves existing variant filenames, and skips records with missing holes, empty patterns, or explicitly unready geometry. Outputs are parametric OpenSCAD. Physical connector clearance and fit still depend on the particular board revision.
