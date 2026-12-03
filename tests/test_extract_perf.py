import os
import sys
import tempfile
import time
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
sys.path.insert(
    0,
    os.path.join(
        os.path.dirname(__file__),
        "..",
        ".agents",
        "skills",
        "verify-book-output",
        "scripts",
    ),
)


def _square_task(x: int) -> int:
    return x * x


class _CountingPageProxy:
    """Thin proxy around a real pymupdf.Page to count expensive API calls."""

    def __init__(self, page: pymupdf.Page):
        self._page = page
        self.counts = {
            "get_text": 0,
            "get_drawings": 0,
            "get_image_info": 0,
            "find_tables": 0,
        }

    def __getattr__(self, name):
        return getattr(self._page, name)

    def get_text(self, *args, **kwargs):
        self.counts["get_text"] += 1
        return self._page.get_text(*args, **kwargs)

    def get_drawings(self, *args, **kwargs):
        self.counts["get_drawings"] += 1
        return self._page.get_drawings(*args, **kwargs)

    def get_image_info(self, *args, **kwargs):
        self.counts["get_image_info"] += 1
        return self._page.get_image_info(*args, **kwargs)

    def find_tables(self, *args, **kwargs):
        self.counts["find_tables"] += 1
        return self._page.find_tables(*args, **kwargs)


class TestExtractPerfCore(unittest.TestCase):
    def test_resolve_workers_threshold_and_override(self):
        import extract_perf as perf

        self.assertEqual(perf.resolve_workers(1), 1)
        self.assertEqual(perf.resolve_workers(11), 1)
        auto_big = perf.resolve_workers(20)
        self.assertGreaterEqual(auto_big, 2)
        self.assertLessEqual(auto_big, 6)
        self.assertEqual(perf.resolve_workers(50, workers=1), 1)
        self.assertEqual(perf.resolve_workers(5, workers=3), 3)
        self.assertEqual(perf.resolve_workers(5, workers=0), 1)

    def test_layout_cache_roundtrip_and_invalidation(self):
        import extract_perf as perf

        with tempfile.TemporaryDirectory() as tmp:
            fake_pdf = os.path.join(tmp, "sample.pdf")
            cache_root = os.path.join(tmp, "cache")
            with open(fake_pdf, "wb") as f:
                f.write(b"%PDF-1.4\nhello")

            cache = perf.LayoutCache(fake_pdf, enabled=True, cache_root=cache_root)
            self.assertIsNone(cache.get_tables(5))
            self.assertIsNone(cache.get_content_limit())

            tbl = perf.CachedTable((10.0, 20.0, 120.0, 90.0), [["x", "y"], ["1", "2"]])
            cache.set_tables(5, [tbl], has_cells=True)
            cache.set_content_limit(1424)

            cache2 = perf.LayoutCache(fake_pdf, enabled=True, cache_root=cache_root)
            loaded = cache2.get_tables(5, require_cells=True)
            self.assertIsNotNone(loaded)
            self.assertEqual(len(loaded), 1)
            self.assertEqual(loaded[0].bbox, (10.0, 20.0, 120.0, 90.0))
            self.assertEqual(loaded[0].extract(), [["x", "y"], ["1", "2"]])
            self.assertEqual(cache2.get_content_limit(), 1424)

            # Disabled cache always misses
            disabled = perf.LayoutCache(fake_pdf, enabled=False, cache_root=cache_root)
            self.assertIsNone(disabled.get_tables(5))
            self.assertIsNone(disabled.get_content_limit())

            # Mutating PDF size invalidates cache key
            with open(fake_pdf, "ab") as f:
                f.write(b"\nmore-bytes")
            cache3 = perf.LayoutCache(fake_pdf, enabled=True, cache_root=cache_root)
            self.assertIsNone(cache3.get_tables(5))
            self.assertIsNone(cache3.get_content_limit())

    def test_page_context_caches_and_skips_plain_text_find_tables(self):
        import extract_perf as perf

        with tempfile.TemporaryDirectory() as tmp:
            pdf_path = os.path.join(tmp, "mini.pdf")
            cache_root = os.path.join(tmp, "cache")

            doc = pymupdf.open()
            # Page 0: pure text, no drawings at all
            p0 = doc.new_page(width=400, height=400)
            p0.insert_text((40, 60), "Plain paragraph without any lines or tables.")

            # Page 1: explicit 2x2 grid table with lines
            p1 = doc.new_page(width=400, height=400)
            shape = p1.new_shape()
            for y in (60, 90, 120):
                shape.draw_line((40, y), (240, y))
            for x in (40, 140, 240):
                shape.draw_line((x, 60), (x, 120))
            shape.finish(color=(0, 0, 0), width=1.0)
            shape.commit()
            p1.insert_text((50, 80), "ColA")
            p1.insert_text((150, 80), "ColB")
            p1.insert_text((50, 110), "10")
            p1.insert_text((150, 110), "20")
            doc.save(pdf_path)
            doc.close()

            doc = pymupdf.open(pdf_path)
            try:
                cache = perf.LayoutCache(pdf_path, enabled=True, cache_root=cache_root)

                # Page 0: plain text -> find_tables must be skipped entirely
                proxy0 = _CountingPageProxy(doc[0])
                ctx0 = perf.PageContext(proxy0, cache=cache)
                _ = ctx0.drawings
                _ = ctx0.drawings
                _ = ctx0.text_dict
                _ = ctx0.text_dict
                _ = ctx0.image_info
                _ = ctx0.image_info
                tabs0 = ctx0.find_tables(extract_cells=True)
                self.assertEqual(tabs0, [])
                self.assertEqual(proxy0.counts["get_drawings"], 1)
                self.assertEqual(proxy0.counts["get_text"], 1)
                self.assertEqual(proxy0.counts["get_image_info"], 1)
                self.assertEqual(proxy0.counts["find_tables"], 0)

                # Page 1: has drawings -> calls find_tables once, then hits cache on new PageContext
                proxy1 = _CountingPageProxy(doc[1])
                ctx1 = perf.PageContext(proxy1, cache=cache)
                tabs1_first = ctx1.find_tables(extract_cells=True)
                tabs1_second = ctx1.find_tables(extract_cells=True)
                self.assertEqual(proxy1.counts["find_tables"], 1)
                self.assertEqual(len(tabs1_first), len(tabs1_second))

                proxy1_again = _CountingPageProxy(doc[1])
                ctx1_again = perf.PageContext(proxy1_again, cache=cache)
                tabs1_cached = ctx1_again.find_tables(extract_cells=True)
                self.assertEqual(proxy1_again.counts["find_tables"], 0)
                self.assertEqual(len(tabs1_cached), len(tabs1_first))
            finally:
                doc.close()

    def test_run_page_tasks_order_single_and_parallel(self):
        import extract_perf as perf

        items = [1, 2, 3, 4, 5, 6]
        self.assertEqual(perf.run_page_tasks(items, _square_task, workers=1), [1, 4, 9, 16, 25, 36])
        self.assertEqual(perf.run_page_tasks(items, _square_task, workers=2), [1, 4, 9, 16, 25, 36])


