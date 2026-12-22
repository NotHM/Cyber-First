#!/usr/bin/env python3
"""
Cyber-First Single-Source Book, EPUB 3.0 & Photocopiable Workbook Compiler

Reads `books/books.config.json` and compiles pure stdlib HTML + EPUB 3.0 bundles
under `dist/books/`:
  - Student Editions  (all :::teacher blocks strictly stripped!)
  - Teacher's Editions (includes :::teacher pacing/key callouts)
  - Workbooks         (printable handwritten worksheets + zero-spoiler evals)
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist" / "books"

FENCE_RE = re.compile(r"^:::(teacher|meme|hand-and-proof|bug-hunt|metacognition)\s*$")


def transform_containers(md_text: str, edition: str) -> str:
    """Process fenced :::blocks; drop :::teacher completely in student edition."""
    out = []
    in_block: str | None = None
    buf: list[str] = []
    for line in md_text.splitlines():
        if in_block is None:
            m = FENCE_RE.match(line.strip())
            if m:
                in_block = m.group(1)
                buf = []
                continue
            out.append(line)
        else:
            if line.strip() == ":::":
                if in_block == "teacher" and edition == "student":
                    # Strictly strip teacher material from Student Edition
                    pass
                else:
                    label = in_block.replace("-", " ").title()
                    body_html = "<br>\n".join(html.escape(b) for b in buf)
                    out.append(f'<div class="cf-box cf-{in_block}"><h4>{label}</h4>\n{body_html}\n</div>')
                in_block = None
                buf = []
            else:
                buf.append(line)
    return "\n".join(out)


def md_to_basic_html(md_text: str, edition: str) -> str:
    """Lightweight stdlib Markdown-to-HTML serializer preserving code blocks & boxes."""
    processed = transform_containers(md_text, edition)
    lines = processed.splitlines()
    html_lines = []
    in_code = False
    for ln in lines:
        if ln.strip().startswith("```"):
            if not in_code:
                in_code = True
                html_lines.append("<pre><code>")
            else:
                in_code = False
                html_lines.append("</code></pre>")
            continue
        if in_code:
            html_lines.append(html.escape(ln))
            continue
        if ln.startswith('<div class="cf-') or ln.startswith("</div>"):
            html_lines.append(ln)
        elif ln.startswith("# "):
            html_lines.append(f"<h1>{html.escape(ln[2:])}</h1>")
        elif ln.startswith("## "):
            html_lines.append(f"<h2>{html.escape(ln[3:])}</h2>")
        elif ln.startswith("### "):
            html_lines.append(f"<h3>{html.escape(ln[4:])}</h3>")
        elif ln.startswith("- "):
            html_lines.append(f"<li>{html.escape(ln[2:])}</li>")
        elif ln.strip() == "---":
            html_lines.append("<hr>")
        elif ln.strip():
            html_lines.append(f"<p>{html.escape(ln)}</p>")
    return "\n".join(html_lines)


def write_html_book(out_path: Path, title: str, subtitle: str, body_sections: list[str], cover_svg: Path, include_teacher_css: bool = False):
    cov_rel = ""
    if cover_svg.exists():
        cov_rel = cover_svg.read_text(encoding="utf-8")
    teacher_rule = "\n  .cf-teacher { border-left-color: #b45309; background: #fffbeb; }" if include_teacher_css else ""
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{html.escape(title)}</title>
<style>
  body {{ font-family: system-ui, -apple-system, sans-serif; max-width: 900px; margin: 2rem auto; padding: 0 1.5rem; color: #1e293b; line-height: 1.6; }}
  h1, h2, h3 {{ color: #0f172a; }}
  pre {{ background: #0f172a; color: #e2e8f0; padding: 1rem; border-radius: 8px; overflow-x: auto; }}
  .cf-box {{ border-left: 4px solid #0284c7; background: #f8fafc; padding: 0.85rem 1.1rem; margin: 1rem 0; border-radius: 6px; }}{teacher_rule}
  .cf-bug-hunt {{ border-left-color: #dc2626; background: #fef2f2; }}
  .cover {{ margin-bottom: 2rem; }}
</style>
</head>
<body>
<div class="cover">{cov_rel}</div>
<h1>{html.escape(title)}</h1>
<p><em>{html.escape(subtitle)}</em></p>
<hr>
{''.join(body_sections)}
</body>
</html>
"""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(doc, encoding="utf-8")


