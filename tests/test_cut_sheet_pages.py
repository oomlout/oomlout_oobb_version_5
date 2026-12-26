import unittest

from presentation.scripts.assembly_book_pages import page_plan


class CutSheetPages(unittest.TestCase):
    def test_original_print_only_order(self):
        pages = page_plan(step_count=12)
        self.assertEqual([p["kind"] for p in pages], [
            "cover", "details", "parts", "instructions", "instructions",
            "instructions", "summary", "back",
        ])

    def test_stock_precedes_fitting_and_padding(self):
        for count in (1, 2, 4):
            pages = page_plan(step_count=7, cut_sheet_count=count)
            kinds = [page["kind"] for page in pages]
            self.assertEqual(kinds[:4], ["cover", "details", "parts", "cut_list"])
            self.assertEqual(kinds[4:4+count], ["cut_sheet"] * count)
            self.assertEqual([p["number"] for p in pages[4:4+count]], list(range(1, count+1)))
            self.assertEqual(kinds[4+count:7+count], ["instructions", "instructions", "summary"])
            self.assertEqual(kinds[-1], "back")
            self.assertEqual(len(pages) % 4, 0)

    def test_single_cut_part(self):
        pages = page_plan(step_count=0, cut_sheet_count=1, summary_step=False)
        self.assertEqual([p["kind"] for p in pages[3:5]], ["cut_list", "cut_sheet"])
        for count in (-1, 1.5, True):
            with self.assertRaises(ValueError):
                page_plan(step_count=1, cut_sheet_count=count)
