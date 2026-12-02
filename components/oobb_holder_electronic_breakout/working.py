"""Screw-mounted PCB carrier on the OOBB grid. Coordinates are centred top-view mm."""
from components.oobb_holder_electronic_breakout.geometry import normalize_kwargs
from components.oobb_holder_electronic_breakout.layouts import adapter_positions, plan


def define(**kwargs):
    variables = []
    variables.append({"name": "board_size", "type": "list", "description": "PCB [width, height] in mm."})
    variables.append({"name": "mounting_holes", "type": "list",
                      "description": "Centred x_mm, y_mm and diameter_mm per drill."})
    variables.append({"name": "mounting_layout", "default": "full_wrap",
                      "description": "full_wrap, short_sides or long_side"})
    variables.append({"name": "wire_adapter", "default": False, "type": "bool"})
    return {
        "name": "oobb_holder_electronic_breakout",
        "description": "PCB carrier with drilled standoffs and optional wire-holder mounts.",
        "category": "OOBB Geometry Primitives",
        "variables": variables,
    }


def add_adapter(thing, pos, depth, rotated=False, shift_wire_hole_x=0, shift_wire_hole_y=0):
    import oobb
    x, y, z = pos
    oobb.append_full(thing, type="negative", shape="oobb_hole", radius=6, depth=depth+1,
                     pos=[x+shift_wire_hole_x, y+shift_wire_hole_y, z-1])
    pitch = oobb.gv("osp")
    for dx in (-pitch/2, pitch/2):
        for dy in (-pitch, pitch):
            u, v = (-dy, dx) if rotated else (dx, dy)
            oobb.append_full(thing, type="negative", shape="oobb_hole", radius_name="m3",
                             depth=depth+5, pos=[x+u, y+v, z-1])


def add_mounting_hole(thing, hole, **kwargs):
    import oobb
    x, y, z = kwargs.get("pos", [0, 0, 0])
    x += hole[0]
    y += hole[1]
    depth = kwargs.get("depth", 3)
    lift = kwargs.get("mounting_lift", 3)
    screw = kwargs.get("mounting_hole_radius_name", "m3")
    rotation = list(kwargs.get("rot", [0, 0, 0]))
    rotation[1] += 180
    cutter = dict(kwargs, type="negative", shape="oobb_screw_countersunk", depth=depth+lift,
                  radius_name=screw, pos=[x, y, z], rot=rotation)
    oobb.append_full(thing, **cutter)
    post = dict(kwargs, type="positive", shape="oobb_cylinder", depth=lift,
                radius=float(screw[1:].replace("_", ".")) + 0.75,
                pos=[x, y, z+depth+lift/2])
    oobb.append_full(thing, **post)


def append_holder(thing, **kwargs):
    import oobb
    params = normalize_kwargs(kwargs)
    layout = plan(**params)
    x, y, z = params.get("pos", [0, 0, 0])
    depth = params.get("depth", 3)
    left, right, bottom, top = layout["bounds_mm"]
    plate = dict(params, type="positive", shape="oobb_plate", width=(right-left+1)/15,
                 height=(top-bottom+1)/15, depth=depth,
                 pos=[x+(left+right)/2, y+(bottom+top)/2, z])
    oobb.append_full(thing, **plate)
    for group, screw in (("m6_centres_mm", "m6"), ("m3_centres_mm", "m3")):
        for u, v in layout[group]:
            oobb.append_full(thing, type="negative", shape="oobb_hole", radius_name=screw,
                             depth=depth+2, pos=[x+u, y+v, z-1])
    if params.get("wire_adapter"):
        params["mounting_lift"] = params.get("mounting_lift", 3) + 3
    sizes = params.get("mounting_hole_radius_names")
    for index, point in enumerate(params.get("mounting_holes", [])):
        if sizes is not None:
            params["mounting_hole_radius_name"] = sizes[index]
        add_mounting_hole(thing, point, **params)
    for u, v, rotated in layout["adapter_positions"]:
        add_adapter(thing, [x+u, y+v, z], depth, rotated,
                    params.get("shift_wire_hole_x", 0), params.get("shift_wire_hole_y", 0))


def action(**kwargs):
    if "mounting_holes" not in kwargs or not (
        "board_size" in kwargs or {"breakout_pcb_width", "breakout_pcb_height"} <= kwargs.keys()
    ):
        raise ValueError("Provide the PCB dimensions and its mounting_holes")
    thing = {"components": [], "components_objects": [], "components_string": []}
    append_holder(thing, **kwargs)
    return thing["components"]
