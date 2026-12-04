import argparse
import os
import posixpath
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from html.parser import HTMLParser


_WS_RE = re.compile(r"\s+")
_MULTI_NL_RE = re.compile(r"\n{3,}")


class HtmlToMarkdownParser(HTMLParser):
    def __init__(self, image_map: dict[str, str] | None = None, base_dir: str = ""):
        super().__init__()
        self.output = []
        self.in_pre = False
        self.in_code = False
        self.in_heading = 0
        self.skip_tags = {"script", "style", "head", "title"}
        self.current_skip = 0
        self.image_map = image_map or {}
        self.base_dir = base_dir

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        if tag in self.skip_tags:
            self.current_skip += 1
            return
        if self.current_skip > 0:
            return

        attr_dict = dict(attrs)
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            level = int(tag[1])
            self.in_heading = level
            self.output.append(f"\n\n{'#' * level} ")
        elif tag == "p":
            self.output.append("\n\n")
        elif tag == "br":
            self.output.append("\n")
        elif tag == "li":
            self.output.append("\n- ")
        elif tag == "pre":
            self.in_pre = True
            self.output.append("\n\n```\n")
        elif tag == "code" and not self.in_pre:
            self.in_code = True
            self.output.append("`")
        elif tag == "blockquote":
            self.output.append("\n\n> ")
        elif tag == "img":
            src = attr_dict.get("src", "")
            alt = attr_dict.get("alt", "image")
            if src:
                resolved = posixpath.normpath(posixpath.join(self.base_dir, src))
                mapped = self.image_map.get(resolved) or self.image_map.get(os.path.basename(src))
                final_src = f"images/{mapped}" if mapped else src
                self.output.append(f"\n\n![{alt}]({final_src})\n\n")

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag in self.skip_tags:
            self.current_skip = max(0, self.current_skip - 1)
            return
        if self.current_skip > 0:
            return

        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.in_heading = 0
            self.output.append("\n")
        elif tag == "pre":
            self.in_pre = False
            self.output.append("\n```\n\n")
        elif tag == "code" and not self.in_pre:
            self.in_code = False
            self.output.append("`")

    def handle_data(self, data):
        if self.current_skip > 0:
            return
        if self.in_pre:
            self.output.append(data)
        else:
            cleaned = _WS_RE.sub(" ", data)
            self.output.append(cleaned)

    def get_markdown(self):
        raw = "".join(self.output)
        raw = _MULTI_NL_RE.sub("\n\n", raw)
        return raw.strip()


def get_spine_files(zf: zipfile.ZipFile):
    container_xml = zf.read("META-INF/container.xml")
    root = ET.fromstring(container_xml)
    ns = {"c": "urn:oasis:names:tc:opendocument:xmlns:container"}
    rootfile = root.find(".//c:rootfile", ns)
    if rootfile is None:
        raise ValueError("Invalid EPUB: missing rootfile in container.xml")

    opf_path = rootfile.attrib["full-path"]
    opf_dir = posixpath.dirname(opf_path)

    opf_xml = zf.read(opf_path)
    opf_root = ET.fromstring(opf_xml)

    manifest = {}
    for elem in opf_root.iter():
        if elem.tag.endswith("item"):
            item_id = elem.attrib.get("id")
            href = elem.attrib.get("href")
            media_type = elem.attrib.get("media-type", "")
            if item_id and href and ("html" in media_type or "xml" in media_type):
                full_href = posixpath.normpath(posixpath.join(opf_dir, href))
                manifest[item_id] = full_href

    spine_files = []
    for elem in opf_root.iter():
        if elem.tag.endswith("itemref"):
            idref = elem.attrib.get("idref")
            if idref in manifest:
                spine_files.append(manifest[idref])

    return spine_files


def extract_epub_images(zf: zipfile.ZipFile, images_dir: str) -> dict[str, str]:
    """Extract binary image files from EPUB into images_dir and return zip_path -> basename map."""
    os.makedirs(images_dir, exist_ok=True)
    image_exts = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp"}
    image_map: dict[str, str] = {}
    used_names: set[str] = set()

    for info in zf.infolist():
        if info.is_dir():
            continue
        ext = os.path.splitext(info.filename)[1].lower()
        if ext not in image_exts:
            continue
        base = os.path.basename(info.filename)
        target_name = base
        counter = 1
        while target_name in used_names:
            stem, suffix = os.path.splitext(base)
            target_name = f"{stem}_{counter}{suffix}"
            counter += 1
        used_names.add(target_name)
        with open(os.path.join(images_dir, target_name), "wb") as f:
            f.write(zf.read(info.filename))
        image_map[posixpath.normpath(info.filename)] = target_name
        image_map[base] = target_name

    return image_map


def main():
    parser = argparse.ArgumentParser(description="Token-efficient EPUB chapter extractor")
    parser.add_argument("epub_path", help="Path to source .epub file")
    parser.add_argument("--out-dir", default="raw", help="Output directory for Markdown (default: raw)")
    parser.add_argument("--images-dir", help="Optional output directory to extract binary images (e.g. output/<book>/images)")
    parser.add_argument("--index", type=int, help="Extract specific spine index only (1-based)")
    parser.add_argument("--list", action="store_true", help="List spine files with index only")
    args = parser.parse_args()

    if not os.path.exists(args.epub_path):
        print(f"ERROR: File not found: {args.epub_path}")
        sys.exit(1)

    with zipfile.ZipFile(args.epub_path, "r") as zf:
        spine_files = get_spine_files(zf)

        if args.list:
            for idx, f in enumerate(spine_files, 1):
                print(f"{idx}: {f}")
            return

        image_map = extract_epub_images(zf, args.images_dir) if args.images_dir else {}
        if args.images_dir:
            img_count = len(set(image_map.values()))
            print(f"OK: Extracted {img_count} image(s) to '{args.images_dir}/'")

        os.makedirs(args.out_dir, exist_ok=True)
        targets = (
            [(args.index, spine_files[args.index - 1])]
            if args.index and 1 <= args.index <= len(spine_files)
            else list(enumerate(spine_files, 1))
        )

        extracted_count = 0
        for idx, internal_path in targets:
            html_bytes = zf.read(internal_path)
            html_text = html_bytes.decode("utf-8", errors="replace")

            md_parser = HtmlToMarkdownParser(
                image_map=image_map,
                base_dir=posixpath.dirname(internal_path),
            )
            md_parser.feed(html_text)
            md_content = md_parser.get_markdown()

            if len(md_content) < 50:
                continue

            base_name = os.path.splitext(os.path.basename(internal_path))[0]
            out_file = os.path.join(args.out_dir, f"{idx:02d}_{base_name}.md")
            with open(out_file, "w", encoding="utf-8") as f:
                f.write(md_content + "\n")
            extracted_count += 1

        print(f"OK: Extracted {extracted_count} file(s) to '{args.out_dir}/' (Total spine items: {len(spine_files)})")


if __name__ == "__main__":
    main()