def write_epub3(out_path: Path, title: str, slug: str, edition: str, chapter_pairs: list[tuple[str, str]]):
    """Build valid uncompressed-mimetype EPUB 3.0 container via Python zipfile."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_path, "w") as zf:
        zf.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        zf.writestr(
            "META-INF/container.xml",
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">\n'
            '  <rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles>\n'
            "</container>\n",
        )
        manifest = ['<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>']
        spine = []
        nav_items = []
        for idx, (ch_title, ch_html) in enumerate(chapter_pairs, 1):
            fname = f"ch{idx:02d}.xhtml"
            xhtml = (
                '<?xml version="1.0" encoding="utf-8"?>\n'
                '<!DOCTYPE html>\n'
                '<html xmlns="http://www.w3.org/1999/xhtml">\n'
                f"<head><title>{html.escape(ch_title)}</title></head>\n"
                f"<body>{ch_html}</body>\n</html>\n"
            )
            zf.writestr(f"OEBPS/{fname}", xhtml)
            manifest.append(f'<item id="ch{idx:02d}" href="{fname}" media-type="application/xhtml+xml"/>')
            spine.append(f'<itemref idref="ch{idx:02d}"/>')
            nav_items.append(f'<li><a href="{fname}">{html.escape(ch_title)}</a></li>')

        nav_xhtml = (
            '<?xml version="1.0" encoding="utf-8"?>\n'
            '<!DOCTYPE html>\n'
            '<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops">\n'
            "<head><title>Contents</title></head>\n"
            f'<body><nav epub:type="toc"><h1>{html.escape(title)} ({edition.title()})</h1><ol>{"".join(nav_items)}</ol></nav></body>\n'
            "</html>\n"
        )
        zf.writestr("OEBPS/nav.xhtml", nav_xhtml)
        opf = (
            '<?xml version="1.0" encoding="utf-8"?>\n'
            '<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid">\n'
            '  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">\n'
            f'    <dc:identifier id="uid">cyber-first-{slug}-{edition}</dc:identifier>\n'
            f"    <dc:title>{html.escape(title)} ({edition.title()} Edition)</dc:title>\n"
            "    <dc:language>en</dc:language>\n"
            "    <dc:creator>Cyber-First Open Curriculum</dc:creator>\n"
            "  </metadata>\n"
            f"  <manifest>{''.join(manifest)}</manifest>\n"
            f"  <spine>{''.join(spine)}</spine>\n"
            "</package>\n"
        )
        zf.writestr("OEBPS/content.opf", opf)


def build_edition(cfg: dict, edition: str):
    for vol in cfg["volumes"]:
        sections = []
        ch_pairs = []
        for ch_rel in vol["chapters"]:
            p = ROOT / ch_rel
            if not p.exists():
                raise FileNotFoundError(f"Missing manuscript chapter: {ch_rel}")
            raw = p.read_text(encoding="utf-8")
            body = md_to_basic_html(raw, edition)
            sections.append(f"<section>\n{body}\n</section><hr>\n")
            ch_pairs.append((p.stem, body))
        title = f"{vol['title']} ({edition.title()} Edition)"
        write_html_book(
            DIST / f"{vol['slug']}-{edition}.html",
            title,
            vol["subtitle"],
            sections,
            ROOT / vol["cover"],
            include_teacher_css=(edition == "teacher"),
        )
        write_epub3(DIST / f"{vol['slug']}-{edition}.epub", vol["title"], vol["slug"], edition, ch_pairs)
        print(f"[build_books] Built {vol['slug']}-{edition}.html + .epub")


def build_workbooks(cfg: dict):
    unit_dirs = {
        d.name[:2]: d
        for d in ROOT.iterdir()
        if d.is_dir() and len(d.name) > 3 and d.name[:2].isdigit() and d.name[2] == "-"
    }
    for vol in cfg["volumes"]:
        sections = []
        for u_num in vol["units"]:
            udir = unit_dirs[u_num]
            for rel_sheet in (
                udir / "handwritten" / "handwritten-worksheet.md",
                udir / "evaluations" / "pre-unit-eval.md",
                udir / "quizzes" / "unit-test-50.md",
            ):
                if rel_sheet.exists():
                    sections.append("<section>\n" + md_to_basic_html(rel_sheet.read_text(encoding="utf-8"), "student") + "\n</section><hr>")
        write_html_book(
            DIST / f"{vol['slug']}-workbook.html",
            f"{vol['title']} — Photocopiable Student Workbook",
            "Zero-Spoiler Printable Edition (Handwritten Worksheets + Pre-Evals + 50-Q Mastery Exams)",
            sections,
            ROOT / vol["cover"],
        )
        print(f"[build_books] Built {vol['slug']}-workbook.html")


def main():
    parser = argparse.ArgumentParser(description="Cyber-First Single-Source Book & EPUB Compiler")
    parser.add_argument("--all", action="store_true", help="Compile all 4 volumes")
    parser.add_argument("--edition", choices=("student", "teacher", "both"), default="both")
    parser.add_argument("--workbooks", action="store_true", help="Compile printable zero-spoiler workbooks")
    args = parser.parse_args()

    cfg = json.loads((ROOT / "books" / "books.config.json").read_text(encoding="utf-8"))
    if args.all or not args.workbooks:
        editions = ("student", "teacher") if args.edition == "both" else (args.edition,)
        for ed in editions:
            build_edition(cfg, ed)
    if args.workbooks:
        build_workbooks(cfg)


if __name__ == "__main__":
    main()
