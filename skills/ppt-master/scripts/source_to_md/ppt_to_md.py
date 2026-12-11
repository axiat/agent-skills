#!/usr/bin/env python3
"""
PowerPoint to Markdown Converter

Extracts slide text, tables, speaker notes, and embedded pictures from
Open XML PowerPoint files (.pptx/.pptm/.ppsx/.ppsm/.potx/.potm) into Markdown,
and extracts slide text and speaker notes from legacy binary PowerPoint (.ppt)
files directly via stdlib OLE2 / MS-PPT parsing (without losing RT_Notes).

Primary use case: PowerPoint source decks -> Markdown for PPT generation input.

Hyperlinks present in Open XML source decks are preserved: run-level external URLs
and slide-internal jumps are emitted as ``[text](url)`` / ``[text](#slide-N)``,
with a shape-level ``click_action`` fallback.

Dependency:
    pip install python-pptx   (required for Open XML .pptx/.pptm/.ppsx/.ppsm/.potx/.potm;
                               legacy .ppt uses Python's standard library only)

API stability note:
    Detecting slide-internal jumps (``ppaction://hlinksldjump``) reads
    ``run._r`` (the CT_TextRun lxml element) because python-pptx exposes no
    public API to distinguish an internal jump from an external URL. This
    access pattern is stable across python-pptx 0.6.x; pin python-pptx<0.7.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import struct
import sys
from dataclasses import dataclass
from io import BytesIO
from pathlib import Path
from urllib.parse import quote

try:
    from pptx import Presentation
    from pptx.enum.action import PP_ACTION
    from pptx.enum.shapes import MSO_SHAPE_TYPE
    from pptx.oxml.ns import qn
    _HAS_PYTHON_PPTX = True
except ImportError:
    Presentation = None  # type: ignore[assignment]
    PP_ACTION = None  # type: ignore[assignment]
    MSO_SHAPE_TYPE = None  # type: ignore[assignment]
    qn = None  # type: ignore[assignment]
    _HAS_PYTHON_PPTX = False


EMU_PER_INCH = 914400
OFFICE_VECTOR_EXTENSIONS = {"emf", "wmf"}
IMAGE_EXT_BY_CONTENT_TYPE = {
    "image/bmp": "bmp",
    "image/gif": "gif",
    "image/jpeg": "jpg",
    "image/jpg": "jpg",
    "image/png": "png",
    "image/svg+xml": "svg",
    "image/tiff": "tiff",
    "image/x-emf": "emf",
    "image/x-wmf": "wmf",
}
LEGACY_GENERATED_IMAGE_RE = re.compile(r"^slide_\d{2}_image_\d{2}\.[A-Za-z0-9]+$")

# Hyperlink schemes dropped during extraction (a blacklist of known-dangerous
# schemes). PowerPoint also rejects unrecognized schemes at open time, so the
# residual risk from schemes not listed here is low.
UNSUPPORTED_URL_SCHEMES = ("javascript:", "data:", "vbscript:", "file:")


SUPPORTED_FORMATS = {
    ".ppt": "Legacy PowerPoint Presentation (97-2003)",
    ".pptx": "PowerPoint Presentation",
    ".pptm": "Macro-enabled PowerPoint Presentation",
    ".ppsx": "PowerPoint Slide Show",
    ".ppsm": "Macro-enabled PowerPoint Slide Show",
    ".potx": "PowerPoint Template",
    ".potm": "Macro-enabled PowerPoint Template",
}


@dataclass
class LeafShape:
    """Flattened leaf shape with stable position ordering."""

    shape: object
    top: int
    left: int


@dataclass
class SavedPicture:
    """Extracted image asset plus manifest metadata."""

    filename: str
    manifest_entry: dict[str, object]
    is_new_asset: bool


def normalize_text(value: str) -> str:
    """Collapse whitespace while preserving paragraph boundaries elsewhere."""
    value = value.replace("\r\n", "\n").replace("\r", "\n")
    lines = [re.sub(r"\s+", " ", line).strip() for line in value.split("\n")]
    lines = [line for line in lines if line]
    return "\n".join(lines)


def normalize_ext(ext: str | None, content_type: str | None = None) -> str:
    """Return a lowercase extension without a leading dot."""
    if ext:
        ext = ext.lower().lstrip(".")
        if ext == "jpeg":
            return "jpg"
        return ext
    if content_type:
        return IMAGE_EXT_BY_CONTENT_TYPE.get(content_type.lower(), "bin")
    return "bin"


def sanitize_filename(value: str) -> str:
    """Return a filesystem-safe basename."""
    value = re.sub(r"[^\w.\-]+", "_", value, flags=re.UNICODE)
    return value.strip("._") or "asset"


def escape_table_cell(value: str) -> str:
    """Escape Markdown table syntax inside a cell."""
    return normalize_text(value).replace("|", r"\|") or " "


def _safe_position(shape: object, attr: str) -> int:
    """Read a shape's ``top`` / ``left`` EMU, tolerating broken inheritance.

    A placeholder with no explicit position resolves it by walking up to its
    master. A deck that ships notesSlides without a notesMaster (or any other
    partial inheritance chain) makes python-pptx raise on that lookup, so treat
    an unresolvable position as 0 rather than aborting the whole conversion.
    """
    try:
        return int(getattr(shape, attr, 0) or 0)
    except Exception:
        return 0


def iter_leaf_shapes(shapes: object) -> list[LeafShape]:
    """Return a flattened, reading-order list of shapes."""
    items: list[LeafShape] = []
    for shape in shapes:
        if shape.shape_type == MSO_SHAPE_TYPE.GROUP:
            items.extend(iter_leaf_shapes(shape.shapes))
            continue
        items.append(
            LeafShape(
                shape=shape,
                top=_safe_position(shape, "top"),
                left=_safe_position(shape, "left"),
            )
        )
    items.sort(key=lambda item: (item.top, item.left))
    return items


def _is_supported_url(url: str) -> bool:
    """Reject empty URLs and the known-dangerous schemes."""
    return bool(url) and not any(
        url.lower().startswith(scheme) for scheme in UNSUPPORTED_URL_SCHEMES
    )


def _escape_md_link_text(text: str) -> str:
    """Backslash-escape characters that would break a Markdown link label.

    A stray ``]`` in anchor text would otherwise close the ``[...]`` early.
    """
    return text.replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]")


def _encode_md_url(url: str) -> str:
    """Percent-encode a URL so Markdown link syntax stays unambiguous.

    Notably encodes ``(`` / ``)`` to ``%28`` / ``%29`` so a parenthesised URL
    does not terminate the ``[text](url)`` form early.
    """
    return quote(url, safe="/:?=&%#@!$'*+,;")


def _resolve_internal_jump(run: object, shape: object) -> str | None:
    """Return ``#slide-N`` for a run carrying a slide-internal jump, else None.

    Reads ``run._r`` (private python-pptx API) because the public
    ``run.hyperlink.address`` cannot tell an internal jump apart from an
    external URL — see the module docstring's API stability note.
    """
    r_id = ""
    try:
        rpr = run._r.find(qn("a:rPr"))
        if rpr is None:
            return None
        hlink = rpr.find(qn("a:hlinkClick"))
        if hlink is None or "hlinksldjump" not in (hlink.get("action", "") or ""):
            return None
        r_id = hlink.get(qn("r:id"), "")
        if not r_id:
            return None
        target_slide = shape.part.related_part(r_id).slide
        prs = shape.part.slide.part.package.presentation_part.presentation
        return f"#slide-{list(prs.slides).index(target_slide) + 1}"
    except (KeyError, ValueError, AttributeError):
        print(f"[WARN] ppt_to_md: could not resolve slide jump rId={r_id}", file=sys.stderr)
        return None


def _run_url(run: object, shape: object) -> str | None:
    """Resolve a run's hyperlink target to a markdown-ready URL, or None."""
    if shape is not None:
        internal = _resolve_internal_jump(run, shape)
        if internal:
            return internal
    try:
        addr = run.hyperlink.address
    except AttributeError:
        return None
    if _is_supported_url(addr or ""):
        return _encode_md_url(addr)
    return None


