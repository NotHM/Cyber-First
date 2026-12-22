#!/usr/bin/env python3
"""
Cyber-First — Static GitHub Pages Site Builder (Pure Python 3 Stdlib)

Builds a self-contained, responsive static curriculum website under `--out`
(default: `dist/site`):
  - Compiles 4 Student HTML/EPUB books, 4 Teacher HTML/EPUB books & 4 Workbooks
    via `tools/build_books.py` and copies them into `<out>/books/`.
  - Copies `logo.svg`, `CyberFirstRoadmap.svg`, and `books/covers/*.svg`.
  - Renders Markdown curriculum, portal, documentation & unit pages into clean HTML
    (strictly excluding answer keys & rubrics from student-facing rendered pages).
  - Generates `<out>/index.html` landing page and `<out>/.nojekyll`.

Usage:
  python3 tools/build_pages.py --out dist/site
"""
from __future__ import annotations

import argparse
import html
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parent.parent
REPO_URL = "https://github.com/NotHM/Cyber-First"
REPO_BLOB_BASE = f"{REPO_URL}/blob/main/"

FENCE_BOX_RE = re.compile(r"^:::(teacher|meme|hand-and-proof|bug-hunt|metacognition)\s*$")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
HR_RE = re.compile(r"^\s*(?:---+|\*\*\*+|___+)\s*$")
UL_RE = re.compile(r"^\s*[-*+]\s+(.*)$")
OL_RE = re.compile(r"^\s*\d+[.)]\s+(.*)$")
TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(?:\|\s*:?-{2,}:?\s*)*\|?\s*$")

INLINE_TOKEN_RE = re.compile(
    r"(`[^`]+`)"
    r"|(!\[[^\]]*\]\([^)]+\))"
    r"|(\[[^\]]+\]\([^)]+\))"
    r"|(\*\*[^*]+\*\*)"
    r"|(__[^_]+__)"
    r"|(\*[^*\s][^*]*\*|\*[^*\s]\*)"
    r"|(_[^_\s][^_]*_|_[^_\s]_)"
)

