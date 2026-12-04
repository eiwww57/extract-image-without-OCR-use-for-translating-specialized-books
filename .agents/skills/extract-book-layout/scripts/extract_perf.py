"""Shared performance utilities for PDF/image extraction scripts.

Provides:
- ``LayoutCache``: lightweight, auto-invalidated disk cache in ``.cache/extract_layout/``
  for expensive PyMuPDF ``find_tables()`` layout/ONNX results and ``content_page_limit``.
- ``PageContext``: per-page in-memory cache so ``get_text``, ``get_drawings``,
  ``get_image_info``, and ``find_tables`` execute at most once per page.
- ``resolve_workers`` / ``partition_pages`` / ``run_page_tasks``: threshold-aware
  multiprocessing with deterministic page-order merging and ONNX thread capping.
"""

from __future__ import annotations

import atexit
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import threading
from typing import Any, Callable, Sequence, TypeVar

import pymupdf

PARALLEL_PAGE_THRESHOLD = 12
DEFAULT_PNG_COMPRESS_LEVEL = 6
_CACHE_SCHEMA_VERSION = 1

_T = TypeVar("_T")
_R = TypeVar("_R")


def _default_cache_root() -> str:
    # .agents/skills/extract-book-layout/scripts/extract_perf.py -> repo root is parents[4]
    repo_root = Path(__file__).resolve().parents[4]
    return str(repo_root / ".cache" / "extract_layout")