def _paragraph_to_markdown(paragraph: object, shape: object) -> str:
    """Render one paragraph, merging consecutive runs that share a URL.

    Run text is concatenated verbatim — including the spaces between runs — and
    normalized only once over the assembled paragraph, so a link in the middle
    of a sentence does not swallow its surrounding spaces. A link group's own
    leading / trailing whitespace is kept outside the ``[...]`` so it separates
    words rather than padding the anchor text.
    """
    parts = []
    current_url = None
    current_text = ""

    def flush():
        if not current_text:
            return
        if current_url is None:
            parts.append(current_text)
            return
        lead = current_text[: len(current_text) - len(current_text.lstrip())]
        trail = current_text[len(current_text.rstrip()):]
        core = current_text.strip()
        display = _escape_md_link_text(core) if core else current_url
        parts.append(f"{lead}[{display}]({current_url}){trail}")

    has_run_hyperlink = False
    for run in paragraph.runs:
        url = _run_url(run, shape)
        if url:
            has_run_hyperlink = True
        if url != current_url:
            flush()
            current_text = ""
            current_url = url
        current_text += run.text or ""
    flush()

    text = normalize_text("".join(parts))

    # Shape-level click_action only matters when no run carried its own link.
    if not has_run_hyperlink and shape is not None:
        text = _apply_shape_click_action(text, shape)
    return text


def _apply_shape_click_action(text: str, shape: object) -> str:
    """Wrap paragraph text in a link from the shape's click_action, if any."""
    try:
        action = shape.click_action
        if action.action == PP_ACTION.HYPERLINK:
            url = action.hyperlink.address or ""
            if _is_supported_url(url):
                return f"[{_escape_md_link_text(text)}]({_encode_md_url(url)})"
        elif action.action == PP_ACTION.NAMED_SLIDE:
            target = action.target_slide
            if target is not None:
                prs = shape.part.slide.part.package.presentation_part.presentation
                idx = list(prs.slides).index(target) + 1
                return f"[{_escape_md_link_text(text)}](#slide-{idx})"
    except (AttributeError, ValueError):
        print("[WARN] ppt_to_md: could not process shape click_action", file=sys.stderr)
    return text


def _paragraph_has_hyperlink(paragraph: object) -> bool:
    """True if any run carries an external URL or an internal slide jump."""
    for run in paragraph.runs:
        try:
            if run.hyperlink.address:
                return True
        except AttributeError:
            pass
        try:
            rpr = run._r.find(qn("a:rPr"))
            if rpr is not None and rpr.find(qn("a:hlinkClick")) is not None:
                return True
        except AttributeError:
            continue
    return False