SITE_CSS = """
:root {
  --bg: #f8fafc;
  --surface: #ffffff;
  --surface-alt: #f1f5f9;
  --text: #0f172a;
  --muted: #475569;
  --border: #e2e8f0;
  --accent: #0284c7;
  --accent-dark: #0369a1;
  --accent-soft: #e0f2fe;
  --code-bg: #0f172a;
  --code-fg: #e2e8f0;
  --nav-bg: #0f172a;
  --nav-fg: #f8fafc;
  --teacher-border: #b45309;
  --teacher-bg: #fffbeb;
  --danger-border: #dc2626;
  --danger-bg: #fef2f2;
  --shadow: 0 1px 3px rgba(15, 23, 42, 0.08), 0 1px 2px rgba(15, 23, 42, 0.04);
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  background: var(--bg);
  color: var(--text);
  line-height: 1.65;
}
a { color: var(--accent-dark); text-decoration: none; }
a:hover { text-decoration: underline; }
.topbar {
  background: var(--nav-bg);
  color: var(--nav-fg);
  border-bottom: 3px solid var(--accent);
  position: sticky;
  top: 0;
  z-index: 20;
}
.topbar-inner {
  max-width: 1180px;
  margin: 0 auto;
  padding: 0.7rem 1.25rem;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
}
.brand {
  display: flex;
  align-items: center;
  gap: 0.6rem;
  color: var(--nav-fg);
  font-weight: 700;
  font-size: 1.05rem;
  letter-spacing: -0.01em;
}
.brand:hover { text-decoration: none; opacity: 0.92; }
.nav-links {
  display: flex;
  flex-wrap: wrap;
  gap: 0.9rem;
  font-size: 0.92rem;
}
.nav-links a { color: #cbd5e1; }
.nav-links a:hover { color: #ffffff; text-decoration: none; }
.container {
  max-width: 1180px;
  margin: 0 auto;
  padding: 1.5rem 1.25rem 3.5rem;
}
.doc-container {
  max-width: 960px;
  margin: 0 auto;
  padding: 1.5rem 1.25rem 3.5rem;
}
.breadcrumb {
  font-size: 0.88rem;
  color: var(--muted);
  margin-bottom: 1rem;
  padding: 0.5rem 0.85rem;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 8px;
}
.doc-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 2rem 2.25rem;
  box-shadow: var(--shadow);
  overflow-wrap: break-word;
}
@media (max-width: 640px) {
  .doc-card { padding: 1.25rem 1.1rem; }
}
.hero {
  background: linear-gradient(135deg, #0f172a 0%, #1e293b 60%, #0c4a6e 100%);
  color: #f8fafc;
  border-radius: 16px;
  padding: 2.5rem 2rem;
  text-align: center;
  margin-bottom: 2rem;
  box-shadow: 0 10px 25px rgba(15, 23, 42, 0.14);
}
.hero img {
  max-width: min(360px, 82%);
  height: auto;
  max-height: 160px;
  background: rgba(255, 255, 255, 0.96);
  padding: 0.75rem 1.15rem;
  border-radius: 12px;
  margin-bottom: 1rem;
}
.hero h1 {
  margin: 0.25rem 0 0.75rem;
  font-size: clamp(1.9rem, 3.6vw, 2.75rem);
  color: #ffffff;
  letter-spacing: -0.02em;
}
.hero p {
  max-width: 820px;
  margin: 0 auto 1.35rem;
  color: #e2e8f0;
  font-size: 1.03rem;
}
.hero-actions {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 0.75rem;
}
.btn {
  display: inline-block;
  padding: 0.6rem 1.1rem;
  border-radius: 8px;
  font-weight: 600;
  font-size: 0.95rem;
  transition: transform 0.1s ease, background 0.15s ease;
}
.btn:hover { text-decoration: none; transform: translateY(-1px); }
.btn-primary { background: #38bdf8; color: #0f172a; }
.btn-primary:hover { background: #7dd3fc; }
.btn-secondary { background: rgba(255, 255, 255, 0.14); color: #f8fafc; border: 1px solid rgba(255, 255, 255, 0.3); }
.btn-secondary:hover { background: rgba(255, 255, 255, 0.22); }
.section-title {
  margin: 2.25rem 0 0.9rem;
  font-size: 1.5rem;
  color: var(--text);
  border-bottom: 2px solid var(--border);
  padding-bottom: 0.4rem;
}
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 1rem;
}
.card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 1.2rem 1.25rem;
  box-shadow: var(--shadow);
  display: flex;
  flex-direction: column;
  gap: 0.45rem;
}
.card h3 {
  margin: 0;
  font-size: 1.05rem;
  color: var(--text);
}
.card p {
  margin: 0;
  font-size: 0.92rem;
  color: var(--muted);
}
.card-links {
  margin-top: auto;
  padding-top: 0.55rem;
  display: flex;
  flex-wrap: wrap;
  gap: 0.45rem;
}
.chip {
  display: inline-block;
  padding: 0.22rem 0.58rem;
  font-size: 0.8rem;
  font-weight: 600;
  border-radius: 999px;
  background: var(--surface-alt);
  color: var(--accent-dark);
  border: 1px solid var(--border);
}
.chip:hover {
  background: var(--accent-soft);
  text-decoration: none;
}
.chip-teacher {
  background: var(--teacher-bg);
  color: #92400e;
  border-color: #fde68a;
}
.chip-teacher:hover { background: #fef3c7; }
.roadmap-wrap {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 1rem;
  box-shadow: var(--shadow);
  overflow-x: auto;
}
.roadmap-wrap img {
  display: block;
  max-width: 100%;
  height: auto;
  margin: 0 auto;
}
.vol-header {
  margin: 1.6rem 0 0.75rem;
  padding: 0.55rem 0.9rem;
  background: var(--accent-soft);
  border-left: 4px solid var(--accent);
  border-radius: 6px;
  font-weight: 700;
  color: #0c4a6e;
}
.book-card {
  display: grid;
  grid-template-columns: 92px 1fr;
  gap: 1rem;
  align-items: start;
}
.book-card img {
  width: 92px;
  height: auto;
  border-radius: 6px;
  border: 1px solid var(--border);
  box-shadow: var(--shadow);
}
.table-wrap { overflow-x: auto; margin: 1rem 0; }
table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.93rem;
}
th, td {
  border: 1px solid var(--border);
  padding: 0.55rem 0.7rem;
  text-align: left;
  vertical-align: top;
}
th { background: var(--surface-alt); font-weight: 700; }
tr:nth-child(even) td { background: #fcfdff; }
pre {
  background: var(--code-bg);
  color: var(--code-fg);
  padding: 1rem 1.1rem;
  border-radius: 8px;
  overflow-x: auto;
  font-size: 0.88rem;
  line-height: 1.5;
  position: relative;
}
code {
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 0.89em;
  background: var(--surface-alt);
  padding: 0.12rem 0.34rem;
  border-radius: 4px;
}
pre code {
  background: transparent;
  padding: 0;
  font-size: inherit;
}
.code-lang {
  display: inline-block;
  font-size: 0.72rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: #94a3b8;
  margin-bottom: 0.35rem;
}
blockquote {
  margin: 1rem 0;
  padding: 0.65rem 1rem;
  border-left: 4px solid #94a3b8;
  background: var(--surface-alt);
  color: #334155;
  border-radius: 0 6px 6px 0;
}
hr {
  border: 0;
  border-top: 1px solid var(--border);
  margin: 1.6rem 0;
}
h1, h2, h3, h4 {
  color: var(--text);
  line-height: 1.3;
}
.doc-card h1 { margin-top: 0; font-size: 1.85rem; border-bottom: 2px solid var(--border); padding-bottom: 0.45rem; }
.doc-card h2 { margin-top: 1.75rem; font-size: 1.38rem; }
.doc-card h3 { margin-top: 1.35rem; font-size: 1.12rem; }
.doc-card img { max-width: 100%; height: auto; }
.cf-box {
  border-left: 4px solid var(--accent);
  background: #f0f9ff;
  padding: 0.9rem 1.15rem;
  margin: 1.1rem 0;
  border-radius: 6px;
}
.cf-box h4 {
  margin: 0 0 0.45rem;
  font-size: 0.98rem;
  text-transform: uppercase;
  letter-spacing: 0.03em;
}
.cf-bug-hunt {
  border-left-color: var(--danger-border);
  background: var(--danger-bg);
}
.cf-teacher {
  border-left-color: var(--teacher-border);
  background: var(--teacher-bg);
}
.cf-meme {
  border-left-color: #7c3aed;
  background: #f5f3ff;
}
.cf-metacognition {
  border-left-color: #059669;
  background: #ecfdf5;
}
.footer {
  margin-top: 3rem;
  padding: 1.25rem 0;
  border-top: 1px solid var(--border);
  font-size: 0.88rem;
  color: var(--muted);
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 0.75rem;
}
.teacher-note {
  font-size: 0.85rem;
  color: #92400e;
  background: var(--teacher-bg);
  border: 1px solid #fde68a;
  padding: 0.4rem 0.75rem;
  border-radius: 6px;
  display: inline-block;
  margin-bottom: 0.85rem;
}
"""