class TestInMemoryImagePipeline(unittest.TestCase):
    def _make_sample_image(self, bg=(255, 255, 255), with_top_band=True):
        import numpy as np
        from PIL import Image

        arr = np.full((260, 320, 3), bg, dtype=np.uint8)
        if with_top_band:
            # Short clipped prose band glued near top edge
            arr[6:24, 30:290] = (20, 20, 20)
        # Main artwork block separated by whitespace
        arr[70:220, 60:260] = (30, 80, 160)
        return Image.fromarray(arr, mode="RGB")

    def test_crop_pil_image_pixel_identical_white_and_tinted_bg(self):
        import numpy as np
        from PIL import Image
        import vector_bbox_crop as vbc

        for bg in ((255, 255, 255), (240, 242, 245)):
            for prefer_bottom in (True, False):
                img = self._make_sample_image(bg=bg, with_top_band=True)
                with tempfile.TemporaryDirectory() as tmp:
                    f_old = os.path.join(tmp, "old.png")
                    img.save(f_old)
                    _, box_old = vbc.crop_image_file(
                        f_old, margin=24, prefer_bottom_band=prefer_bottom
                    )
                    arr_old = np.asarray(Image.open(f_old).convert("RGB"))

                cropped_pil, box_new = vbc.crop_pil_image(
                    img, margin=24, prefer_bottom_band=prefer_bottom
                )
                arr_new = np.asarray(cropped_pil.convert("RGB"))
                self.assertEqual(box_old, box_new)
                self.assertTrue(np.array_equal(arr_old, arr_new))

    def test_trim_clipped_body_bands_pil_pixel_identical(self):
        import numpy as np
        from PIL import Image
        import clipped_text_repair as ctr

        img = self._make_sample_image(bg=(255, 255, 255), with_top_band=True)
        with tempfile.TemporaryDirectory() as tmp:
            f_old = os.path.join(tmp, "fig_demo.png")
            img.save(f_old)
            rep_old = ctr.trim_clipped_body_bands(
                f_old, margin=24, prefer_bottom_band=False
            )
            arr_old = np.asarray(Image.open(f_old).convert("RGB"))

        trimmed_pil, rep_new = ctr.trim_clipped_body_bands_pil(
            img, image_name="fig_demo.png", margin=24, prefer_bottom_band=False
        )
        arr_new = np.asarray(trimmed_pil.convert("RGB"))
        self.assertTrue(rep_old["resolved"])
        self.assertTrue(rep_new["resolved"])
        self.assertEqual(rep_old["crop_box_xyxy"], rep_new["crop_box_xyxy"])
        self.assertTrue(np.array_equal(arr_old, arr_new))

    def test_render_and_polish_png_matches_legacy_disk_pipeline(self):
        import numpy as np
        from PIL import Image
        import extract_perf as perf
        import vector_bbox_crop as vbc
        import clipped_text_repair as ctr

        with tempfile.TemporaryDirectory() as tmp:
            doc = pymupdf.open()
            page = doc.new_page(width=300, height=300)
            # Clipped prose line near top of clip
            page.insert_text((30, 35), "clipped line of body prose here", fontsize=9)
            # Main vector box below whitespace gap
            shape = page.new_shape()
            shape.draw_rect(pymupdf.Rect(50, 80, 220, 200))
            shape.finish(color=(0, 0.2, 0.8), fill=(0.9, 0.95, 1.0), width=1.5)
            shape.commit()
            clip = pymupdf.Rect(20, 24, 260, 220)

            legacy_path = os.path.join(tmp, "legacy.png")
            pix = page.get_pixmap(matrix=pymupdf.Matrix(2.5, 2.5), clip=clip, alpha=False)
            pix.save(legacy_path)
            vbc.crop_image_file(legacy_path, margin=24, prefer_bottom_band=False)
            ctr.trim_clipped_body_bands(legacy_path, margin=24, prefer_bottom_band=False)

            fast_path = os.path.join(tmp, "fast.png")
            perf.render_and_polish_png(
                page, clip, fast_path, zoom=2.5, margin=24, prefer_bottom_band=False
            )
            doc.close()

            arr_legacy = np.asarray(Image.open(legacy_path).convert("RGB"))
            arr_fast = np.asarray(Image.open(fast_path).convert("RGB"))
            self.assertTrue(np.array_equal(arr_legacy, arr_fast))
            self.assertEqual(
                os.path.isfile(os.path.join(tmp, "legacy.clip_issues.json")),
                os.path.isfile(os.path.join(tmp, "fast.clip_issues.json")),
            )