def text_frame_to_markdown(text_frame: object, shape: object = None) -> str:
    """Convert a PowerPoint text frame into Markdown, preserving hyperlinks.

    Run-level external URLs and slide-internal jumps are emitted as
    ``[text](url)`` / ``[text](#slide-N)``; consecutive runs sharing a URL are
    merged. When no run carries a link, the shape's ``click_action`` is used as
    a paragraph-level fallback. Pass ``shape`` to enable hyperlink extraction;
    without it the frame degrades to plain text.
    """
    visible_paragraphs = [
        paragraph for paragraph in text_frame.paragraphs
        if normalize_text(paragraph.text) or _paragraph_has_hyperlink(paragraph)
    ]
    if not visible_paragraphs:
        return ""

    list_like = any(paragraph.level > 0 for paragraph in visible_paragraphs)
    if not list_like:
        list_like = len(visible_paragraphs) > 1

    paragraphs = []
    for paragraph in visible_paragraphs:
        text = _paragraph_to_markdown(paragraph, shape)
        if not text:
            continue
        if list_like:
            indent = "  " * max(paragraph.level, 0)
            paragraphs.append(f"{indent}- {text}")
        else:
            paragraphs.append(text)

    if list_like:
        return "\n".join(paragraphs)
    return "\n\n".join(paragraphs)


def table_to_markdown(table: object) -> str:
    """Convert a PowerPoint table to a Markdown table."""
    rows = []
    for row in table.rows:
        cells = [escape_table_cell(cell.text) for cell in row.cells]
        rows.append(cells)

    if not rows:
        return ""

    column_count = max(len(row) for row in rows)
    normalized_rows = [row + [" "] * (column_count - len(row)) for row in rows]
    header = normalized_rows[0]
    separator = ["---"] * column_count
    body = normalized_rows[1:]

    lines = [
        "| " + " | ".join(header) + " |",
        "| " + " | ".join(separator) + " |",
    ]
    for row in body:
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines)


def _format_chart_value(value: object) -> str:
    """Render a chart data point, trimming whole-number floats."""
    if value is None:
        return ""
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def chart_to_markdown(chart: object, name: str) -> str:
    """Render a chart's data as a Markdown table so the numbers survive conversion.

    A native PowerPoint chart stores its data in embedded XML, not in any text
    frame — emitting only a `[Chart]` placeholder drops every value. The markdown
    is the content contract for downstream generation, so transcribe categories ×
    series here. `scripts/pptx_intake.py` writes the same data in structured JSON
    form for tooling; this is the human- and content-readable mirror.
    """
    try:
        chart_type = str(chart.chart_type)
    except (ValueError, AttributeError):
        chart_type = ""

    categories: list[str] = []
    try:
        plots = list(chart.plots)
        if plots:
            categories = [
                escape_table_cell(str(cat)) if cat is not None else ""
                for cat in plots[0].categories
            ]
    except (ValueError, IndexError, AttributeError):
        categories = []

    series_data: list[tuple[str, list[object]]] = []
    try:
        for index, series in enumerate(chart.series, start=1):
            try:
                values = list(series.values)
            except (ValueError, TypeError, AttributeError):
                values = []
            label = str(series.name) if getattr(series, "name", None) else f"Series {index}"
            series_data.append((escape_table_cell(label), values))
    except (ValueError, AttributeError):
        series_data = []

    header = f"> [Chart] {name}" + (f" — {chart_type}" if chart_type else "")
    row_count = len(categories) if categories else max((len(v) for _, v in series_data), default=0)
    if not series_data or row_count == 0:
        return header

    table_header = (["Category"] if categories else ["#"]) + [sname for sname, _ in series_data]
    lines = [
        header,
        "",
        "| " + " | ".join(table_header) + " |",
        "| " + " | ".join(["---"] * len(table_header)) + " |",
    ]
    for row_index in range(row_count):
        if categories:
            label = categories[row_index] if row_index < len(categories) else ""
        else:
            label = str(row_index + 1)
        cells = [label]
        for _, values in series_data:
            cells.append(_format_chart_value(values[row_index]) if row_index < len(values) else "")
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def _image_part_for_shape(shape: object) -> object | None:
    """Return the first embedded image part referenced by a shape."""
    element = getattr(shape, "element", None)
    part = getattr(shape, "part", None)
    if element is None or part is None:
        return None

    try:
        blips = element.xpath(".//a:blip")
    except Exception:
        return None

    for blip in blips:
        rel_id = blip.get(qn("r:embed")) or blip.get(qn("r:link"))
        if not rel_id:
            continue
        try:
            return part.related_part(rel_id)
        except Exception:
            continue
    return None


def _image_size_from_bytes(blob: bytes) -> tuple[int | None, int | None]:
    """Return bitmap dimensions when Pillow can decode the bytes."""
    try:
        from PIL import Image
    except ImportError:
        return None, None
    try:
        with Image.open(BytesIO(blob)) as img:
            return img.width, img.height
    except (OSError, ValueError):
        return None, None


def _shape_emu(shape: object, attr: str) -> int:
    value = getattr(shape, attr, 0) or 0
    return int(value)


def _shape_occurrence(
    shape: object,
    slide_index: int,
) -> dict[str, object]:
    """Return slide-specific image placement metadata."""
    display_width_emu = _shape_emu(shape, "width")
    display_height_emu = _shape_emu(shape, "height")
    display_ratio = (
        display_width_emu / display_height_emu
        if display_width_emu > 0 and display_height_emu > 0
        else None
    )
    return {
        "slide_index": slide_index,
        "shape_name": str(getattr(shape, "name", "")),
        "display_left_emu": _shape_emu(shape, "left"),
        "display_top_emu": _shape_emu(shape, "top"),
        "display_width_emu": display_width_emu,
        "display_height_emu": display_height_emu,
        "display_width_in": round(display_width_emu / EMU_PER_INCH, 4) if display_width_emu else None,
        "display_height_in": round(display_height_emu / EMU_PER_INCH, 4) if display_height_emu else None,
        "display_ratio": round(display_ratio, 6) if display_ratio else None,
    }