UNIT_META = [
    ("01", "vol-01", "Computing Foundations, Data Representation, Hardware & Safety", "ITF+, A+, OSHA/ESD/EPA"),
    ("02", "vol-01", "Operating Systems, Windows/Linux/macOS, Virtualization & Hardening", "ITF+, A+ 1101/1102"),
    ("03", "vol-01", "Shell & Bash Fundamentals: CLI Navigation, Permissions, Pipes & Filters", "Shell-Bash, RH124"),
    ("04", "vol-01", "Bash Scripting, Regular Expressions, Strict Debugging & Security Hygiene", "Shell-Bash, RH134, ITF+"),
    ("05", "vol-02", "Linux Identities, Processes, Services, OpenSSH & Packages", "RHCSA RH124, Shell-Bash"),
    ("06", "vol-02", "Linux Automation, Logging, Storage, SELinux, Firewalld & Containers", "RHCSA RH134, EX200"),
    ("07", "vol-02", "Network Models, Physical Media, Ethernet Switching & ARP/ND", "CCNA ITN, 200-301"),
    ("08", "vol-02", "IPv4 CIDR/VLSM Subnetting, IPv6, ICMP, Transport & App Protocols", "CCNA ITN, 200-301"),
    ("09", "vol-03", "Switched Networks: 802.1Q VLANs, Inter-VLAN Routing, STP & EtherChannel", "CCNA SRWE"),
    ("10", "vol-03", "Dynamic Addressing (DHCP/SLAAC), FHRP, LAN Hardening & Wireless (WLAN)", "CCNA SRWE, WPA3"),
    ("11", "vol-03", "Routing Architecture, Static/Default Routes & Single-Area OSPFv2", "CCNA SRWE/ENSA"),
    ("12", "vol-03", "Perimeter Security: DMZ, IPv4 ACLs, NAT/PAT, VPN/IPsec, QoS & REST Automation", "CCNA ENSA"),
    ("13", "vol-04", "Security Architecture, OSINT, IAM, Zero Trust & Cryptography/PKI", "Security+, Roadmap-Cyber"),
    ("14", "vol-04", "Defense in Depth, OWASP, Cloud Security, SIEM/SOAR & Digital Forensics", "Security+, DFIR, ATT&CK"),
    ("15", "vol-04", "Ethical Hacking, Penetration Testing, CVSS & Exploitation Countermeasures", "EC-Council EHE, NICE KSAs"),
    ("16", "vol-04", "Risk Governance (NIST/ISO), Compliance, Security Automation & Capstone", "Security+, CTFs, Demo Day"),
]

# Answer keys and rubrics are intentionally excluded from rendered student pages.
EXCLUDED_FILENAMES = {
    "unit-test-50-answer-key.md",
    "eval-answer-key.md",
    "project-rubric.md",
}


def slugify(text: str) -> str:
    plain = re.sub(r"`([^`]+)`", r"\1", text)
    plain = re.sub(r"<[^>]+>", "", plain)
    plain = plain.lower().strip()
    plain = re.sub(r"[^a-z0-9\s-]", "", plain)
    plain = re.sub(r"\s+", "-", plain)
    return plain.strip("-") or "section"


