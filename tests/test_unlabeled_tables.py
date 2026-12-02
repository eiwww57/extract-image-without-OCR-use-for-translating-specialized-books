import json
import os
import sys
import tempfile
import unittest

sys.path.insert(
    0,
    os.path.join(
        os.path.dirname(__file__),
        "..",
        ".agents",
        "skills",
        "extract-book-layout",
        "scripts",
    ),
)
import caption_clip_table_extractor as timg
import words_cluster_table_extractor as tjson

PDF_PATH = (
    "Calculus Early Transcendentals, Metric Edition by Stewart J., Clegg D., Watson S "
    "(by Stewart J., Clegg D., Watson S.) (z-library.sk, 1lib.sk, z-lib.sk).pdf"
)


class TestUnlabeledTables(unittest.TestCase):
    def test_normalize_uneven_multiline_columns_and_math_parens(self):
        raw = [
            ["t", "Pstd", "t", "Pstd"],
            [
                "1950\n1960\n1970\n1980",
                "31.1\n35.7\n34.0\n28.0",
                "1990\n2000\n2010",
                "25.7\n25.7\n24.0",
            ],
        ]
        mat = tjson.normalize_find_tables_extract(raw)
        self.assertIsNotNone(mat)
        mat = tjson.cleanup_table_cells(mat)
        self.assertEqual(len(mat), 5)  # 1 header + 4 data rows
        self.assertEqual(mat[0], ["t", "P(t)", "t", "P(t)"])
        self.assertEqual(mat[1], ["1950", "31.1", "1990", "25.7"])
        self.assertEqual(mat[4], ["1980", "28.0", "", ""])

    def test_extract_unlabeled_tables_json_2_8_p2(self):
        tables = tjson.extract_words_cluster_tables(
            PDF_PATH, page_start=196, page_end=207, include_unlabeled=True
        )
        expected_keys = {
            "tbl_p0198_i001",
            "tbl_p0199_i001",
            "tbl_p0205_i001",
            "tbl_p0205_i002",
        }
        self.assertEqual(set(tables.keys()), expected_keys)
        self.assertEqual(tables["tbl_p0198_i001"]["matrix"][0], ["t", "N(t) (thousands)"])
        self.assertEqual(len(tables["tbl_p0198_i001"]["matrix"]), 9)
        self.assertEqual(tables["tbl_p0205_i001"]["matrix"][0], ["t", "P(t)", "t", "P(t)"])
        self.assertEqual(len(tables["tbl_p0205_i001"]["matrix"]), 5)
        self.assertEqual(tables["tbl_p0205_i002"]["matrix"][1][0], "B(t)")

    def test_extract_unlabeled_table_images_2_8_p2(self):
        with tempfile.TemporaryDirectory() as tmp:
            extracted = timg.extract_caption_clip_tables(
                PDF_PATH,
                tmp,
                page_start=196,
                page_end=207,
                include_unlabeled=True,
            )
            expected_keys = {
                "tbl_p0198_i001",
                "tbl_p0199_i001",
                "tbl_p0205_i001",
                "tbl_p0205_i002",
            }
            self.assertEqual(set(extracted.keys()), expected_keys)
            for k, info in extracted.items():
                self.assertEqual(info["method"], "find_tables_unlabeled")
                self.assertTrue(os.path.isfile(os.path.join(tmp, info["file"])))


if __name__ == "__main__":
    unittest.main()