def _update_manifest_usage(entry: dict[str, object]) -> None:
    """Refresh aggregate fields after adding an occurrence."""
    occurrences = entry.get("occurrences")
    if not isinstance(occurrences, list):
        occurrences = []
    entry["usage_count"] = len(occurrences)
    ratios = sorted({
        occurrence.get("display_ratio")
        for occurrence in occurrences
        if isinstance(occurrence, dict)
        and isinstance(occurrence.get("display_ratio"), (int, float))
    })
    if ratios:
        entry["display_ratio_variants"] = ratios
        if entry.get("display_ratio") is None:
            entry["display_ratio"] = ratios[0]


def _manifest_entry(
    *,
    index: int,
    filename: str,
    image_part: object,
    ext: str,
    blob: bytes,
    occurrence: dict[str, object],
) -> dict[str, object]:
    """Build image_manifest.json metadata for one unique PowerPoint media part."""
    pixel_width, pixel_height = _image_size_from_bytes(blob)
    pixel_ratio = (
        pixel_width / pixel_height
        if pixel_width and pixel_height
        else None
    )
    is_office_vector = ext in OFFICE_VECTOR_EXTENSIONS
    partname = str(getattr(image_part, "partname", ""))
    content_type = str(getattr(image_part, "content_type", ""))

    entry: dict[str, object] = {
        "index": index,
        "filename": filename,
        "original_filename": filename,
        "asset_kind": "office_vector" if is_office_vector else "bitmap",
        "svg_renderable": not is_office_vector,
        "pptx_native_supported": True,
        "source_kind": "pptx_picture",
        "source_ext": f".{ext}",
        "source_target": partname.lstrip("/"),
        "content_type": content_type,
        "display_left_emu": occurrence.get("display_left_emu"),
        "display_top_emu": occurrence.get("display_top_emu"),
        "display_width_emu": occurrence.get("display_width_emu"),
        "display_height_emu": occurrence.get("display_height_emu"),
        "display_width_in": occurrence.get("display_width_in"),
        "display_height_in": occurrence.get("display_height_in"),
        "display_ratio": occurrence.get("display_ratio"),
        "pixel_width": pixel_width,
        "pixel_height": pixel_height,
        "pixel_ratio": round(pixel_ratio, 6) if pixel_ratio else None,
        "occurrences": [occurrence],
    }
    if entry["display_ratio"] is None and pixel_ratio:
        entry["display_ratio"] = round(pixel_ratio, 6)
    _update_manifest_usage(entry)
    return entry


def _asset_cache_key(image_part: object, blob: bytes) -> str:
    """Return a stable key for deduplicating repeated PPTX media references."""
    partname = str(getattr(image_part, "partname", ""))
    if partname:
        return partname
    return hashlib.sha256(blob).hexdigest()


def _asset_filename(
    image_part: object,
    ext: str,
    asset_index: int,
    used_filenames: set[str],
) -> str:
    """Return a unique asset filename, preferring the PPTX media basename."""
    partname = str(getattr(image_part, "partname", ""))
    base = sanitize_filename(Path(partname).name) if partname else f"image_{asset_index:03d}.{ext}"
    if "." not in base:
        base = f"{base}.{ext}"
    if base not in used_filenames:
        used_filenames.add(base)
        return base

    path = Path(base)
    stem = path.stem
    suffix = path.suffix or f".{ext}"
    counter = 2
    while True:
        candidate = f"{stem}_{counter}{suffix}"
        if candidate not in used_filenames:
            used_filenames.add(candidate)
            return candidate
        counter += 1


def save_picture(
    shape: object,
    asset_dir: Path,
    slide_index: int,
    asset_index: int,
    asset_cache: dict[str, SavedPicture],
    used_filenames: set[str],
) -> SavedPicture | None:
    """Persist a shape image to the output asset directory."""
    image_part = _image_part_for_shape(shape)
    if image_part is None:
        return None

    content_type = getattr(image_part, "content_type", None)
    part_ext = getattr(getattr(image_part, "partname", None), "ext", None)
    ext = normalize_ext(part_ext, content_type)
    blob = bytes(getattr(image_part, "blob", b""))
    if not blob:
        return None

    occurrence = _shape_occurrence(shape, slide_index)
    cache_key = _asset_cache_key(image_part, blob)
    cached = asset_cache.get(cache_key)
    if cached is not None:
        occurrences = cached.manifest_entry.setdefault("occurrences", [])
        if isinstance(occurrences, list):
            occurrences.append(occurrence)
        _update_manifest_usage(cached.manifest_entry)
        return SavedPicture(
            filename=cached.filename,
            manifest_entry=cached.manifest_entry,
            is_new_asset=False,
        )

    filename = _asset_filename(image_part, ext, asset_index, used_filenames)
    output_path = asset_dir / filename
    output_path.write_bytes(blob)
    saved = SavedPicture(
        filename=filename,
        manifest_entry=_manifest_entry(
            index=asset_index,
            filename=filename,
            image_part=image_part,
            ext=ext,
            blob=blob,
            occurrence=occurrence,
        ),
        is_new_asset=True,
    )
    asset_cache[cache_key] = saved
    return saved


def _reset_generated_asset_dir(asset_dir: Path) -> None:
    """Remove a previously generated asset directory."""
    if not asset_dir.exists():
        return
    if not (asset_dir / "image_manifest.json").is_file():
        for path in asset_dir.iterdir():
            if path.is_file() and LEGACY_GENERATED_IMAGE_RE.match(path.name):
                path.unlink()
        return
    shutil.rmtree(asset_dir)