def collect_markdown_pages() -> list[Path]:
    pages: set[Path] = set()

    for top in ("roadmap.md", "STANDARDS.md"):
        p = ROOT / top
        if p.is_file():
            pages.add(p)

    for folder in ("students", "teachers", "certifications", "audiobooks"):
        d = ROOT / folder
        if d.is_dir():
            for p in d.glob("*.md"):
                pages.add(p)

    pub = ROOT / "books" / "PUBLISHING.md"
    if pub.is_file():
        pages.add(pub)

    doc_dir = ROOT / "0-documentation"
    if doc_dir.is_dir():
        for p in doc_dir.rglob("*.md"):
            pages.add(p)

    sf_dir = ROOT / "0-student_files"
    if sf_dir.is_dir():
        for p in sf_dir.glob("*.md"):
            pages.add(p)

    for unit_dir in sorted(ROOT.glob("[0-1][0-9]-*")):
        if not unit_dir.is_dir():
            continue
        for rel in (
            "readme.md",
            "unit-guide.md",
            "setup-guide.md",
            "handwritten/handwritten-worksheet.md",
            "flashcards/unit-flashcards.md",
            "projects/unit-project.md",
            "quizzes/unit-test-50.md",
        ):
            p = unit_dir / rel
            if p.is_file():
                pages.add(p)
        for p in (unit_dir / "audiobook").glob("unit-*-audiobook-script.md"):
            if p.is_file():
                pages.add(p)

    return sorted(p for p in pages if p.name not in EXCLUDED_FILENAMES)


def rel_url(from_html_rel: str, to_rel: str) -> str:
    from_dir = posixpath.dirname(from_html_rel) or "."
    return posixpath.relpath(to_rel, from_dir)


def rewrite_link_target(target: str, current_md_rel: str, rendered_set: set[str], copied_assets: set[str]) -> str:
    raw = target.strip()
    if not raw or raw.startswith("#"):
        return raw
    parts = urlsplit(raw)
    if parts.scheme in ("http", "https", "mailto", "tel", "data"):
        return raw

    decoded_path = unquote(parts.path)
    if not decoded_path:
        return raw

    current_dir = posixpath.dirname(current_md_rel)
    if decoded_path.startswith("/"):
        repo_rel = posixpath.normpath(decoded_path.lstrip("/"))
    else:
        repo_rel = posixpath.normpath(posixpath.join(current_dir, decoded_path))

    if repo_rel.startswith(".."):
        return raw

    current_html_rel = str(Path(current_md_rel).with_suffix(".html").as_posix())

    # README.md points to the site index
    if repo_rel == "README.md":
        return urlunsplit(("", "", rel_url(current_html_rel, "index.html"), parts.query, parts.fragment))

    if repo_rel in rendered_set:
        html_rel = str(Path(repo_rel).with_suffix(".html").as_posix())
        return urlunsplit(("", "", rel_url(current_html_rel, html_rel), parts.query, parts.fragment))

    if repo_rel in copied_assets:
        return urlunsplit(("", "", rel_url(current_html_rel, repo_rel), parts.query, parts.fragment))

    # Map books/PUBLISHING.md or dist/books links cleanly if referenced
    if repo_rel.startswith("dist/books/"):
        site_rel = "books/" + repo_rel[len("dist/books/"):]
        if site_rel in copied_assets:
            return urlunsplit(("", "", rel_url(current_html_rel, site_rel), parts.query, parts.fragment))

    # Fallback to GitHub blob/tree link for unrendered files (.py, .sh, .csv, .pdf, answer keys, dirs)
    full_path = ROOT / repo_rel
    if full_path.is_dir():
        return urlunsplit(("https", "github.com", f"/NotHM/Cyber-First/tree/main/{repo_rel}", parts.query, parts.fragment))
    return urlunsplit(("https", "github.com", f"/NotHM/Cyber-First/blob/main/{repo_rel}", parts.query, parts.fragment))