PDF_STEWART = (
    "Calculus Early Transcendentals, Metric Edition by Stewart J., Clegg D., Watson S "
    "(by Stewart J., Clegg D., Watson S.) (z-library.sk, 1lib.sk, z-lib.sk).pdf"
)


class TestFigureExtractorPerf(unittest.TestCase):
    def test_figures_workers_and_cache_equivalence(self):
        import numpy as np
        from PIL import Image
        import caption_clip_figure_extractor as c

        with tempfile.TemporaryDirectory() as tmp:
            d_single = os.path.join(tmp, "w1")
            d_multi = os.path.join(tmp, "w2")
            det1: dict[str, dict] = {}
            det2: dict[str, dict] = {}

            ext1 = c.extract_caption_clip_figures(
                PDF_STEWART,
                d_single,
                page_start=193,
                page_end=198,
                include_unlabeled=True,
                details_out=det1,
                workers=1,
                use_cache=False,
            )
            ext2 = c.extract_caption_clip_figures(
                PDF_STEWART,
                d_multi,
                page_start=193,
                page_end=198,
                include_unlabeled=True,
                details_out=det2,
                workers=2,
                use_cache=True,
            )
            self.assertEqual(ext1, ext2)
            self.assertEqual(det1, det2)
            for key in ("6", "7", "vec_p0198_i001"):
                self.assertIn(key, ext1)
                a1 = np.asarray(Image.open(os.path.join(d_single, ext1[key])).convert("RGB"))
                a2 = np.asarray(Image.open(os.path.join(d_multi, ext2[key])).convert("RGB"))
                self.assertTrue(np.array_equal(a1, a2), f"Pixel mismatch on {key}")