def extract_notes(slide: object) -> str:
    """Extract speaker notes text from a slide, if available."""
    try:
        notes_slide = slide.notes_slide
    except Exception:
        return ""

    blocks = []
    for item in iter_leaf_shapes(notes_slide.shapes):
        shape = item.shape
        if not getattr(shape, "has_text_frame", False):
            continue
        text = text_frame_to_markdown(shape.text_frame, shape)
        if text:
            blocks.append(text)

    return "\n\n".join(blocks).strip()


def _read_cfb_streams(buf: bytes) -> dict[str, bytes]:
    """Read streams from an OLE2 / MS-CFB binary container using stdlib only."""
    if len(buf) < 512 or buf[:8] != b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1":
        raise ValueError("Not a valid OLE2 Compound File Binary (.ppt)")

    u_sector_shift, u_mini_shift = struct.unpack_from("<HH", buf, 30)
    sec_size = 1 << u_sector_shift
    mini_size = 1 << u_mini_shift
    (
        c_fat,
        first_dir_sec,
        _,
        mini_cutoff,
        first_minifat_sec,
        c_minifat,
        first_difat_sec,
        c_difat,
    ) = struct.unpack_from("<IIIIIIII", buf, 44)

    difat = list(struct.unpack_from("<109I", buf, 76))
    dif_sec = first_difat_sec
    for _ in range(c_difat):
        if dif_sec >= 0xFFFFFFFE:
            break
        off = (dif_sec + 1) * sec_size
        entries = struct.unpack_from(f"<{sec_size // 4}I", buf, off)
        difat.extend(entries[:-1])
        dif_sec = entries[-1]
    difat = [s for s in difat if s < 0xFFFFFFFE]

    fat: list[int] = []
    for s in difat[:c_fat]:
        off = (s + 1) * sec_size
        fat.extend(struct.unpack_from(f"<{sec_size // 4}I", buf, off))

    def read_chain(start_sec: int, size: int | None = None) -> bytes:
        out = bytearray()
        cur = start_sec
        seen: set[int] = set()
        while cur < 0xFFFFFFFE and cur not in seen and cur < len(fat):
            seen.add(cur)
            off = (cur + 1) * sec_size
            out.extend(buf[off : off + sec_size])
            cur = fat[cur]
        return bytes(out[:size] if size is not None else out)

    dir_bytes = read_chain(first_dir_sec)
    entries_meta: list[tuple[str, int, int, int]] = []
    for i in range(0, len(dir_bytes), 128):
        ent = dir_bytes[i : i + 128]
        if len(ent) < 128:
            break
        cb_name, obj_type = struct.unpack_from("<HB", ent, 64)
        if obj_type == 0 or cb_name < 2:
            continue
        name = ent[: cb_name - 2].decode("utf-16le", errors="replace")
        start_sec, stream_size = struct.unpack_from("<II", ent, 116)
        if sec_size == 4096:
            stream_size = struct.unpack_from("<Q", ent, 120)[0]
        entries_meta.append((name, obj_type, start_sec, stream_size))

    root_entry = next((e for e in entries_meta if e[1] == 5), None)
    mini_stream = read_chain(root_entry[2], root_entry[3]) if root_entry else b""
    minifat: list[int] = []
    if first_minifat_sec < 0xFFFFFFFE and c_minifat > 0:
        mf_bytes = read_chain(first_minifat_sec)
        minifat = list(struct.unpack_from(f"<{len(mf_bytes) // 4}I", mf_bytes))

    def read_mini_chain(start_sec: int, size: int) -> bytes:
        out = bytearray()
        cur = start_sec
        seen: set[int] = set()
        while cur < 0xFFFFFFFE and cur not in seen and cur < len(minifat):
            seen.add(cur)
            off = cur * mini_size
            out.extend(mini_stream[off : off + mini_size])
            cur = minifat[cur]
        return bytes(out[:size])

    streams: dict[str, bytes] = {}
    for name, obj_type, start_sec, stream_size in entries_meta:
        if obj_type == 2:
            if stream_size < mini_cutoff and mini_stream:
                streams[name] = read_mini_chain(start_sec, stream_size)
            else:
                streams[name] = read_chain(start_sec, stream_size)
    return streams


_META_PLACEHOLDER_IDS = {7, 8, 9, 10}  # Date, SlideNumber, Footer, Header
_META_CHAR_ATOMS = {0x0FD8, 0x0FF8, 0x0FF9, 0x0FFA, 0x0FFB}


