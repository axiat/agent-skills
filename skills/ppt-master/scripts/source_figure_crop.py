#!/usr/bin/env python3
"""
PPT Master - Source Figure Crop

Crop an original figure or table out of a source PDF so the slide can place the
original instead of a redrawn copy (SKILL.md §Source-Figure Priority).

The region is located from the caption line: for a figure, the vector drawings
and embedded images next to the caption plus the text labels inside them; for a
table, the detected table or its booktabs rules and rows. Vector figures that
`pdf_to_md.py` cannot extract are rendered here at full quality. The script
prints the chosen page and clip in PDF points (and the other candidates when the
caption text matched several places); view the crop and, if the edges are wrong,
rerun with --page and/or --clip.

Usage:
    python3 scripts/source_figure_crop.py <file.pdf> --caption "Figure 3" -o <project>/images/fig3.png
    python3 scripts/source_figure_crop.py <file.pdf> --caption "Table 2" -o <project>/images/tab2.png
    python3 scripts/source_figure_crop.py <file.pdf> --page 5 --clip 72,90,540,380 -o <project>/images/fig3.png

Options:
    --caption TEXT      caption label as printed, e.g. "Figure 3", "Fig. 3", "TABLE II", "图 2.1", "表 3.1"
    --page N            1-based page; default searches the whole document
    --kind figure|table default: table when the caption starts with Table/Tab./表, else figure
    --caption-above     the caption sits above its figure (or below its table) in this layout
    --clip x0,y0,x1,y1  explicit region in PDF points (skips detection; requires --page)
    --pad P             padding in points around the detected region (default 4)
    --dpi D             render resolution (default 300)

Dependencies:
    PyMuPDF (listed in requirements.txt)
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter

try:
    import pymupdf as fitz  # PyMuPDF >= 1.24.3; the legacy `fitz` name is deprecated
except ImportError:  # pragma: no cover
    try:
        import fitz  # older PyMuPDF
    except ImportError:
        sys.exit("PyMuPDF is required: pip install PyMuPDF")

GAP = 24.0       # max vertical gap (pt) between pieces (graphics or label text) of one figure
NEAR = 72.0      # max gap (pt) between the caption and the nearest piece of its figure or table
ROW_GAP = 16.0   # max gap (pt) between consecutive table rows
RULE_GAP = 9.0   # a larger gap right after a full-width rule means the table ended


def norm(s: str) -> str:
    return re.sub(r"\s+", "", s)


def text_lines(page):
    for block in page.get_text("dict")["blocks"]:
        for i, line in enumerate(block.get("lines", [])):
            yield i, "".join(s["text"] for s in line["spans"]), fitz.Rect(line["bbox"]), fitz.Rect(block["bbox"])


def heading_lines(page, left: float):
    """Rects of section-heading lines: numbered (HEADING_RE), a bare section number, set clearly larger than
    the page's body text, or bold at body size and starting at the column's left edge (centred bold panel
    titles inside a figure stay labels). A line continuing a heading on the same baseline is a heading too."""
    sizes, lines = Counter(), []
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            spans = [s for s in line["spans"] if s["text"].strip()]
            for s in spans:
                sizes[round(s["size"], 1)] += len(s["text"].strip())
            if spans:
                bold = all((s["flags"] & 16) or "bold" in s["font"].lower() for s in spans)
                lines.append(("".join(s["text"] for s in spans), max(s["size"] for s in spans), bold,
                              fitz.Rect(line["bbox"])))
    body = sizes.most_common(1)[0][0] if sizes else 0
    heads = set()
    for t, size, bold, r in lines:
        if (HEADING_RE.match(t) or (body and size >= body * 1.15)
                or (body and size >= body - 0.2 and re.fullmatch(r"\s*\d+(\.\d+)*\s*", t))
                or (body and size >= body - 0.2 and bold and abs(r.x0 - left) < 3)):
            heads.add(tuple(r))
    for t, size, bold, r in lines:
        cy = (r.y0 + r.y1) / 2
        if any(h[1] <= cy <= h[3] and 0 <= r.x0 - h[2] <= 40 for h in list(heads)):
            heads.add(tuple(r))
    return heads


def caption_hits(page, caption: str):
    """Lines that start with the caption label, ranked: opening a text block with the label alone or
    followed by caption punctuation (rank 0), opening a block otherwise (rank 1), mid-block with caption
    punctuation (rank 2), anything else (rank 3). A body sentence such as "Figure 3 shows ..." or
    "图 3.1 与表 3.1 对比……" never gets rank 0."""
    # "Figure 1" matches "Figure 1: ...", "Figure 1 Two ...", "Figure1." but not "Figure 12" or "Figure 1a"
    pat = re.compile(r"\s*" + r"\s*".join(re.escape(tok) for tok in caption.split()) + r"(?![0-9A-Za-z])")
    hits = []
    for i, text, line, block in text_lines(page):
        m = pat.match(text)
        if not m:
            continue
        rest = norm(text[m.end():])
        label_only = rest == "" or rest[0] in ":：.．|｜-—"
        rank = (0 if label_only else 1) if i == 0 else (2 if label_only else 3)
        hits.append((rank, line, block))
    return hits


def overlaps_x(a, b) -> bool:
    # tolerance keeps zero-width vertical lines (axes, arrows) that sit inside b
    return min(a.x1, b.x1) - max(a.x0, b.x0) > -0.5


def union(a, b):
    # fitz.Rect's | ignores zero-height/zero-width rects (rules, axis lines), so take the hull by hand
    return fitz.Rect(min(a.x0, b.x0), min(a.y0, b.y0), max(a.x1, b.x1), max(a.y1, b.y1))


CAPTION_RE = re.compile(r"\s*(Figure|Fig\.|FIGURE|FIG\.|Table|TABLE|Tab\.|图|表)\s*[0-9IVX]")
# the tail of a body paragraph, not a figure label ("Instr." or "Vis. Enc." stay labels)
SENTENCE_END = re.compile(r"([。！？；]|[a-z]{4,}[.!?])\s*$")
# a section heading just above a figure ("4.2 Simulation results", "2.3 超长输入……", "4 Experiments")
HEADING_RE = re.compile(r"\s*(\d+(\.\d+)+\s*[A-Za-z\u4e00-\u9fff]|\d+\s+[A-Z][a-z]{3,}|第.{1,3}[章节])")


def figure_region(page, cap, block, caption_above: bool):
    pw, ph = page.rect.width, page.rect.height
    boxes = [fitz.Rect(d["rect"]) for d in page.get_drawings()]
    boxes += [fitz.Rect(i["bbox"]) for i in page.get_image_info()]
    # drop page-wide decorations (background fills, header/footer rules); keep zero-height axis lines,
    # which PyMuPDF reports as "empty" rects
    boxes = [b for b in boxes if b.width < pw * 0.97 and b.height < ph * 0.95 and (b.width > 0.5 or b.height > 0.5)]
    # drop off-page clip remnants and anything in the running header/footer margins
    top, bottom = ph * 0.06, ph * 0.94
    boxes = [b for b in boxes if b.y0 >= top and b.y1 <= bottom and b.x0 >= -1 and b.x1 <= pw + 1]
    boxes = [b for b in boxes if overlaps_x(b, block)]
    if caption_above:
        cand = sorted((b for b in boxes if b.y0 >= cap.y1 - 2), key=lambda b: b.y0)
    else:
        cand = sorted((b for b in boxes if b.y1 <= cap.y0 + 2), key=lambda b: -b.y1)
    if not cand:
        return None
    region = fitz.Rect(cand[0])
    if (cand[0].y0 - cap.y1 if caption_above else cap.y0 - cand[0].y1) > NEAR:
        return None
    # short label blocks (sub-captions, node text) also bridge rows of sub-figures; body paragraphs do not
    nlines = {}
    for _, _, _, blk in text_lines(page):
        nlines[tuple(blk)] = nlines.get(tuple(blk), 0) + 1
    heads = heading_lines(page, block.x0)
    bridge = [r for _, t, r, blk in text_lines(page)
              if nlines[tuple(blk)] <= 3 and blk.width < pw * 0.5 and overlaps_x(r, block)
              and top <= r.y0 and r.y1 <= bottom and not SENTENCE_END.search(t) and tuple(r) not in heads
              and not CAPTION_RE.match(t) and not r.intersects(cap)]
    if caption_above:
        cand = sorted(cand + [r for r in bridge if r.y0 >= cap.y1 - 2], key=lambda b: b.y0)
    else:
        cand = sorted(cand + [r for r in bridge if r.y1 <= cap.y0 + 2], key=lambda b: -b.y1)
    # another float's caption between two pieces separates two figures
    other_caps = [r for _, t, r, _ in text_lines(page) if CAPTION_RE.match(t) and not r.intersects(cap)]
    for b in cand:
        gap = b.y0 - region.y1 if caption_above else region.y0 - b.y1
        if gap > GAP:
            continue
        lo, hi = (region.y1, b.y0) if caption_above else (b.y1, region.y0)
        if any(r.y0 >= lo - 1 and r.y1 <= hi + 1 and overlaps_x(r, block) for r in other_caps):
            break
        region = union(region, b)
    # text labels (axis ticks and titles, legends, node text, sub-captions) inside the caption's column:
    # lines between the graphics and the caption or overlapping the graphics, plus lines just beyond the
    # far edge of the graphics that stay within the graphics' width (legend, y-axis title)
    col = block + (-30, 0, 30, 0)
    labels = []
    for _, t, r, _ in text_lines(page):
        if r.intersects(cap) or r.x0 < col.x0 or r.x1 > col.x1 or CAPTION_RE.match(t):
            continue
        if r.y0 < top or r.y1 > bottom:
            continue
        if caption_above:
            inside = r.y0 >= cap.y1 - 1 and r.y0 < region.y1
            beyond = 0 <= r.y0 - region.y1 <= 14
        else:
            inside = r.y1 > region.y0 and r.y1 <= cap.y0 + 1
            beyond = 0 <= region.y0 - r.y1 <= 14
        if inside or (beyond and r.x0 >= region.x0 - 5 and r.x1 <= region.x1 + 5 and not SENTENCE_END.search(t)
                      and tuple(r) not in heads):
            labels.append(r)
    for r in labels:
        region = union(region, r)
    return region


def table_region(page, cap, block, caption_above: bool):
    """caption_above=False: the usual layout, caption above the table, so the table lies below it."""
    below = not caption_above
    ruled = rule_table_region(page, cap, block, below)
    if ruled is not None:
        return ruled
    try:  # grid tables without a recognizable rule sequence
        tables = page.find_tables().tables
    except Exception:  # older PyMuPDF
        tables = []
    best, best_gap = None, None
    for t in tables:
        r = fitz.Rect(t.bbox)
        if not overlaps_x(r, block):
            continue
        gap = (r.y0 - cap.y1) if below else (cap.y0 - r.y1)
        if -2 <= gap <= NEAR and (best_gap is None or gap < best_gap):
            best, best_gap = r, gap
    return best


def rule_table_region(page, cap, block, below: bool):
    """Booktabs-style tables drawn with horizontal rules only. Start at the rule nearest the caption,
    walk rows and rules away from it, stop at a row-sized gap (or a gap right after a full-width rule),
    and end at the last full-width rule reached."""
    thick = {}
    rules = []
    for d in page.get_drawings():
        r = fitz.Rect(d["rect"])
        if r.height < 2 and r.width > 20 and overlaps_x(r, block):
            rules.append(r)
            thick[tuple(r)] = d.get("width") or r.height
    lines = [r for _, _, r, _ in text_lines(page) if not r.intersects(cap)]
    sgn = 1 if below else -1
    start = cap.y1 if below else cap.y0

    def dist(r):  # distance of r beyond `front` in the walking direction
        return (r.y0 if below else -r.y1)

    rules = sorted((r for r in rules if sgn * ((r.y0 if below else r.y1) - start) >= -1), key=dist)
    if not rules or abs((rules[0].y0 if below else rules[0].y1) - start) > NEAR:
        return None
    edge_rule = rules[0]
    wide = lambda r: abs(r.x0 - edge_rule.x0) < 3 and abs(r.x1 - edge_rule.x1) < 3
    lines = [r for r in lines if overlaps_x(r, edge_rule)]
    items = [(r, True) for r in rules[1:]] + [
        (r, False) for r in lines if sgn * ((r.y0 if below else r.y1) - (edge_rule.y1 if below else edge_rule.y0)) >= -1]
    items.sort(key=lambda it: dist(it[0]))
    front = edge_rule.y1 if below else edge_rule.y0
    region, far_rule, prev_wide_rule = fitz.Rect(edge_rule), edge_rule, True
    edge_w = thick[tuple(edge_rule)]
    thinner_seen = False  # booktabs / 三线表: the closing rule is as heavy as the opening one
    for r, is_rule in items:
        gap = (r.y0 - front) if below else (front - r.y1)
        if gap > (RULE_GAP if prev_wide_rule else ROW_GAP):
            break
        front = max(front, r.y1) if below else min(front, r.y0)
        region = union(region, r)
        prev_wide_rule = is_rule and wide(r)
        if is_rule and thick[tuple(r)] < edge_w - 0.1:
            thinner_seen = True
        if prev_wide_rule:
            far_rule = r
            if thinner_seen and abs(thick[tuple(r)] - edge_w) < 0.1:
                break
    if far_rule is edge_rule:
        return None
    y0, y1 = (edge_rule.y0, far_rule.y1) if below else (far_rule.y0, edge_rule.y1)
    return fitz.Rect(region.x0, y0, region.x1, y1)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("--caption")
    ap.add_argument("--page", type=int)
    ap.add_argument("--kind", choices=["figure", "table"])
    ap.add_argument("--caption-above", action="store_true")
    ap.add_argument("--clip")
    ap.add_argument("--pad", type=float, default=4.0)
    ap.add_argument("--dpi", type=int, default=300)
    ap.add_argument("-o", "--out", required=True)
    args = ap.parse_args()

    doc = fitz.open(args.pdf)
    if args.page and not 1 <= args.page <= len(doc):
        ap.error(f"--page must be within 1..{len(doc)}")
    if args.clip:
        if not args.page:
            ap.error("--clip requires --page")
        page = doc[args.page - 1]
        region = fitz.Rect(*[float(v) for v in args.clip.split(",")]) & page.rect
    else:
        if not args.caption:
            ap.error("give --caption, or --page with --clip")
        kind = args.kind or ("table" if re.match(r"\s*(table|tab\.|表)", args.caption, re.I) else "figure")
        fn = table_region if kind == "table" else figure_region
        found = []
        for p in ([doc[args.page - 1]] if args.page else doc):
            for rank, cap, block in caption_hits(p, args.caption):
                r = fn(p, cap, block, args.caption_above)
                if r is None or r.height <= 10 or r.width <= 10:
                    continue
                gap = max(r.y0 - cap.y1, cap.y0 - r.y1, 0)
                found.append((rank, gap, p.number, r, cap))
        if not found:
            print(f"No {kind} region found next to a line starting with {args.caption!r}. "
                  "Check the caption text, or pass --page and --clip.", file=sys.stderr)
            return 1
        found.sort(key=lambda f: (f[0], f[1], f[2]))
        if len(found) > 1:
            print("other candidates (rerun with --page to choose):", file=sys.stderr)
            for rank, gap, n, r, _ in found[1:6]:
                print(f"  page {n + 1}  clip {r.x0:.1f},{r.y0:.1f},{r.x1:.1f},{r.y1:.1f}  rank {rank}", file=sys.stderr)
        _, _, n, region, cap = found[0]
        page = doc[n]
        region = (region + (-args.pad, -args.pad, args.pad, args.pad)) & page.rect
        if region.y0 < cap.y0 < region.y1:  # padding must not reach into the caption line
            region.y1 = min(region.y1, cap.y0 - 0.5)
        elif region.y0 < cap.y1 < region.y1:
            region.y0 = max(region.y0, cap.y1 + 0.5)

    page.get_pixmap(clip=region, dpi=args.dpi).save(args.out)
    print(f"page {page.number + 1}  clip {region.x0:.1f},{region.y0:.1f},{region.x1:.1f},{region.y1:.1f}  -> {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