def render_inline(text: str, current_md_rel: str, rendered_set: set[str], copied_assets: set[str]) -> str:
    out: list[str] = []
    pos = 0
    for m in INLINE_TOKEN_RE.finditer(text):
        if m.start() > pos:
            out.append(html.escape(text[pos:m.start()]))
        tok = m.group(0)
        if tok.startswith("`") and tok.endswith("`"):
            out.append(f"<code>{html.escape(tok[1:-1])}</code>")
        elif tok.startswith("!["):
            im = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", tok)
            if im:
                alt, src = im.group(1), im.group(2).strip().split()[0]
                rewritten = rewrite_link_target(src, current_md_rel, rendered_set, copied_assets)
                out.append(f'<img src="{html.escape(rewritten, quote=True)}" alt="{html.escape(alt, quote=True)}">')
            else:
                out.append(html.escape(tok))
        elif tok.startswith("["):
            lm = re.match(r"^\[([^\]]+)\]\(([^)]+)\)$", tok)
            if lm:
                label, href = lm.group(1), lm.group(2).strip().split()[0]
                rewritten = rewrite_link_target(href, current_md_rel, rendered_set, copied_assets)
                label_html = render_inline(label, current_md_rel, rendered_set, copied_assets)
                out.append(f'<a href="{html.escape(rewritten, quote=True)}">{label_html}</a>')
            else:
                out.append(html.escape(tok))
        elif (tok.startswith("**") and tok.endswith("**")) or (tok.startswith("__") and tok.endswith("__")):
            inner = render_inline(tok[2:-2], current_md_rel, rendered_set, copied_assets)
            out.append(f"<strong>{inner}</strong>")
        elif (tok.startswith("*") and tok.endswith("*")) or (tok.startswith("_") and tok.endswith("_")):
            inner = render_inline(tok[1:-1], current_md_rel, rendered_set, copied_assets)
            out.append(f"<em>{inner}</em>")
        else:
            out.append(html.escape(tok))
        pos = m.end()
    if pos < len(text):
        out.append(html.escape(text[pos:]))
    return "".join(out)


def split_table_row(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [cell.strip() for cell in s.split("|")]


def render_markdown(md_text: str, current_md_rel: str, rendered_set: set[str], copied_assets: set[str]) -> tuple[str, str]:
    """Return (html_body, first_h1_title)."""
    lines = md_text.splitlines()
    out: list[str] = []
    i = 0
    n = len(lines)
    first_title = ""

    def render_blocks(block_lines: list[str]) -> str:
        return render_markdown("\n".join(block_lines), current_md_rel, rendered_set, copied_assets)[0]

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Fenced code block
        if stripped.startswith("```"):
            lang = stripped[3:].strip()
            code_lines: list[str] = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1  # consume closing fence
            lang_badge = f'<div class="code-lang">{html.escape(lang)}</div>' if lang else ""
            out.append(f"<pre>{lang_badge}<code>{html.escape(chr(10).join(code_lines))}</code></pre>")
            continue

        # Custom ::: callout container
        fm = FENCE_BOX_RE.match(stripped)
        if fm:
            box_kind = fm.group(1)
            box_lines: list[str] = []
            i += 1
            while i < n and lines[i].strip() != ":::":
                box_lines.append(lines[i])
                i += 1
            i += 1  # consume :::
            label = box_kind.replace("-", " ").title()
            inner_html = render_blocks(box_lines)
            out.append(f'<div class="cf-box cf-{box_kind}"><h4>{html.escape(label)}</h4>\n{inner_html}\n</div>')
            continue

        # Heading
        hm = HEADING_RE.match(line)
        if hm:
            level = len(hm.group(1))
            raw_heading = hm.group(2).strip()
            if level == 1 and not first_title:
                first_title = re.sub(r"`([^`]+)`", r"\1", raw_heading)
            hid = slugify(raw_heading)
            inner = render_inline(raw_heading, current_md_rel, rendered_set, copied_assets)
            out.append(f'<h{level} id="{hid}">{inner}</h{level}>')
            i += 1
            continue

        # Horizontal rule
        if HR_RE.match(line):
            out.append("<hr>")
            i += 1
            continue

        # Table (header row + separator row)
        if "|" in line and i + 1 < n and TABLE_SEP_RE.match(lines[i + 1]):
            headers = split_table_row(line)
            i += 2
            rows: list[list[str]] = []
            while i < n and lines[i].strip() and "|" in lines[i]:
                rows.append(split_table_row(lines[i]))
                i += 1
            thead = "".join(f"<th>{render_inline(h, current_md_rel, rendered_set, copied_assets)}</th>" for h in headers)
            tbody_rows = []
            for r in rows:
                cells = r + [""] * max(0, len(headers) - len(r))
                tds = "".join(
                    f"<td>{render_inline(c, current_md_rel, rendered_set, copied_assets)}</td>"
                    for c in cells[: len(headers)]
                )
                tbody_rows.append(f"<tr>{tds}</tr>")
            out.append(
                f'<div class="table-wrap"><table><thead><tr>{thead}</tr></thead>'
                f'<tbody>{"".join(tbody_rows)}</tbody></table></div>'
            )
            continue

        # Blockquote
        if stripped.startswith(">"):
            bq_lines: list[str] = []
            while i < n and lines[i].strip().startswith(">"):
                bq_lines.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            out.append(f"<blockquote>{render_blocks(bq_lines)}</blockquote>")
            continue

        # Unordered list
        if UL_RE.match(line):
            items: list[str] = []
            while i < n:
                um = UL_RE.match(lines[i])
                if not um:
                    break
                items.append(f"<li>{render_inline(um.group(1), current_md_rel, rendered_set, copied_assets)}</li>")
                i += 1
            out.append(f'<ul>{"".join(items)}</ul>')
            continue

        # Ordered list
        if OL_RE.match(line):
            items = []
            while i < n:
                om = OL_RE.match(lines[i])
                if not om:
                    break
                items.append(f"<li>{render_inline(om.group(1), current_md_rel, rendered_set, copied_assets)}</li>")
                i += 1
            out.append(f'<ol>{"".join(items)}</ol>')
            continue

        # Paragraph
        para_lines: list[str] = []
        while i < n:
            cur = lines[i]
            cs = cur.strip()
            if (
                not cs
                or cs.startswith("```")
                or FENCE_BOX_RE.match(cs)
                or HEADING_RE.match(cur)
                or HR_RE.match(cur)
                or cs.startswith(">")
                or UL_RE.match(cur)
                or OL_RE.match(cur)
                or ("|" in cur and i + 1 < n and TABLE_SEP_RE.match(lines[i + 1]))
            ):
                break
            para_lines.append(cs)
            i += 1
        para_text = " ".join(para_lines)
        out.append(f"<p>{render_inline(para_text, current_md_rel, rendered_set, copied_assets)}</p>")

    return "\n".join(out), first_title


def page_shell(title: str, body_html: str, current_html_rel: str, is_home: bool = False) -> str:
    home_href = rel_url(current_html_rel, "index.html")
    students_href = rel_url(current_html_rel, "students/README.html")
    teachers_href = rel_url(current_html_rel, "teachers/README.html")
    roadmap_href = rel_url(current_html_rel, "roadmap.html")
    certs_href = rel_url(current_html_rel, "certifications/README.html")
    books_href = rel_url(current_html_rel, "books/PUBLISHING.html")
    logo_href = rel_url(current_html_rel, "logo.svg")

    if is_home:
        main_html = f'<main class="container">{body_html}</main>'
    else:
        crumbs = ['<a href="' + html.escape(home_href, quote=True) + '">Home</a>']
        parts = current_html_rel.split("/")
        for idx, part in enumerate(parts):
            label = part[:-5] if part.endswith(".html") else part
            if idx == len(parts) - 1:
                crumbs.append(html.escape(label))
            else:
                crumbs.append(html.escape(part))
        gh_md_rel = current_html_rel[:-5] + ".md" if current_html_rel.endswith(".html") else current_html_rel
        gh_link = f"{REPO_BLOB_BASE}{gh_md_rel}"
        breadcrumb = (
            '<div class="breadcrumb">'
            + " / ".join(crumbs)
            + f' · <a href="{html.escape(gh_link, quote=True)}">View source on GitHub</a></div>'
        )
        main_html = f'<main class="doc-container">{breadcrumb}<article class="doc-card">{body_html}</article></main>'

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} — Cyber-First</title>
<link rel="icon" type="image/svg+xml" href="{html.escape(logo_href, quote=True)}">
<style>{SITE_CSS}</style>
</head>
<body>
<header class="topbar">
  <div class="topbar-inner">
    <a class="brand" href="{html.escape(home_href, quote=True)}">Cyber-First</a>
    <nav class="nav-links">
      <a href="{html.escape(home_href, quote=True)}">Home</a>
      <a href="{html.escape(students_href, quote=True)}">Students</a>
      <a href="{html.escape(teachers_href, quote=True)}">Teachers</a>
      <a href="{html.escape(books_href, quote=True)}">Books</a>
      <a href="{html.escape(certs_href, quote=True)}">Certifications</a>
      <a href="{html.escape(roadmap_href, quote=True)}">Roadmap</a>
      <a href="{REPO_URL}">GitHub</a>
    </nav>
  </div>