def _extract_legacy_ppt_slides(buf: bytes) -> list[tuple[list[str], str]]:
    """Extract (slide_blocks, notes_text) per slide from a legacy MS-PPT binary.

    Replays UserEditAtom (0x0FF5) -> PersistDirectoryAtom (0x1772) oldest-to-newest
    so incremental PowerPoint/WPS saves override stale objects, resolves both
    PPDrawing textboxes (including OutlineTextRefAtom 0x0F9E) and SlideListWithText
    text blocks, and keeps both standard notes body placeholders (txType=2) and
    user-added free textboxes on notes pages while excluding master/meta-character
    placeholders (slide number, date, header, footer, notes slide image).
    """
    streams = _read_cfb_streams(buf)
    if "Current User" not in streams or "PowerPoint Document" not in streams:
        raise ValueError("Missing 'Current User' or 'PowerPoint Document' stream in .ppt")

    cu = streams["Current User"]
    ppt = streams["PowerPoint Document"]
    if len(cu) < 20:
        raise ValueError("Truncated 'Current User' stream in .ppt")
    offset_to_edit = struct.unpack_from("<I", cu, 16)[0]

    edits: list[tuple[int, int, int]] = []
    off = offset_to_edit
    seen_offs: set[int] = set()
    while 0 < off or (off == 0 and not edits):
        if off >= len(ppt) or off in seen_offs:
            break
        seen_offs.add(off)
        _, rt, rl = struct.unpack_from("<HHI", ppt, off)
        if rt != 0x0FF5 or off + 8 + rl > len(ppt):
            break
        _, _, _, _, prev_edit, persist_off, doc_ref = struct.unpack_from("<IHBBIII", ppt, off + 8)
        edits.append((prev_edit, persist_off, doc_ref))
        if prev_edit == 0:
            break
        off = prev_edit
    if not edits:
        raise ValueError("No valid UserEditAtom chain found in .ppt")
    edits.reverse()  # replay oldest -> newest

    persist_map: dict[int, int] = {}
    doc_persist_id = edits[-1][2]
    for _, persist_off, _ in edits:
        if persist_off + 8 > len(ppt):
            continue
        _, rt, rl = struct.unpack_from("<HHI", ppt, persist_off)
        if rt != 0x1772:
            continue
        pos = persist_off + 8
        end = min(pos + rl, len(ppt))
        while pos + 4 <= end:
            entry = struct.unpack_from("<I", ppt, pos)[0]
            pos += 4
            pid = entry & 0x000FFFFF
            cnt = (entry >> 20) & 0xFFF
            for i in range(cnt):
                if pos + 4 > end:
                    break
                persist_map[pid + i] = struct.unpack_from("<I", ppt, pos)[0]
                pos += 4

    def iter_records(data: bytes):
        p = 0
        limit = len(data)
        while p + 8 <= limit:
            vi, rt, rl = struct.unpack_from("<HHI", data, p)
            body_end = min(p + 8 + rl, limit)
            yield vi & 0xF, vi >> 4, rt, data[p + 8 : body_end]
            p += 8 + rl

    def clean_ppt_text(raw: str) -> str:
        raw = raw.replace("\r\n", "\n").replace("\r", "\n").replace("\x0b", "\n")
        lines = [re.sub(r"[ \t]+", " ", ln).strip() for ln in raw.split("\n")]
        return "\n".join(ln for ln in lines if ln)

    def extract_sp_blocks(
        container_body: bytes,
        outline_texts: list[str] | None = None,
        is_notes: bool = False,
    ) -> tuple[list[str], set[int]]:
        items: list[tuple[int, int, int, str]] = []
        used_outline_refs: set[int] = set()
        seq = 0

        def walk(b: bytes) -> None:
            nonlocal seq
            for rv, _, rt, body in iter_records(b):
                if rt == 0xF004:  # OfficeArtSpContainer
                    ph_id: int | None = None
                    aux_ph: int | None = None
                    mc_atoms: set[int] = set()
                    outline_idx: int | None = None
                    top, left = 0, 0
                    texts: list[str] = []

                    def inner(ib: bytes) -> None:
                        nonlocal ph_id, aux_ph, outline_idx, top, left
                        for rv2, _, rt2, b2 in iter_records(ib):
                            if rt2 == 0x0BC3 and len(b2) >= 6:
                                _, ph_id, _ = struct.unpack_from("<iBB", b2, 0)
                            elif rt2 == 0x0420 and len(b2) >= 1:
                                aux_ph = b2[0]
                            elif rt2 in _META_CHAR_ATOMS:
                                mc_atoms.add(rt2)
                            elif rt2 == 0x0F9E and len(b2) >= 4:
                                outline_idx = struct.unpack_from("<i", b2, 0)[0]
                            elif rt2 == 0xF010:
                                if len(b2) == 8:
                                    top, left, _, _ = struct.unpack_from("<hhhh", b2, 0)
                                elif len(b2) >= 16:
                                    left, top, _, _ = struct.unpack_from("<iiii", b2, 0)
                            elif rt2 == 0x0FA0:
                                texts.append(b2.decode("utf-16le", errors="replace"))
                            elif rt2 == 0x0FA8:
                                texts.append(b2.decode("latin1", errors="replace"))
                            elif rv2 == 0xF or rt2 in (0xF00D, 0xF011):
                                inner(b2)

                    inner(body)
                    if outline_idx is not None and outline_texts and 0 <= outline_idx < len(outline_texts):
                        used_outline_refs.add(outline_idx)
                        if not texts:
                            texts.append(outline_texts[outline_idx])

                    if ph_id in _META_PLACEHOLDER_IDS or aux_ph in _META_PLACEHOLDER_IDS or mc_atoms:
                        continue
                    if is_notes and ph_id == 11:  # PT_NotesSlideImage
                        continue

                    joined = clean_ppt_text("\n".join(texts))
                    if joined:
                        seq += 1
                        items.append((top, left, seq, joined))
                elif rv == 0xF:
                    walk(body)

        walk(container_body)
        items.sort(key=lambda x: (x[0], x[1], x[2]))
        return [it[3] for it in items], used_outline_refs

    if doc_persist_id not in persist_map:
        raise ValueError("DocumentContainer persistId not found in PersistDirectoryAtom")
    doc_off = persist_map[doc_persist_id]
    _, _, doc_rl = struct.unpack_from("<HHI", ppt, doc_off)
    doc_body = ppt[doc_off + 8 : doc_off + 8 + doc_rl]

    slide_entries: list[tuple[int, int, list[str]]] = []
    notes_slwt_by_pid: dict[int, tuple[int, list[str]]] = {}
    for _, ri, rt, body in iter_records(doc_body):
        if rt == 0x0FF0:  # SlideListWithText
            cur: list[tuple[int, int, list[str]]] = []
            for _, _, rt2, b2 in iter_records(body):
                if rt2 == 0x03F3 and len(b2) >= 16:  # SlidePersistAtom
                    pid_ref, _, _, slide_id, _ = struct.unpack_from("<IIiII", b2, 0)
                    cur.append((pid_ref, slide_id, []))
                elif rt2 == 0x0FA0 and cur:
                    cur[-1][2].append(b2.decode("utf-16le", errors="replace"))
                elif rt2 == 0x0FA8 and cur:
                    cur[-1][2].append(b2.decode("latin1", errors="replace"))
            if ri == 0:
                slide_entries = cur
            elif ri == 2:
                for pid_ref, slide_id, txts in cur:
                    notes_slwt_by_pid[pid_ref] = (slide_id, txts)

    notes_by_slide_id: dict[int, str] = {}
    # Check both SLWT recInstance=2 and all RT_Notes (0x03F0) in persist_map
    candidate_note_pids = list(notes_slwt_by_pid.keys()) + [
        pid for pid in sorted(persist_map) if pid not in notes_slwt_by_pid
    ]
    for pid in candidate_note_pids:
        noff = persist_map.get(pid)
        if noff is None or noff + 8 > len(ppt):
            continue
        _, nrt, nrl = struct.unpack_from("<HHI", ppt, noff)
        if nrt != 0x03F0:  # RT_Notes
            continue
        nbody = ppt[noff + 8 : noff + 8 + nrl]
        slide_id_ref: int | None = None
        for _, _, rt2, b2 in iter_records(nbody):
            if rt2 == 0x03F1 and len(b2) >= 4:  # NotesAtom
                slide_id_ref = struct.unpack_from("<i", b2, 0)[0]
                break
        if slide_id_ref is None or slide_id_ref <= 0:
            continue
        slwt_txts = notes_slwt_by_pid.get(pid, (slide_id_ref, []))[1]
        nblocks, used_refs = extract_sp_blocks(nbody, outline_texts=slwt_txts, is_notes=True)
        for idx_t, raw_t in enumerate(slwt_txts):
            if idx_t not in used_refs:
                ct = clean_ppt_text(raw_t)
                if ct and ct not in nblocks:
                    nblocks.append(ct)
        if nblocks:
            notes_by_slide_id[slide_id_ref] = "\n\n".join(nblocks)

    results: list[tuple[list[str], str]] = []
    for spid, sid, slwt_txts in slide_entries:
        soff = persist_map.get(spid)
        sblocks: list[str] = []
        used_refs: set[int] = set()
        if soff is not None and soff + 8 <= len(ppt):
            _, srt, srl = struct.unpack_from("<HHI", ppt, soff)
            if srt == 0x03EE:  # RT_Slide
                sbody = ppt[soff + 8 : soff + 8 + srl]
                sblocks, used_refs = extract_sp_blocks(sbody, outline_texts=slwt_txts, is_notes=False)
        for idx_t, raw_t in enumerate(slwt_txts):
            if idx_t not in used_refs:
                ct = clean_ppt_text(raw_t)
                if ct and ct not in sblocks:
                    sblocks.append(ct)
        formatted_blocks: list[str] = []
        for blk in sblocks:
            blk_lines = blk.split("\n")
            if len(blk_lines) > 1:
                formatted_blocks.append("\n".join(f"- {ln}" for ln in blk_lines))
            else:
                formatted_blocks.append(blk)
        results.append((formatted_blocks, notes_by_slide_id.get(sid, "")))
    return results


