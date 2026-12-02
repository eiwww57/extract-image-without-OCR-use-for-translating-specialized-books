import json
import os
import sys
import tempfile
import unittest

import pymupdf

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
import caption_clip_figure_extractor as c

PDF_PATH = (
    "Calculus Early Transcendentals, Metric Edition by Stewart J., Clegg D., Watson S "
    "(by Stewart J., Clegg D., Watson S.) (z-library.sk, 1lib.sk, z-lib.sk).pdf"
)


class TestStage1And2(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = pymupdf.open(PDF_PATH)

    @classmethod
    def tearDownClass(cls):
        cls.doc.close()

    def test_p194_2d_clusters_separate_fig6_and_fig7(self):
        page = self.doc[193]  # page 194 (0-based 193)
        obs = c._build_page_obstacles(page)
        prims = c._collect_artwork_primitives(page, obs)
        clusters = c._cluster_rects_2d(prims, obs)
        # FIGURE 6 graph (x < 210, y < 175) and FIGURE 7's 3 panels (x > 225, y < 270) must be separate
        fig6_hits = [r for r in clusters if r.x0 < 120 and r.y1 < 180]
        fig7_hits = [r for r in clusters if r.x0 > 225 and r.y1 < 270]
        self.assertGreaterEqual(len(fig6_hits), 1)
        self.assertEqual(len(fig7_hits), 3)
        for r6 in fig6_hits:
            self.assertLess(r6.x1, 220.0)

    def test_p221_long_b_line_classified_as_prose_obstacle(self):
        page = self.doc[220]  # page 221
        obs = c._build_page_obstacles(page)
        long_b = [r for r in obs["prose"] if r.x0 > 180 and 265 <= r.y0 <= 285]
        self.assertTrue(len(long_b) >= 1)


class TestStage3Assignment(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = pymupdf.open(PDF_PATH)

    @classmethod
    def tearDownClass(cls):
        cls.doc.close()

    def _run_assign(self, pno: int):
        page = self.doc[pno]
        caps = c.find_figure_captions_on_page(page)
        obs = c._build_page_obstacles(page)
        prims = c._collect_artwork_primitives(page, obs)
        clusters = c._cluster_rects_2d(prims, obs)
        panels = c._collect_panel_labels(page)
        return c._assign_clusters_to_captions(page, caps, clusters, obs, panels)

    def test_p188_fig1_uses_right_probe(self):
        assigned = self._run_assign(187)
        self.assertIn("1", assigned)
        art, mode = assigned["1"]
        self.assertEqual(mode, "right")
        self.assertGreater(art.x1, 550.0)

    def test_p194_fig6_to_fig9_clean_ownership(self):
        assigned = self._run_assign(193)
        self.assertEqual(assigned["6"][1], "up")
        self.assertLess(assigned["6"][0].x1, 215.0)
        self.assertEqual(assigned["7"][1], "right")
        self.assertGreater(assigned["7"][0].x0, 225.0)
        self.assertGreater(assigned["7"][0].x1, 550.0)
        self.assertEqual(assigned["8"][1], "up")
        self.assertEqual(assigned["9"][1], "up")
        self.assertFalse(assigned["8"][0].intersects(assigned["9"][0]))


class TestStage4And5(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = pymupdf.open(PDF_PATH)

    @classmethod
    def tearDownClass(cls):
        cls.doc.close()

    def test_p194_fig7_includes_subcaptions_abc_and_excludes_caption_text(self):
        page = self.doc[193]
        caps = c.find_figure_captions_on_page(page)
        clip6 = c._union_drawing_bbox(page, caps["6"])
        clip7 = c._union_drawing_bbox(page, caps["7"])
        clip8 = c._union_drawing_bbox(page, caps["8"])
        clip9 = c._union_drawing_bbox(page, caps["9"])
        self.assertIsNotNone(clip6)
        self.assertIsNotNone(clip7)
        self.assertIsNotNone(clip8)
        self.assertIsNotNone(clip9)
        self.assertFalse(clip6.intersects(caps["6"]))
        self.assertFalse(clip7.intersects(caps["7"]))
        # fig_6 must include "vertical tangent line" at y ~ 63..74 and stop before right-column prose (x=224.8)
        self.assertLessEqual(clip6.y0, 66.0)
        self.assertLess(clip6.x1, 224.8)
        # fig_7 must include (a) A corner ... (c) A vertical tangent at y ~ 267..283
        self.assertGreaterEqual(clip7.y1, 280.0)
        self.assertGreater(clip7.x1, 560.0)
        # fig_8 and fig_9 must not overlap each other
        self.assertFalse(clip8.intersects(clip9))

    def test_p221_fig2_excludes_right_prose(self):
        page = self.doc[220]
        caps = c.find_figure_captions_on_page(page)
        clip2 = c._union_drawing_bbox(page, caps["2"])
        self.assertIsNotNone(clip2)
        self.assertLess(clip2.x1, 188.0)

    def test_manifest_details_backward_compatible(self):
        with tempfile.TemporaryDirectory() as tmp:
            c.write_manifest(
                tmp,
                {"1": "fig_1.png"},
                {"1": {"file": "fig_1.png", "page": 188, "probe": "right"}},
            )
            with open(os.path.join(tmp, "figures_manifest.json"), encoding="utf-8") as f:
                data = json.load(f)
            self.assertEqual(data["count"], 1)
            self.assertEqual(data["figures"]["1"], "fig_1.png")
            self.assertEqual(data["details"]["1"]["probe"], "right")


class TestReviewFindings(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = pymupdf.open(PDF_PATH)

    @classmethod
    def tearDownClass(cls):
        cls.doc.close()

    def test_p221_prose_starting_with_figure_goes_to_prose_not_captions(self):
        page = self.doc[220]  # page 221 line 1: "Figure 2 shows the graphs of the" at y0 ~ 167.5
        obs = c._build_page_obstacles(page)
        prose_hits = [r for r in obs["prose"] if 164 <= r.y0 <= 172 and r.x0 < 80]
        cap_hits = [r for r in obs["captions"] if 164 <= r.y0 <= 172 and r.x0 < 80]
        self.assertGreaterEqual(len(prose_hits), 1)
        self.assertEqual(len(cap_hits), 0)

    def test_p267_hybrid_raster_vector_fig8_uses_2d_clip(self):
        page = self.doc[266]  # page 267: FIGURE 8 Blood flow in an artery (raster + vector)
        clips = c._compute_page_figure_clips(page)
        self.assertIn("8", clips)
        clip8, mode = clips["8"]
        self.assertIn(mode, ("up", "right"))
        self.assertGreaterEqual(clip8.width, 200.0)

    def test_p188_debug_overlay_and_cache_eviction(self):
        c._PAGE_CLIPS_CACHE.clear()
        with tempfile.TemporaryDirectory() as tmp:
            details: dict[str, dict] = {}
            extracted = c.extract_caption_clip_figures(
                PDF_PATH,
                tmp,
                page_start=187,
                page_end=188,
                debug_overlay=True,
                details_out=details,
            )
            self.assertIn("1", extracted)
            self.assertEqual(details["1"]["probe"], "right")
            self.assertTrue(os.path.isfile(os.path.join(tmp, "debug_p0188.png")))
            # Cache must not retain stale entries for the closed doc
            self.assertEqual(len(c._PAGE_CLIPS_CACHE), 0)


class TestUnlabeledVectors(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = pymupdf.open(PDF_PATH)

    @classmethod
    def tearDownClass(cls):
        cls.doc.close()

    def test_p197_p198_unlabeled_exercise_graphs_detected(self):
        p197 = self.doc[196]
        p198 = self.doc[197]
        clips_197 = c._extract_unlabeled_vector_clips(p197, [])
        clips_198 = c._extract_unlabeled_vector_clips(p198, [])
        self.assertGreaterEqual(len(clips_197), 10)
        self.assertEqual(len(clips_198), 2)
        # Every clip must have real graph height/width (no flat decorative rules)
        for r in clips_197 + clips_198:
            self.assertGreaterEqual(r.width, 32.0)
            self.assertGreaterEqual(r.height, 24.0)

    def test_extract_include_unlabeled_writes_vec_files_and_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            details: dict[str, dict] = {}
            extracted = c.extract_caption_clip_figures(
                PDF_PATH,
                tmp,
                page_start=197,
                page_end=198,
                include_unlabeled=True,
                debug_overlay=True,
                details_out=details,
            )
            vec_keys = [k for k in extracted if k.startswith("vec_p0198_")]
            self.assertEqual(len(vec_keys), 2)
            for k in vec_keys:
                self.assertEqual(details[k]["probe"], "unlabeled_vector")
                self.assertTrue(os.path.isfile(os.path.join(tmp, extracted[k])))
            self.assertTrue(os.path.isfile(os.path.join(tmp, "debug_p0198.png")))


class TestAutoClippedTextRepair(unittest.TestCase):
    def test_p198_unlabeled_vector_auto_trims_top_prose_band(self):
        from PIL import Image
        import numpy as np
        from vector_bbox_crop import _ink_mask
        from clipped_text_repair import find_top_body_band_trim

        with tempfile.TemporaryDirectory() as tmp:
            extracted = c.extract_caption_clip_figures(
                PDF_PATH,
                tmp,
                page_start=197,
                page_end=198,
                include_unlabeled=True,
            )
            p1 = os.path.join(tmp, extracted["vec_p0198_i001"])
            img = Image.open(p1).convert("RGB")
            mask = _ink_mask(img)
            self.assertIsNone(find_top_body_band_trim(mask))


if __name__ == "__main__":
    unittest.main()
