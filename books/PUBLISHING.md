# Cyber-First Single-Source Book, Workbook & EPUB 3.0 Publishing Guide

**Cyber-First** uses a single-source publishing architecture (`tools/build_books.py`) modeled on `Math-First`:
- **Student Editions (`--edition student`):** Automatically strip every `:::teacher` Socratic coaching and answer-key block so students get clean, spoiler-free textbooks (`HTML` + `EPUB 3.0`).
- **Teacher's Editions (`--edition teacher`):** Retain and style every interleaved `:::teacher` Socratic question ladder, misconception alert, CFU timing cue, and worked answer key.
- **Photocopiable Handwritten Workbooks (`--workbooks`):** Bundle all 4 units' `handwritten/handwritten-worksheet.md` sheets per volume into monochrome, B&W-printable workbooks.

## Build Commands

```bash
python3 tools/build_books.py --preflight
python3 tools/build_books.py --all --edition both
python3 tools/build_books.py --workbooks
```

Outputs are generated cleanly inside `dist/books/` (ignored by Git).