def convert_presentation_to_markdown(
    input_path: str,
    output_path: str | None = None,
) -> str:
    """Convert a supported PowerPoint file to Markdown."""
    input_file = Path(input_path)
    if not input_file.exists():
        print(f"[ERROR] File not found: {input_path}")
        return ""

    suffix = input_file.suffix.lower()
    if suffix not in SUPPORTED_FORMATS:
        supported = ", ".join(sorted(SUPPORTED_FORMATS.keys()))
        print(f"[ERROR] Unsupported format: {suffix}")
        print(f"   Supported: {supported}")
        return ""

    print(f"[INFO] Converting {SUPPORTED_FORMATS[suffix]}: {input_file.name}")

    if output_path:
        out_file = Path(output_path)
    else:
        out_file = input_file.with_suffix(".md")

    out_file.parent.mkdir(parents=True, exist_ok=True)

    if suffix == ".ppt":
        try:
            legacy_slides = _extract_legacy_ppt_slides(input_file.read_bytes())
        except Exception as exc:
            print(f"[ERROR] Failed to parse legacy .ppt '{input_file.name}': {exc}", file=sys.stderr)
            return ""
        lines = [
            f"# {input_file.stem}",
            "",
            f"- Source: `{input_file.name}`",
            f"- Total slides: {len(legacy_slides)}",
            "",
        ]
        for slide_index, (blocks, notes_md) in enumerate(legacy_slides, 1):
            lines.append(f"## Slide {slide_index}")
            lines.append("")
            if blocks:
                lines.append("\n\n".join(blocks))
                lines.append("")
            else:
                lines.append("_No extractable text content._")
                lines.append("")
            if notes_md:
                lines.append("### Speaker Notes")
                lines.append("")
                lines.append(notes_md)
                lines.append("")
        markdown_content = "\n".join(lines).strip() + "\n"
        out_file.write_text(markdown_content, encoding="utf-8")
        print(f"[OK] Saved Markdown to: {out_file}")
        return markdown_content

    if not _HAS_PYTHON_PPTX:
        print(
            "[ERROR] python-pptx is required to convert Open XML PowerPoint files "
            f"({suffix}). Install with: pip install python-pptx",
            file=sys.stderr,
        )
        return ""

    asset_dir = out_file.parent / f"{out_file.stem}_files"
    _reset_generated_asset_dir(asset_dir)

    presentation = Presentation(str(input_file))
    lines = [
        f"# {input_file.stem}",
        "",
        f"- Source: `{input_file.name}`",
        f"- Total slides: {len(presentation.slides)}",
        "",
    ]

    image_count = 0
    image_ref_count = 0
    asset_dir_used = False
    image_manifest: list[dict[str, object]] = []
    asset_cache: dict[str, SavedPicture] = {}
    used_filenames: set[str] = set()

    for slide_index, slide in enumerate(presentation.slides, 1):
        lines.append(f"## Slide {slide_index}")
        lines.append("")

        blocks = []
        for item in iter_leaf_shapes(slide.shapes):
            shape = item.shape

            if getattr(shape, "has_table", False):
                table_md = table_to_markdown(shape.table)
                if table_md:
                    blocks.append(table_md)
                continue

            is_picture_shape = shape.shape_type in {
                MSO_SHAPE_TYPE.PICTURE,
                MSO_SHAPE_TYPE.LINKED_PICTURE,
            }
            has_shape_image = is_picture_shape or _image_part_for_shape(shape) is not None
            if has_shape_image:
                image_ref_count += 1
                next_image_index = image_count + 1
                asset_dir.mkdir(parents=True, exist_ok=True)
                saved_picture = save_picture(
                    shape,
                    asset_dir,
                    slide_index,
                    next_image_index,
                    asset_cache,
                    used_filenames,
                )
                if saved_picture is None:
                    if is_picture_shape:
                        blocks.append(f"> [Image] {getattr(shape, 'name', 'Picture')}")
                        continue
                else:
                    if saved_picture.is_new_asset:
                        image_count = next_image_index
                        image_manifest.append(saved_picture.manifest_entry)
                    asset_dir_used = True
                    blocks.append(
                        f"![Slide {slide_index} Image {image_ref_count}]"
                        f"({asset_dir.name}/{saved_picture.filename})"
                    )
                    if is_picture_shape:
                        continue

            if getattr(shape, "has_text_frame", False):
                text_md = text_frame_to_markdown(shape.text_frame, shape)
                if text_md:
                    blocks.append(text_md)
                    continue

            if getattr(shape, "has_chart", False):
                try:
                    blocks.append(chart_to_markdown(shape.chart, getattr(shape, "name", "Chart")))
                except (ValueError, AttributeError, KeyError):
                    blocks.append(f"> [Chart] {getattr(shape, 'name', 'Chart')}")

        if blocks:
            lines.append("\n\n".join(blocks))
            lines.append("")
        else:
            lines.append("_No extractable text content._")
            lines.append("")

        notes_md = extract_notes(slide)
        if notes_md:
            lines.append("### Speaker Notes")
            lines.append("")
            lines.append(notes_md)
            lines.append("")

    markdown_content = "\n".join(lines).strip() + "\n"
    out_file.write_text(markdown_content, encoding="utf-8")
    if image_manifest:
        (asset_dir / "image_manifest.json").write_text(
            json.dumps(image_manifest, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    print(f"[OK] Saved Markdown to: {out_file}")
    if asset_dir_used:
        media_files = [
            path for path in asset_dir.iterdir()
            if path.is_file() and path.name != "image_manifest.json"
        ]
        print(f"   Extracted {len(media_files)} image file(s) -> {asset_dir}")
        if image_ref_count != len(media_files):
            print(
                f"   Deduplicated {image_ref_count} image reference(s) "
                f"into {len(media_files)} asset file(s)"
            )
        print(f"   Wrote image manifest -> {asset_dir / 'image_manifest.json'}")

    return markdown_content


def process_directory(input_dir: str, output_dir: str | None = None) -> None:
    """Convert all supported PowerPoint files in a directory to Markdown."""
    input_path = Path(input_dir)

    if output_dir:
        output_path = Path(output_dir)
    else:
        output_path = input_path

    presentation_files = sorted(
        path for path in input_path.iterdir()
        if path.is_file() and path.suffix.lower() in SUPPORTED_FORMATS
    )

    print(f"Found {len(presentation_files)} PowerPoint files")

    for presentation_file in presentation_files:
        output_file = output_path / f"{presentation_file.stem}.md"
        print(f"Processing: {presentation_file.name}")
        result = convert_presentation_to_markdown(str(presentation_file), str(output_file))
        if not result:
            print(f"[WARN] Skipped failed file: {presentation_file.name}")


def main() -> None:
    """Run the CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Convert PowerPoint files to Markdown",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python ppt_to_md.py slides.pptx
  python ppt_to_md.py slides.pptx -o output.md
  python ppt_to_md.py ./decks
  python ppt_to_md.py ./decks -o ./markdown
  python ppt_to_md.py deck.ppsx -o notes/deck.md

Supported formats:
  .ppt  .pptx  .pptm  .ppsx  .ppsm  .potx  .potm

Legacy .ppt slide text and speaker notes (RT_Notes) are extracted directly from OLE2 streams without LibreOffice roundtrip conversion.
        """,
    )
    parser.add_argument("input", help="Input PowerPoint file or directory")
    parser.add_argument("-o", "--output", help="Output Markdown file or directory path")

    args = parser.parse_args()
    input_path = Path(args.input)

    if input_path.is_file():
        output = args.output or str(input_path.with_suffix(".md"))
        result = convert_presentation_to_markdown(str(input_path), output)
        sys.exit(0 if result else 1)
    if input_path.is_dir():
        process_directory(str(input_path), args.output)
        sys.exit(0)

    print(f"Error: File or directory not found: {args.input}")
    sys.exit(1)


if __name__ == "__main__":
    main()
