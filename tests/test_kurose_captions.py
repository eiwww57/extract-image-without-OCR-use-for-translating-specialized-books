"""Tests for structured figure caption detection and Hybrid 2D zone extraction on Kurose."""

from __future__ import annotations

import os
import sys
import tempfile
import unittest

import pymupdf

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCRIPTS_DIR = os.path.join(REPO_ROOT, ".agents", "skills", "extract-book-layout", "scripts")
if SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SCRIPTS_DIR)

import caption_clip_figure_extractor as cfe
from extract_perf import LayoutCache

KUROSE_PDF = os.path.join(
    REPO_ROOT, "computer-networking-a-top-down-approach-8th-edition.pdf"
)


@unittest.skipUnless(os.path.isfile(KUROSE_PDF), "Kurose PDF not present")
class TestKuroseFigureCaptions(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = pymupdf.open(KUROSE_PDF)

    @classmethod
    def tearDownClass(cls):
        cfe._evict_doc_cache(cls.doc)
        cls.doc.close()

    def test_long_diamond_captions_detected_and_prose_rejected(self):
        # Page 18: Figure 1.2 ♦ A human protocol and a computer network protocol (len 61)
        caps_18 = cfe.find_figure_captions_on_page(self.doc[17])
        self.assertIn("1_2", caps_18)
        self.assertGreaterEqual(caps_18["1_2"].y0, 585.0)
        self.assertLessEqual(caps_18["1_2"].y0, 598.0)

        # Page 25: Figure 1.6 ♦ A hybrid fiber-coaxial access network (len 50)
        caps_25 = cfe.find_figure_captions_on_page(self.doc[24])
        self.assertIn("1_6", caps_25)
        self.assertGreaterEqual(caps_25["1_6"].y0, 586.0)
        self.assertLessEqual(caps_25["1_6"].y0, 598.0)

        # Page 40: has both caption (y~305.7) and body prose (y~365.0) starting with Figure 1.14
        caps_40 = cfe.find_figure_captions_on_page(self.doc[39])
        self.assertIn("1_14", caps_40)
        self.assertGreaterEqual(caps_40["1_14"].y0, 300.0)
        self.assertLessEqual(caps_40["1_14"].y0, 315.0)

        # Page 431: sidebar prose in FuturaLTPro-Book ("Figure 5.17 presents...") must not match
        caps_431 = cfe.find_figure_captions_on_page(self.doc[430])
        self.assertNotIn("5_17", caps_431)

        # Page 488: real Figure 6.15 ♦ caption must be detected before p502/p508 references
        caps_488 = cfe.find_figure_captions_on_page(self.doc[487])
        self.assertIn("6_15", caps_488)
        self.assertGreaterEqual(caps_488["6_15"].y0, 585.0)
        self.assertLessEqual(caps_488["6_15"].y0, 598.0)

    def test_all_272_kurose_figures_detected_across_book(self):
        limit = cfe.content_page_limit(self.doc, use_cache=False)
        first_seen: dict[str, int] = {}
        for pno in range(limit):
            for fid in cfe.find_figure_captions_on_page(self.doc[pno]):
                if fid not in first_seen:
                    first_seen[fid] = pno + 1

        expected_counts = {
            1: 28,
            2: 29,
            3: 61,
            4: 31,
            5: 22,
            6: 33,
            7: 31,
            8: 37,
        }
        for ch, max_num in expected_counts.items():
            for num in range(1, max_num + 1):
                fid = f"{ch}_{num}"
                self.assertIn(fid, first_seen, f"Missing figure {fid}")

        self.assertEqual(first_seen["6_15"], 488)

    def test_book_typography_profile_auto_detected_and_cached(self):
        profile = cfe.get_book_typography_profile(self.doc)
        self.assertEqual(profile.body_family, "TimesLTPro")
        self.assertAlmostEqual(profile.body_size, 10.0, delta=0.5)
        self.assertGreaterEqual(profile.header_y_max, 50.0)
        self.assertLessEqual(profile.header_y_max, 62.0)

        with tempfile.TemporaryDirectory() as tmp:
            cache = LayoutCache(KUROSE_PDF, enabled=True, cache_root=tmp)
            self.assertIsNone(cache.get_typography_profile())
            payload = {
                "body_family": profile.body_family,
                "body_size": profile.body_size,
                "body_line_width_p50": profile.body_line_width_p50,
                "header_y_max": profile.header_y_max,
                "footer_y_min": profile.footer_y_min,
            }
            cache.set_typography_profile(payload)
            loaded = cache.get_typography_profile()
            self.assertEqual(loaded, payload)

    def test_fig_1_6_merges_overlapping_hfc_network_cluster(self):
        clips = cfe._compute_page_figure_clips(self.doc[24])
        self.assertIn("1_6", clips)
        clip, mode = clips["1_6"]
        self.assertEqual(mode, "up")
        # Full HFC diagram spans x~63..468, y~395..589 (not just the single house 68x61)
        self.assertGreaterEqual(clip.width, 360.0)
        self.assertGreaterEqual(clip.height, 175.0)
        self.assertLessEqual(clip.x0, 70.0)
        self.assertLessEqual(clip.y0, 400.0)

    def test_fig_1_14_includes_fdm_header_and_right_time_label(self):
        clips = cfe._compute_page_figure_clips(self.doc[39])
        self.assertIn("1_14", clips)
        clip, mode = clips["1_14"]
        self.assertEqual(mode, "up")
        # Must stay strictly below running header (y~53.9) and include 'FDM' (y~90.7)
        self.assertGreaterEqual(clip.y0, 55.0)
        self.assertLessEqual(clip.y0, 91.0)
        # Must include full TDM bar (x1=337.5) and 'Time' label (x1=360.5)
        self.assertGreaterEqual(clip.x1, 358.0)

    def test_fig_1_20_and_8_15_merge_parallel_columns(self):
        clips_57 = cfe._compute_page_figure_clips(self.doc[56])
        self.assertIn("1_20", clips_57)
        clip_120, _ = clips_57["1_20"]
        self.assertLessEqual(clip_120.x0, 148.0)
        self.assertGreaterEqual(clip_120.x1, 450.0)

        clips_646 = cfe._compute_page_figure_clips(self.doc[645])
        self.assertIn("8_15", clips_646)
        clip_815, _ = clips_646["8_15"]
        self.assertLessEqual(clip_815.x0, 70.0)
        self.assertGreaterEqual(clip_815.x1, 395.0)

    def test_fig_2_5_table_fig_2_27_udp_boxes_and_fig_3_18_pipeline(self):
        # Figure 2.5 (p104): table-like figure directly above Figure 2.5 caption
        clips_104 = cfe._compute_page_figure_clips(self.doc[103])
        self.assertIn("2_5", clips_104)
        clip_25, _ = clips_104["2_5"]
        self.assertGreaterEqual(clip_25.width, 300.0)
        self.assertGreaterEqual(clip_25.height, 110.0)

        # Figure 2.27 (p166): UDP socket colored diagram boxes + Courier code
        clips_166 = cfe._compute_page_figure_clips(self.doc[165])
        self.assertIn("2_27", clips_166)
        clip_227, _ = clips_166["2_27"]
        self.assertGreaterEqual(clip_227.width, 320.0)
        self.assertGreaterEqual(clip_227.height, 200.0)

        # Figure 3.18 (p225): pipeline diagram with 'b. Pipelined operation' panel label
        clips_225 = cfe._compute_page_figure_clips(self.doc[224])
        self.assertIn("3_18", clips_225)
        clip_318, _ = clips_225["3_18"]
        self.assertGreaterEqual(clip_318.width, 300.0)
        self.assertGreaterEqual(clip_318.height, 440.0)

    def test_fig_3_18_includes_full_right_ack_label(self):
        clips_225 = cfe._compute_page_figure_clips(self.doc[224])
        self.assertIn("3_18", clips_225)
        clip_318, _ = clips_225["3_18"]
        # Right annotation "Last bit of first packet arrives, send ACK" reaches x1=455.9
        self.assertGreaterEqual(clip_318.x1, 455.0)

    def test_remaining_11_kurose_fallbacks_now_use_2d_pipeline(self):
        cases = [
            ("3_33", 250),
            ("6_4", 467),
            ("6_10", 478),
            ("7_9", 558),
            ("7_20", 580),
            ("8_3", 623),
            ("8_4", 625),
            ("8_22", 654),
            ("8_23", 655),
            ("8_30", 671),
            ("8_31", 673),
        ]
        for fid, pnum in cases:
            with self.subTest(fid=fid, page=pnum):
                clips = cfe._compute_page_figure_clips(self.doc[pnum - 1])
                self.assertIn(fid, clips, f"Figure {fid} (p{pnum}) still fell back")
                clip, mode = clips[fid]
                self.assertEqual(mode, "up")
                self.assertGreaterEqual(clip.width, 150.0)
                self.assertGreaterEqual(clip.y0, 55.0)


if __name__ == "__main__":
    unittest.main()