class TestTableExtractorsPerf(unittest.TestCase):
    def test_table_images_workers_and_cache_equivalence(self):
        import numpy as np
        from PIL import Image
        import caption_clip_table_extractor as timg

        with tempfile.TemporaryDirectory() as tmp:
            d1 = os.path.join(tmp, "t_w1")
            d2 = os.path.join(tmp, "t_w2")
            r1 = timg.extract_caption_clip_tables(
                PDF_STEWART,
                d1,
                page_start=196,
                page_end=201,
                include_unlabeled=True,
                workers=1,
                use_cache=False,
            )
            r2 = timg.extract_caption_clip_tables(
                PDF_STEWART,
                d2,
                page_start=196,
                page_end=201,
                include_unlabeled=True,
                workers=2,
                use_cache=True,
            )
            self.assertEqual(r1, r2)
            self.assertGreaterEqual(len(r1), 2)
            for key, info in r1.items():
                a1 = np.asarray(Image.open(os.path.join(d1, info["file"])).convert("RGB"))
                a2 = np.asarray(Image.open(os.path.join(d2, r2[key]["file"])).convert("RGB"))
                self.assertTrue(np.array_equal(a1, a2), f"Pixel mismatch on {key}")

    def test_table_json_workers_and_shared_cache_equivalence(self):
        import words_cluster_table_extractor as tjson

        t1 = tjson.extract_words_cluster_tables(
            PDF_STEWART,
            page_start=196,
            page_end=201,
            include_unlabeled=True,
            workers=1,
            use_cache=False,
        )
        t2 = tjson.extract_words_cluster_tables(
            PDF_STEWART,
            page_start=196,
            page_end=201,
            include_unlabeled=True,
            workers=2,
            use_cache=True,
        )
        self.assertEqual(t1, t2)
        self.assertIn("tbl_p0198_i001", t1)
        self.assertIn("tbl_p0199_i001", t1)


class TestOtherExtractorsPerf(unittest.TestCase):
    def test_embedded_images_workers_equivalence_and_pixels(self):
        import numpy as np
        from PIL import Image
        import extract_all_embedded_images as emb

        with tempfile.TemporaryDirectory() as tmp:
            d1 = os.path.join(tmp, "e_w1")
            d2 = os.path.join(tmp, "e_w2")
            r1 = emb.extract_all_embedded_images(
                PDF_STEWART, d1, page_start=264, page_end=269, mode="render", workers=1
            )
            r2 = emb.extract_all_embedded_images(
                PDF_STEWART, d2, page_start=264, page_end=269, mode="render", workers=2
            )
            self.assertEqual(r1, r2)
            self.assertGreaterEqual(len(r1), 1)
            for rec in r1:
                a1 = np.asarray(Image.open(os.path.join(d1, rec["file"])).convert("RGB"))
                a2 = np.asarray(Image.open(os.path.join(d2, rec["file"])).convert("RGB"))
                self.assertTrue(np.array_equal(a1, a2), f"Pixel mismatch on {rec['file']}")

    def test_pdf_text_extractor_workers_equivalence(self):
        import pdf_text_extractor as txt

        with tempfile.TemporaryDirectory() as tmp:
            pdf_path = os.path.join(tmp, "book.pdf")
            doc = pymupdf.open()
            for ch in range(1, 5):
                for p in range(3):
                    page = doc.new_page(width=400, height=500)
                    heading = f"CHAPTER {ch} Sample Topic {ch}" if p == 0 else f"Page {p + 1}"
                    page.insert_text((40, 80), heading, fontsize=14)
                    page.insert_text(
                        (40, 120),
                        f"Body text for chapter {ch}, page {p + 1}. " * 6,
                        fontsize=10,
                    )
            doc.set_toc([[1, f"Chapter {c}", (c - 1) * 3 + 1] for c in range(1, 5)])
            doc.save(pdf_path)
            doc.close()

            o1 = os.path.join(tmp, "out1")
            o2 = os.path.join(tmp, "out2")
            f1 = txt.extract_pdf_text(pdf_path, o1, workers=1)
            f2 = txt.extract_pdf_text(pdf_path, o2, workers=2)
            self.assertEqual([os.path.basename(x) for x in f1], [os.path.basename(x) for x in f2])
            self.assertEqual(len(f1), 4)
            for p1, p2 in zip(f1, f2):
                with open(p1, encoding="utf-8") as fh1, open(p2, encoding="utf-8") as fh2:
                    self.assertEqual(fh1.read(), fh2.read())

    def test_callout_red_box_workers_equivalence(self):
        import callout_red_box as crb

        b1 = crb.detect_red_boxes(PDF_STEWART, start_page=188, end_page=198, workers=1)
        b2 = crb.detect_red_boxes(PDF_STEWART, start_page=188, end_page=198, workers=2)
        self.assertEqual(b1, b2)


