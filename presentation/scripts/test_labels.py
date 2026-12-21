import unittest
from build_readme import apply_labels


class PresentationLabels(unittest.TestCase):
    def test_refresh_legacy_codes_including_indexed_children(self):
        hardware = dict(oomp_id="hardware_nut_m6", index=3, md5_6_alpha="hcps")
        child = dict(id="oobb_part_holder_bearing_pan_6810_bearing_size_7_width_5_height_12_depth/part_12",
                     md5_6_alpha="8u5qt_12", short_url="https://oom.lt/a/8u5qt_12")
        data = dict(hardware=[hardware], printed_parts=[child])
        apply_labels(data)
        apply_labels(data)
        self.assertEqual(hardware["short_url"], "https://oom.lt/a/hcpsye")
        self.assertEqual(child["short_url"], "https://oom.lt/a/8u5qtj_12")
        self.assertEqual(child["bip_url"], "https://oom.lt/bip/tip_again_enable_trigger_12")