</header>
{main_html}
<div class="container" style="padding-top:0;padding-bottom:1.5rem;">
  <footer class="footer">
    <span>Cyber-First Open-Source Curriculum (MIT License)</span>
    <span><a href="{REPO_URL}">github.com/NotHM/Cyber-First</a></span>
  </footer>
</div>
</body>
</html>
"""


def build_index_html(unit_dirs: dict[str, str], books_config: dict) -> str:
    portals = [
        (
            "Students (100% Free)",
            "Day-1 setup, terminal guide, study &amp; lab toolkit, 8-cert career routes, and Bash/Python syntax handbook.",
            [
                ("Student Hub", "students/README.html"),
                ("Day-1 Setup", "students/setup-and-orientation.html"),
                ("Syntax Handbook", "0-student_files/SYNTAX_AND_RUN_HANDBOOK.html"),
            ],
        ),
        (
            "Teachers &amp; Facilitators",
            "15-minute Sunday prep quickstart, Socratic &amp; bug-hunt playbook, and safe offline lab facilitation rules.",
            [
                ("Teacher Hub", "teachers/README.html"),
                ("Quickstart", "teachers/first-year-teacher-quickstart.html"),
                ("Safe Labs", "teachers/safe-lab-facilitation.html"),
            ],
        ),
        (
            "4-Volume Books &amp; EPUBs",
            "Single-source Student Editions (zero spoilers), Socratic Teacher's Editions, EPUB 3.0s, and photocopiable workbooks.",
            [
                ("Jump to Books", "#books"),
                ("Publishing Guide", "books/PUBLISHING.html"),
            ],
        ),
        (
            "Certifications &amp; Drills",
            "Self-paced roadmaps and CLI drill engine covering CompTIA ITF+, A+, Security+, RHCSA, CCNA, EHE, and Shell/Bash.",
            [
                ("Cert Hub", "certifications/README.html"),
                ("Career Routes", "students/certification-routes.html"),
            ],
        ),
        (
            "Roadmap &amp; Standards",
            "2-year High School CTE IT Security &amp; Community College Dual-Enrollment scope, sequence, and QA standards.",
            [
                ("Roadmap", "roadmap.html"),
                ("Scope &amp; Sequence", "0-documentation/cte-scope-and-sequence.html"),
                ("Standards", "STANDARDS.html"),
            ],
        ),
        (
            "Course Verification Audit",
            "Objective 5-pillar verification against Scope &amp; Sequence, Cyber Security, and Shell/Bash roadmaps.",
            [
                ("Audit Overview", "0-documentation/course-verification/README.html"),
                ("Safety Charter", "0-documentation/lab-safety-and-ethics-charter.html"),
            ],
        ),
    ]

    portal_cards = []
    for title, desc, links in portals:
        chips = "".join(f'<a class="chip" href="{href}">{label}</a>' for label, href in links)
        portal_cards.append(
            f'<div class="card"><h3>{title}</h3><p>{desc}</p><div class="card-links">{chips}</div></div>'
        )

    volumes_by_slug = {v["slug"]: v for v in books_config.get("volumes", [])}

    unit_sections = []
    for vol_slug in ("vol-01", "vol-02", "vol-03", "vol-04"):
        vol = volumes_by_slug.get(vol_slug, {})
        vol_title = html.escape(vol.get("title", vol_slug))
        vol_sub = html.escape(vol.get("subtitle", ""))
        unit_sections.append(f'<div class="vol-header">{vol_title} — <span style="font-weight:400;">{vol_sub}</span></div>')
        cards = []
        for num, vslug, utitle, utags in UNIT_META:
            if vslug != vol_slug or num not in unit_dirs:
                continue
            udir = unit_dirs[num]
            u_links = [
                ("Chapter", f"{udir}/readme.html"),
                ("Unit Guide", f"{udir}/unit-guide.html"),
                ("Setup", f"{udir}/setup-guide.html"),
                ("Paper Sheet", f"{udir}/handwritten/handwritten-worksheet.html"),
                ("Flashcards", f"{udir}/flashcards/unit-flashcards.html"),
                ("50-Q Exam", f"{udir}/quizzes/unit-test-50.html"),
                ("Project", f"{udir}/projects/unit-project.html"),
                ("Audio Script", f"{udir}/audiobook/unit-{num}-audiobook-script.html"),
            ]
            chips = "".join(f'<a class="chip" href="{href}">{label}</a>' for label, href in u_links)
            cards.append(
                f'<div class="card">'
                f'<h3>Unit {num} — {html.escape(utitle)}</h3>'
                f'<p><code>{html.escape(utags)}</code></p>'
                f'<div class="card-links">{chips}</div>'
                f'</div>'
            )
        unit_sections.append(f'<div class="grid">{"".join(cards)}</div>')

    book_cards = []
    for vol in books_config.get("volumes", []):
        slug = vol["slug"]
        cover_rel = vol.get("cover", f"books/covers/vol-{vol['volume']}-cover.svg")
        title = html.escape(vol["title"])
        subtitle = html.escape(vol.get("subtitle", ""))
        book_cards.append(
            f'<div class="card book-card">'
            f'<img src="{html.escape(cover_rel, quote=True)}" alt="{title} cover">'
            f'<div>'
            f'<h3>{title}</h3>'
            f'<p>{subtitle}</p>'
            f'<div class="card-links">'
            f'<a class="chip" href="books/{slug}-student.html">Student HTML</a>'
            f'<a class="chip" href="books/{slug}-student.epub">Student EPUB</a>'
            f'<a class="chip" href="books/{slug}-workbook.html">Workbook HTML</a>'
            f'<a class="chip chip-teacher" href="books/{slug}-teacher.html">Teacher Edition HTML</a>'
            f'<a class="chip chip-teacher" href="books/{slug}-teacher.epub">Teacher EPUB</a>'
            f'</div>'
            f'</div>'
            f'</div>'
        )

    body = f"""