class TestPipelineAndAuditPerf(unittest.TestCase):
    def test_verify_translation_verify_pair_in_process(self):
        import verify_translation as vt

        with tempfile.TemporaryDirectory() as tmp:
            raw_p = os.path.join(tmp, "ch1.md")
            ok_p = os.path.join(tmp, "ch1_ok.md")
            bad_p = os.path.join(tmp, "ch1_bad.md")
            with open(raw_p, "w", encoding="utf-8") as f:
                f.write("# Chapter 1\n\n" + ("Some detailed English paragraph text. " * 10) + "\n")
            with open(ok_p, "w", encoding="utf-8") as f:
                f.write("# Chương 1\n\n" + ("Đoạn văn bản tiếng Việt dịch đầy đủ. " * 10) + "\n")
            with open(bad_p, "w", encoding="utf-8") as f:
                f.write("# Chương 1\n\nQuá ngắn.\n")

            passed, issues, summary = vt.verify_pair(raw_p, ok_p)
            self.assertTrue(passed)
            self.assertEqual(issues, [])
            self.assertTrue(summary.startswith("PASS:"))

            passed2, issues2, _ = vt.verify_pair(raw_p, bad_p)
            self.assertFalse(passed2)
            self.assertGreaterEqual(len(issues2), 1)

    def test_remap_collect_figure_captions_page_cache(self):
        import remap_chunk_figures as rcf

        doc = pymupdf.open(PDF_STEWART)
        try:
            cache: dict = {}
            c1 = rcf.collect_figure_captions(doc, 193, 195, page_caps_cache=cache)
            self.assertIn(193, cache)
            self.assertIn(194, cache)
            c2 = rcf.collect_figure_captions(doc, 192, 196, page_caps_cache=cache)
            self.assertIn("6", c1)
            self.assertIn("6", c2)
        finally:
            doc.close()

    def test_audit_figures_batch_and_cache(self):
        import audit_figures as af

        res = af.audit_chapters_batch(
            PDF_STEWART,
            ["22_28_The_Derivative_as_a_Function"],
            workers=1,
            use_cache=True,
        )
        self.assertIn("22_28_The_Derivative_as_a_Function", res)

    def test_book_pipeline_cli_flags(self):
        import book_pipeline as bp

        parser = bp.build_parser()
        a_fig = parser.parse_args(["figures", "x.pdf", "--book", "b", "--workers", "2", "--no-cache"])
        self.assertEqual(a_fig.workers, 2)
        self.assertTrue(a_fig.no_cache)
        a_tab = parser.parse_args(["tables", "x.pdf", "--book", "b", "--workers", "3", "--no-cache"])
        self.assertEqual(a_tab.workers, 3)
        self.assertTrue(a_tab.no_cache)
        a_timg = parser.parse_args(["table-images", "x.pdf", "--book", "b", "--workers", "2", "--no-cache"])
        self.assertEqual(a_timg.workers, 2)
        self.assertTrue(a_timg.no_cache)
        a_emb = parser.parse_args(["embedded-images", "x.pdf", "--book", "b", "--workers", "4"])
        self.assertEqual(a_emb.workers, 4)
        a_aud = parser.parse_args(["audit-figures", "--book", "b", "--pdf", "x.pdf", "--workers", "2", "--no-cache"])
        self.assertEqual(a_aud.workers, 2)
        self.assertTrue(a_aud.no_cache)

    def test_content_page_limit_exact_and_cached(self):
        import caption_clip_figure_extractor as c

        doc = pymupdf.open(PDF_STEWART)
        try:
            lim_cold = c.content_page_limit(doc, use_cache=False)
            lim_cached = c.content_page_limit(doc, use_cache=True)
            lim_cached2 = c.content_page_limit(doc, use_cache=True)
            self.assertEqual(lim_cold, 1424)
            self.assertEqual(lim_cached, 1424)
            self.assertEqual(lim_cached2, 1424)
        finally:
            c._evict_doc_cache(doc)
            doc.close()

    def test_page_context_evicts_stale_closed_doc_on_id_reuse_and_updates_cache(self):
        import extract_perf as perf

        with tempfile.TemporaryDirectory() as tmp:
            pdf_path = os.path.join(tmp, "reopen.pdf")
            d0 = pymupdf.open()
            p0 = d0.new_page(width=300, height=300)
            p0.insert_text((40, 60), "hello stale cache test")
            d0.save(pdf_path)
            d0.close()

            doc1 = pymupdf.open(pdf_path)
            ctx_closed = perf.PageContext(doc1[0], cache=perf.LayoutCache(pdf_path, enabled=True))
            doc1.close()

            doc2 = pymupdf.open(pdf_path)
            try:
                # Simulate Python reusing id(doc1) == id(doc2) without explicit eviction
                reused_key = (getattr(doc2, "name", "") or "", id(doc2), 0, len(doc2))
                perf._PAGE_CTX_CACHE[reused_key] = ctx_closed

                ctx2 = perf.get_page_context(doc2[0])
                self.assertIsNot(ctx2, ctx_closed)
                self.assertIs(ctx2.page.parent, doc2)
                self.assertGreaterEqual(len(ctx2.text_words), 1)

                # Updating doc layout cache to disabled must update existing PageContext
                perf.attach_doc_layout_cache(doc2, perf.LayoutCache(pdf_path, enabled=False))
                ctx2_after = perf.get_page_context(doc2[0])
                self.assertIsNotNone(ctx2_after.cache)
                self.assertFalse(ctx2_after.cache.enabled)
            finally:
                perf.evict_doc_context_cache(doc2)
                doc2.close()


