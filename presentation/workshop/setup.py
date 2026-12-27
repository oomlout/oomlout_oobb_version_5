"""Arrange this project in millimetres. The studio supplies the Blender primitives."""
PART = ROOT / "parts" / "oobb_part_plate_basic_5_width_5_height_3_depth"


def arrange(**kwargs):
    bench(180,1)
    tools(180,1)
    for height in (10,28):
        mesh(PART/"3dpr_solidcraft.stl",pos=(0,0,height))
    for x in (-30,30):
        for y in (-30,30):
            hardware("nut6",(x,y,4.8))
            hardware("spacer15",(x,y,13),shade="white")
            hardware("bolt30",(x,y,31))
    camera(179,(0,0,16),(.9,-1.4,.93))