<section class="hero">
  <img src="logo.svg" alt="Cyber-First Logo">
  <h1>Cyber-First</h1>
  <p>
    An open-source <strong>2-Year High School CTE IT Security &amp; Community College Dual-Enrollment</strong>
    curriculum uniting Shell/Bash automation, CompTIA ITF+/A+/Security+, Red Hat RHCSA, Cisco CCNA,
    and EC-Council Ethical Hacking Essentials — paper-first, offline-deterministic, and zero-spoiler.
  </p>
  <div class="hero-actions">
    <a class="btn btn-primary" href="#units">Explore 16 Units</a>
    <a class="btn btn-secondary" href="#books">Read 4-Volume Books</a>
    <a class="btn btn-secondary" href="students/README.html">Student Hub</a>
    <a class="btn btn-secondary" href="{REPO_URL}">View on GitHub</a>
  </div>
</section>

<h2 class="section-title" id="portals">Quick Portals</h2>
<div class="grid">{"".join(portal_cards)}</div>

<h2 class="section-title" id="roadmap">2-Year 16-Unit Progression Roadmap</h2>
<div class="roadmap-wrap">
  <img src="CyberFirstRoadmap.svg" alt="Cyber-First 2-Year 16-Unit Progression Roadmap">
</div>

<h2 class="section-title" id="units">Curriculum Units (01–16 · 80 Lessons)</h2>
{"".join(unit_sections)}