class TestUnlabeledVectorQualityFixes(unittest.TestCase):
    def test_unlabeled_skips_decorative_banners_math_radicals_and_callout_boxes(self):
        import caption_clip_figure_extractor as c

        doc = pymupdf.open(PDF_STEWART)
        try:
            # Page 188: section 2.8 banner must NOT be extracted as unlabeled vector
            clips_188 = c._extract_unlabeled_vector_clips(doc[187], [])
            for r in clips_188:
                txt = doc[187].get_text("text", clip=r)
                self.assertNotIn("The Derivative as a Function", txt)

            # Page 190: inline sqrt(x) prose must NOT be extracted as unlabeled vector
            clips_190 = c._extract_unlabeled_vector_clips(doc[189], [])
            for r in clips_190:
                txt = doc[189].get_text("text", clip=r)
                self.assertNotIn("reasonable by looking", txt)

            # Page 191: green Leibniz biography box must NOT be extracted as vec_*
            clips_191 = c._extract_unlabeled_vector_clips(doc[190], [])
            self.assertEqual(clips_191, [])

            # Page 192: red Theorem 4 box must NOT be extracted as vec_*
            clips_192 = c._extract_unlabeled_vector_clips(doc[191], [])
            for r in clips_192:
                txt = doc[191].get_text("text", clip=r)
                self.assertNotIn("Theorem", txt)

            # Page 193: purple PS box must NOT be extracted as vec_*
            clips_193 = c._extract_unlabeled_vector_clips(doc[192], [])
            self.assertEqual(clips_193, [])

            # Page 196: Exercises banner & tiny calculator icon must NOT be extracted;
            # exercise sub-items (e) f'(4)... must NOT bleed into graph clip
            clips_196 = c._extract_unlabeled_vector_clips(doc[195], [])
            for r in clips_196:
                txt = doc[195].get_text("text", clip=r)
                self.assertNotIn("Exercises", txt)
                self.assertNotIn("Graph the function", txt)
                self.assertNotIn("(e)", txt)
        finally:
            c._evict_doc_cache(doc)
            doc.close()

    def test_p197_p199_p207_clean_labels_no_exercise_numbers_and_no_bar_only_trim(self):
        import caption_clip_figure_extractor as c

        doc = pymupdf.open(PDF_STEWART)
        try:
            # Page 197: Percentage / of full charge must NOT be clipped at x0
            clips_197 = c._extract_unlabeled_vector_clips(doc[196], [])
            charge_clips = [
                r for r in clips_197 if "charge" in doc[196].get_text("text", clip=r)
            ]
            self.assertEqual(len(charge_clips), 1)
            self.assertLessEqual(charge_clips[0].x0, 317.0)
            self.assertIn("Percentage", doc[196].get_text("text", clip=charge_clips[0]))

            # Page 199: 43. and 45. Graph the function must NOT be inside graph clips
            clips_199 = c._extract_unlabeled_vector_clips(doc[198], [])
            for r in clips_199:
                txt = doc[198].get_text("text", clip=r)
                self.assertNotIn("43.", txt)
                self.assertNotIn("Graph the function", txt)

            # Page 207: rendered clips must keep the actual figure, not just a thin blue bar
            with tempfile.TemporaryDirectory() as tmp:
                ext_207 = c.extract_caption_clip_figures(
                    PDF_STEWART,
                    tmp,
                    page_start=206,
                    page_end=207,
                    include_unlabeled=True,
                    workers=1,
                    use_cache=False,
                )
                from PIL import Image

                for fname in ext_207.values():
                    with Image.open(os.path.join(tmp, fname)) as im:
                        self.assertGreaterEqual(im.width, 140)
        finally:
            c._evict_doc_cache(doc)
            doc.close()

    def test_p212_blocks_bold_heading_and_deduplicates_nested_unlabeled_clips(self):
        import caption_clip_figure_extractor as c

        doc = pymupdf.open(PDF_STEWART)
        try:
            clips_212 = c._extract_unlabeled_vector_clips(doc[211], [])
            lower_clips = [r for r in clips_212 if r.y0 >= 390.0]
            self.assertEqual(
                len(lower_clips),
                1,
                f"Expected 1 deduplicated graph clip on p212 y>=390, got {lower_clips}",
            )
            clip = lower_clips[0]
            txt = doc[211].get_text("text", clip=clip)
            self.assertNotIn("Constant Multiple Rule", txt)
            self.assertNotIn("Geometric Interpretation", txt)
            self.assertIn("y", txt)
            self.assertIn("x", txt)
            self.assertGreaterEqual(clip.y0, 425.0)
        finally:
            c._evict_doc_cache(doc)
            doc.close()

    def test_clipped_text_repair_selective_top_heading_trim(self):
        import numpy as np
        import clipped_text_repair as ctr
        from PIL import Image

        # Simulate vec_p0212_i001.png: 2px sliver (y=24..25) + 22px bold heading (y=31..52) + graph (y=74..284)
        arr = np.full((309, 380, 3), 255, dtype=np.uint8)
        arr[24:26, 40:260] = 30
        arr[31:53, 30:320] = 30
        arr[74:285, 40:340] = 40
        img = Image.fromarray(arr, mode="RGB")

        polished, rep = ctr.trim_clipped_body_bands_pil(
            img,
            image_name="vec_p0212_i001.png",
            trim_top_heading=True,
        )
        self.assertTrue(rep["resolved"])
        self.assertIsNotNone(rep["top_trim"])
        self.assertGreaterEqual(rep["top_trim"], 53)
        self.assertLessEqual(rep["top_trim"], 74)
        self.assertLess(polished.height, 260)

        # Clean graph without top heading must NOT be trimmed
        clean_arr = np.full((260, 340, 3), 255, dtype=np.uint8)
        clean_arr[20:240, 30:310] = 40
        clean_img = Image.fromarray(clean_arr, mode="RGB")
        _, clean_rep = ctr.trim_clipped_body_bands_pil(
            clean_img,
            image_name="clean.png",
            trim_top_heading=True,
        )
        self.assertFalse(clean_rep["resolved"])


if __name__ == "__main__":
    unittest.main()