def resolve_workers(
    num_pages: int,
    workers: int | None = None,
    threshold: int = PARALLEL_PAGE_THRESHOLD,
) -> int:
    """Choose worker count: single-process below threshold, capped multi-process above."""
    if workers is not None:
        return max(1, int(workers))
    if num_pages < threshold:
        return 1
    cpu = os.cpu_count() or 4
    return max(1, min(6, max(2, cpu // 2), num_pages))


def partition_pages(
    page_start: int,
    page_end: int,
    workers: int,
) -> list[tuple[int, int]]:
    """Split [page_start, page_end) into contiguous balanced (start, end) ranges."""
    total = max(0, page_end - page_start)
    if total == 0:
        return []
    w = max(1, min(workers, total))
    if w == 1:
        return [(page_start, page_end)]
    # Use up to 2x workers chunks so dense/sparse chapters stay load-balanced
    n_chunks = min(total, w * 2)
    base, rem = divmod(total, n_chunks)
    ranges: list[tuple[int, int]] = []
    cur = page_start
    for i in range(n_chunks):
        size = base + (1 if i < rem else 0)
        ranges.append((cur, cur + size))
        cur += size
    return ranges


class CachedTable:
    """Lightweight stand-in for PyMuPDF Table supporting .bbox and .extract()."""

    __slots__ = ("bbox", "_cells")

    def __init__(
        self,
        bbox: Sequence[float],
        cells: list[list[str | None]] | None = None,
    ) -> None:
        self.bbox = (float(bbox[0]), float(bbox[1]), float(bbox[2]), float(bbox[3]))
        self._cells = cells

    def extract(self) -> list[list[str | None]]:
        return self._cells if self._cells is not None else []


def _atomic_write_json(path: str, payload: dict[str, Any]) -> None:
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    tmp_path = f"{path}.{os.getpid()}.{threading.get_ident()}.tmp"
    try:
        with open(tmp_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False)
        os.replace(tmp_path, path)
    except OSError:
        try:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
        except OSError:
            pass


class LayoutCache:
    """Auto-invalidated disk cache for per-PDF layout/find_tables metadata."""

    def __init__(
        self,
        pdf_path: str | None,
        enabled: bool = True,
        cache_root: str | None = None,
    ) -> None:
        self.enabled = bool(enabled and pdf_path and os.path.isfile(pdf_path))
        self.dir_path: str | None = None
        if not self.enabled or not pdf_path:
            return
        try:
            st = os.stat(pdf_path)
        except OSError:
            self.enabled = False
            return
        abs_path = os.path.abspath(pdf_path)
        ver = getattr(pymupdf, "__version__", "0")
        sig = f"{abs_path}|{st.st_size}|{st.st_mtime_ns}|{ver}|v{_CACHE_SCHEMA_VERSION}"
        digest = hashlib.sha1(sig.encode("utf-8")).hexdigest()[:16]
        root = cache_root or _default_cache_root()
        self.dir_path = os.path.join(root, f"{digest}_{st.st_size}_{st.st_mtime_ns}")

    def _tables_path(self, pno: int) -> str:
        assert self.dir_path is not None
        return os.path.join(self.dir_path, f"tables_p{pno:05d}.json")

    def _meta_path(self) -> str:
        assert self.dir_path is not None
        return os.path.join(self.dir_path, "meta.json")

    def _typography_path(self) -> str:
        assert self.dir_path is not None
        return os.path.join(self.dir_path, "typography.json")

    def get_tables(
        self,
        pno: int,
        require_cells: bool = False,
    ) -> list[CachedTable] | None:
        if not self.enabled or not self.dir_path:
            return None
        path = self._tables_path(pno)
        if not os.path.isfile(path):
            return None
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except (OSError, ValueError):
            return None
        if require_cells and not data.get("has_cells"):
            return None
        raw_list = data.get("tables")
        if not isinstance(raw_list, list):
            return None
        return [CachedTable(item["bbox"], item.get("cells")) for item in raw_list]

    def set_tables(
        self,
        pno: int,
        tables: Sequence[CachedTable],
        has_cells: bool = True,
    ) -> None:
        if not self.enabled or not self.dir_path:
            return
        payload = {
            "has_cells": bool(has_cells),
            "tables": [
                {"bbox": list(t.bbox), "cells": t._cells}
                for t in tables
            ],
        }
        _atomic_write_json(self._tables_path(pno), payload)

    def get_content_limit(self) -> int | None:
        if not self.enabled or not self.dir_path:
            return None
        path = self._meta_path()
        if not os.path.isfile(path):
            return None
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            val = data.get("content_page_limit")
            return int(val) if isinstance(val, int) else None
        except (OSError, ValueError):
            return None

    def set_content_limit(self, limit: int) -> None:
        if not self.enabled or not self.dir_path:
            return
        _atomic_write_json(self._meta_path(), {"content_page_limit": int(limit)})

    def get_typography_profile(self) -> dict[str, Any] | None:
        if not self.enabled or not self.dir_path:
            return None
        path = self._typography_path()
        if not os.path.isfile(path):
            return None
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            return data if isinstance(data, dict) else None
        except (OSError, ValueError):
            return None

    def set_typography_profile(self, profile: dict[str, Any]) -> None:
        if not self.enabled or not self.dir_path:
            return
        _atomic_write_json(self._typography_path(), dict(profile))


def page_may_have_tables(drawings: Sequence[dict[str, Any]]) -> bool:
    """Conservative geometric pre-filter before calling PyMuPDF line-based find_tables().

    PyMuPDF's default find_tables(vertical_strategy='lines', horizontal_strategy='lines')
    builds edges strictly from vector drawings. If a page has no drawings with at least
    2 line/curve segments (or a table-sized rectangle/quad), find_tables() is guaranteed
    to return empty.
    """
    if not drawings:
        return False
    edge_ops = 0
    for item in drawings:
        r = item.get("rect")
        if not r:
            continue
        w = float(r[2]) - float(r[0])
        h = float(r[3]) - float(r[1])
        if w < 12.0 and h < 8.0:
            continue
        ops = item.get("items") or ()
        if not ops:
            edge_ops += 1
            if edge_ops >= 2:
                return True
            continue
        for op in ops:
            kind = op[0]
            if kind in ("re", "qu"):
                if w >= 20.0 and h >= 12.0:
                    return True
                edge_ops += 2
            else:
                edge_ops += 1
            if edge_ops >= 2:
                return True
    return False


class PageContext:
    """Per-page lazy cache eliminating redundant PyMuPDF parsing and ONNX find_tables calls."""

    def __init__(
        self,
        page: Any,
        cache: LayoutCache | None = None,
    ) -> None:
        self.page = page
        self.cache = cache
        self._text_dict: dict[str, Any] | None = None
        self._text_words: list[tuple] | None = None
        self._text_plain: str | None = None
        self._drawings: list[dict[str, Any]] | None = None
        self._image_info: list[dict[str, Any]] | None = None
        self._tables: list[CachedTable] | None = None
        self._tables_has_cells: bool = False
        self._extras: dict[str, Any] = {}

    @property
    def text_dict(self) -> dict[str, Any]:
        if self._text_dict is None:
            self._text_dict = self.page.get_text("dict") or {}
        return self._text_dict

    @property
    def text_words(self) -> list[tuple]:
        if self._text_words is None:
            self._text_words = self.page.get_text("words") or []
        return self._text_words

    @property
    def text_plain(self) -> str:
        if self._text_plain is None:
            self._text_plain = self.page.get_text("text") or ""
        return self._text_plain

    @property
    def drawings(self) -> list[dict[str, Any]]:
        if self._drawings is None:
            self._drawings = self.page.get_drawings() or []
        return self._drawings

    @property
    def image_info(self) -> list[dict[str, Any]]:
        if self._image_info is None:
            self._image_info = self.page.get_image_info(xrefs=True) or []
        return self._image_info

    def get_extra(self, key: str, default: Any = None) -> Any:
        return self._extras.get(key, default)

    def set_extra(self, key: str, value: Any) -> None:
        self._extras[key] = value

    def find_tables(self, extract_cells: bool = False) -> list[CachedTable]:
        if self._tables is not None and (not extract_cells or self._tables_has_cells):
            return self._tables

        pno = int(getattr(self.page, "number", 0))
        if self.cache is not None:
            cached = self.cache.get_tables(pno, require_cells=extract_cells)
            if cached is not None:
                self._tables = cached
                self._tables_has_cells = True if extract_cells else any(
                    t._cells is not None for t in cached
                ) or len(cached) == 0
                return cached

        if not page_may_have_tables(self.drawings):
            self._tables = []
            self._tables_has_cells = True
            if self.cache is not None:
                self.cache.set_tables(pno, [], has_cells=True)
            return self._tables

        raw_tables: list[Any] = []
        try:
            tabs = self.page.find_tables(paths=self.drawings)
            raw_tables = list(tabs.tables) if tabs and tabs.tables else []
        except TypeError:
            try:
                tabs = self.page.find_tables()
                raw_tables = list(tabs.tables) if tabs and tabs.tables else []
            except Exception:
                raw_tables = []
        except Exception:
            raw_tables = []

        # Always extract cell text for found tables (~2ms) so one ONNX pass serves
        # figures, table-images, tables JSON, and audit alike.
        result: list[CachedTable] = []
        for tab in raw_tables:
            try:
                cells = tab.extract()
            except Exception:
                cells = None
            result.append(CachedTable(tab.bbox, cells))

        self._tables = result
        self._tables_has_cells = True
        if self.cache is not None:
            self.cache.set_tables(pno, result, has_cells=True)
        return result


_PAGE_CTX_CACHE: dict[tuple[str, int, int, int], PageContext] = {}
_DOC_CACHE_REGISTRY: dict[int, LayoutCache] = {}


def attach_doc_layout_cache(doc: pymupdf.Document, cache: LayoutCache) -> None:
    """Associate a LayoutCache with an open Document so implicit PageContext lookups reuse it."""
    doc_id = id(doc)
    _DOC_CACHE_REGISTRY[doc_id] = cache
    for ctx in list(_PAGE_CTX_CACHE.values()):
        if getattr(ctx.page, "parent", None) is doc:
            ctx.cache = cache


def get_page_context(
    page: pymupdf.Page,
    cache: LayoutCache | None = None,
) -> PageContext:
    """Return (or create) a cached PageContext for an open PyMuPDF page."""
    parent = getattr(page, "parent", None)
    if parent is None:
        return PageContext(page, cache=cache)

    doc_id = id(parent)
    doc_name = getattr(parent, "name", "") or ""
    try:
        doc_len = len(parent)
    except Exception:
        doc_len = 0
    key = (doc_name, doc_id, int(page.number), doc_len)
    ctx = _PAGE_CTX_CACHE.get(key)
    if ctx is not None:
        ctx_parent = getattr(ctx.page, "parent", None)
        if ctx_parent is parent and not getattr(ctx_parent, "is_closed", False):
            if cache is not None:
                ctx.cache = cache
            return ctx
        _PAGE_CTX_CACHE.pop(key, None)

    eff_cache = cache if cache is not None else _DOC_CACHE_REGISTRY.get(doc_id)
    if eff_cache is None and doc_name and os.path.isfile(doc_name):
        eff_cache = LayoutCache(doc_name, enabled=True)
        _DOC_CACHE_REGISTRY[doc_id] = eff_cache

    ctx = PageContext(page, cache=eff_cache)
    if len(_PAGE_CTX_CACHE) > 256:
        _PAGE_CTX_CACHE.clear()
    _PAGE_CTX_CACHE[key] = ctx
    return ctx


def evict_doc_context_cache(doc: pymupdf.Document) -> None:
    """Remove all PageContext and LayoutCache entries bound to doc."""
    doc_id = id(doc)
    _DOC_CACHE_REGISTRY.pop(doc_id, None)
    for key in [k for k in _PAGE_CTX_CACHE if k[1] == doc_id]:
        _PAGE_CTX_CACHE.pop(key, None)


# ---------------------------------------------------------------------------
# Multiprocessing worker pool helpers
# ---------------------------------------------------------------------------

_WORKER_DOCS: dict[str, pymupdf.Document] = {}


def _close_worker_docs() -> None:
    for doc in list(_WORKER_DOCS.values()):
        try:
            evict_doc_context_cache(doc)
            doc.close()
        except Exception:
            pass
    _WORKER_DOCS.clear()


atexit.register(_close_worker_docs)


def get_worker_doc(pdf_path: str) -> pymupdf.Document:
    """Keep one open Document per pdf_path inside a worker process across chunks."""
    doc = _WORKER_DOCS.get(pdf_path)
    if doc is None or getattr(doc, "is_closed", False):
        doc = pymupdf.open(pdf_path)
        _WORKER_DOCS[pdf_path] = doc
    return doc


def _worker_init() -> None:
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    os.environ["MKL_NUM_THREADS"] = "1"
    os.environ["ORT_INTRA_OP_NUM_THREADS"] = "1"


def run_page_tasks(
    items: Sequence[_T],
    worker_fn: Callable[[_T], _R],
    workers: int = 1,
) -> list[_R]:
    """Execute worker_fn over items in-process (workers<=1) or via ProcessPoolExecutor.

    Always preserves input order.
    """
    if not items:
        return []
    if workers <= 1 or len(items) <= 1:
        return [worker_fn(item) for item in items]

    max_workers = min(int(workers), len(items))
    with ProcessPoolExecutor(max_workers=max_workers, initializer=_worker_init) as pool:
        return list(pool.map(worker_fn, items))


def pixmap_to_pil(pix: pymupdf.Pixmap):
    """Convert a PyMuPDF Pixmap (alpha=False) to an RGB PIL Image without PNG roundtrip."""
    from PIL import Image

    if pix.n == 3 and not pix.alpha:
        return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
    if pix.n == 1 and not pix.alpha:
        return Image.frombytes("L", (pix.width, pix.height), pix.samples).convert("RGB")
    rgb_pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
    return Image.frombytes("RGB", (rgb_pix.width, rgb_pix.height), rgb_pix.samples)


def render_and_polish_png(
    page: pymupdf.Page,
    clip: pymupdf.Rect,
    out_path: str,
    *,
    zoom: float = 2.5,
    margin: int = 24,
    margin_left: int | None = None,
    threshold: int = 28,
    prefer_bottom_band: bool = False,
    run_trim_repair: bool = True,
    compress_level: int = DEFAULT_PNG_COMPRESS_LEVEL,
) -> None:
    """Render PDF clip to PIL Image in memory, crop + trim body bands, save PNG once."""
    mat = pymupdf.Matrix(zoom, zoom)
    pix = page.get_pixmap(matrix=mat, clip=clip, alpha=False)
    try:
        from vector_bbox_crop import crop_pil_image, save_image_lossless
        from clipped_text_repair import (
            trim_clipped_body_bands_pil,
            write_clip_issues_sidecar,
        )

        img = pixmap_to_pil(pix)
        img, _ = crop_pil_image(
            img,
            margin=margin,
            threshold=threshold,
            prefer_bottom_band=prefer_bottom_band,
            margin_left=margin_left,
        )
        if run_trim_repair:
            img, rep = trim_clipped_body_bands_pil(
                img,
                image_name=os.path.basename(out_path),
                threshold=threshold,
                margin=margin,
                prefer_bottom_band=prefer_bottom_band,
            )
            if rep.get("resolved"):
                write_clip_issues_sidecar(out_path, rep)
        save_image_lossless(img, out_path, compress_level=compress_level)
    except Exception:
        pix.save(out_path)


def polish_raster_bytes_and_save(
    data: bytes,
    out_path: str,
    *,
    margin: int = 24,
    prefer_bottom_band: bool = False,
    compress_level: int = DEFAULT_PNG_COMPRESS_LEVEL,
) -> None:
    """Crop raw embedded raster bytes in memory and write once (fallback to raw write)."""
    import io

    try:
        from PIL import Image
        from vector_bbox_crop import crop_pil_image, save_image_lossless

        with Image.open(io.BytesIO(data)) as raw_img:
            raw_img.load()
            canvas, box = crop_pil_image(
                raw_img,
                margin=margin,
                prefer_bottom_band=prefer_bottom_band,
            )
            if box is None:
                with open(out_path, "wb") as f:
                    f.write(data)
            else:
                save_image_lossless(canvas, out_path, compress_level=compress_level)
    except Exception:
        with open(out_path, "wb") as f:
            f.write(data)