<h2 class="section-title" id="books">4-Volume Single-Source Books, EPUB 3.0s &amp; Workbooks</h2>
<div class="teacher-note">Teacher's Editions include interleaved Socratic coaching blocks and worked keys; Student Editions strip all <code>:::teacher</code> blocks automatically.</div>
<div class="grid">{"".join(book_cards)}</div>
"""
    return page_shell("Open-Source Cybersecurity Curriculum", body, "index.html", is_home=True)


def build_site(out_dir: Path) -> None:
    print(f"[build_pages] Compiling books & workbooks via tools/build_books.py ...")
    subprocess.run([sys.executable, str(ROOT / "tools" / "build_books.py"), "--all", "--edition", "both"], cwd=ROOT, check=True)
    subprocess.run([sys.executable, str(ROOT / "tools" / "build_books.py"), "--workbooks"], cwd=ROOT, check=True)

    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    copied_assets: set[str] = set()

    # Copy compiled books into <out>/books/
    dist_books = ROOT / "dist" / "books"
    site_books = out_dir / "books"
    site_books.mkdir(parents=True, exist_ok=True)
    for item in sorted(dist_books.iterdir()):
        if item.is_file():
            shutil.copy2(item, site_books / item.name)
            copied_assets.add(f"books/{item.name}")

    # Copy root SVGs
    for svg_name in ("logo.svg", "CyberFirstRoadmap.svg"):
        src = ROOT / svg_name
        if src.is_file():
            shutil.copy2(src, out_dir / svg_name)
            copied_assets.add(svg_name)

    # Copy covers preserving books/covers/ path
    covers_src = ROOT / "books" / "covers"
    covers_dst = out_dir / "books" / "covers"
    if covers_src.is_dir():
        covers_dst.mkdir(parents=True, exist_ok=True)
        for item in sorted(covers_src.glob("*.svg")):
            shutil.copy2(item, covers_dst / item.name)
            copied_assets.add(f"books/covers/{item.name}")

    # Collect & render Markdown pages
    md_pages = collect_markdown_pages()
    rendered_set = {p.relative_to(ROOT).as_posix() for p in md_pages}

    for p in md_pages:
        md_rel = p.relative_to(ROOT).as_posix()
        html_rel = str(Path(md_rel).with_suffix(".html").as_posix())
        md_text = p.read_text(encoding="utf-8")
        body_html, h1_title = render_markdown(md_text, md_rel, rendered_set, copied_assets)
        page_title = h1_title or p.stem.replace("-", " ").title()
        full_html = page_shell(page_title, body_html, html_rel, is_home=False)
        dest = out_dir / html_rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(full_html, encoding="utf-8")

    # Build unit dir lookup
    unit_dirs: dict[str, str] = {}
    for d in sorted(ROOT.glob("[0-1][0-9]-*")):
        if d.is_dir():
            unit_dirs[d.name[:2]] = d.name

    books_config = json.loads((ROOT / "books" / "books.config.json").read_text(encoding="utf-8"))
    index_html = build_index_html(unit_dirs, books_config)
    (out_dir / "index.html").write_text(index_html, encoding="utf-8")
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")

    print(
        f"[build_pages] Built static site at {out_dir}: "
        f"{len(md_pages)} Markdown pages, {len(copied_assets)} assets/books, index.html, .nojekyll"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Build Cyber-First GitHub Pages static site")
    parser.add_argument("--out", default="dist/site", help="Output directory (default: dist/site)")
    args = parser.parse_args()
    out_dir = Path(args.out)
    if not out_dir.is_absolute():
        out_dir = ROOT / out_dir
    build_site(out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
