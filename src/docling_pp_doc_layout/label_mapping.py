"""Mapping from PP-DocLayout-V3 label names to docling DocItemLabel values.

Every label produced here must exist in
``docling.utils.layout_postprocessor.LayoutPostprocessor.CONFIDENCE_THRESHOLDS``
so that the postprocessor can apply confidence filtering without a ``KeyError``.
"""

from __future__ import annotations

from docling_core.types.doc import DocItemLabel

LABEL_MAP: dict[str, DocItemLabel] = {
    "abstract": DocItemLabel.TEXT,
    "algorithm": DocItemLabel.CODE,
    "aside_text": DocItemLabel.PAGE_FOOTER,        # changed: furniture
    "chart": DocItemLabel.PICTURE,                  # no CHART in this docling version
    "content": DocItemLabel.DOCUMENT_INDEX,         # changed: TOC blocks
    "display_formula": DocItemLabel.FORMULA,        # new
    "doc_title": DocItemLabel.TITLE,
    "figure_title": DocItemLabel.CAPTION,
    "footer": DocItemLabel.PAGE_FOOTER,
    "footer_image": DocItemLabel.PICTURE,           # new
    "footnote": DocItemLabel.FOOTNOTE,
    "formula_number": DocItemLabel.TEXT,
    "header": DocItemLabel.PAGE_HEADER,
    "header_image": DocItemLabel.PICTURE,           # new
    "image": DocItemLabel.PICTURE,
    "inline_formula": DocItemLabel.FORMULA,         # new
    "number": DocItemLabel.PAGE_FOOTER,             # changed: page numbers are furniture
    "paragraph_title": DocItemLabel.SECTION_HEADER,
    "reference": DocItemLabel.LIST_ITEM,            # changed: bibliography entries
    "reference_content": DocItemLabel.LIST_ITEM,    # changed
    "seal": DocItemLabel.PICTURE,
    "table": DocItemLabel.TABLE,
    "text": DocItemLabel.TEXT,
    "vertical_text": DocItemLabel.TEXT,             # new
    "vision_footnote": DocItemLabel.FOOTNOTE,
}