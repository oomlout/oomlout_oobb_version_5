"""Check that wire attachments do not cut through PCB standoffs."""
import math
import unittest

from components.oobb_holder_electronic_breakout.layouts import plan, supports


class WireAttachmentTests(unittest.TestCase):
    def test_attachment_clearance_for_both_board_orientations(self):
        for width, height in ((22.86, 50.8), (50.8, 22.86)):
            for layout in ("full_wrap", "short_sides", "long_side"):
                with self.subTest(width=width, height=height, layout=layout):
                    params = {
                        "breakout_pcb_width": width,
                        "breakout_pcb_height": height,
                        "mounting_holes": [[-9, -8], [9, 8]],
                        "mounting_hole_radius_name": "m2",
                        "mounting_layout": layout,
                        "wire_adapter": True,
                        "shift_wire_hole_x": -5,
                        "shift_wire_hole_y": -5,
                    }
                    result = plan(**params)
                    for x, y, rotated in result["adapter_positions"]:
                        holes = [(x - 5, y - 5, 6)]
                        for dx in (-7.5, 7.5):
                            for dy in (-15, 15):
                                u, v = (-dy, dx) if rotated else (dx, dy)
                                holes.append((x + u, y + v, 1.8))
                        for sx, sy, radius in supports(params):
                            for hx, hy, hole_radius in holes:
                                self.assertGreaterEqual(math.hypot(sx - hx, sy - hy), radius + hole_radius + .49)


if __name__ == "__main__":
    unittest.main()
