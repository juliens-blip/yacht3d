import logging
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import pdfplumber
from pdf2image import convert_from_path
from pypdf import PdfReader


logger = logging.getLogger(__name__)

DECK_LABELS = {
    "lower deck": "lower_deck",
    "main deck": "main_deck",
    "upper deck": "upper_deck",
    "sun deck": "sun_deck",
}


def parse_brochure(
    pdf_path: Path,
    boat_id: str,
    plans_dir: Path,
    images_dir: Optional[Path] = None,
) -> Tuple[Dict, Dict[str, str], List[Path]]:
    """
    Parse brochure text and GA images to build boat_params and plan image URLs.

    Note: This is a deterministic parser for a known brochure layout.
    Replace the regex-based extraction with an AI model when ready.
    """
    full_text, page_texts = extract_text(pdf_path)
    boat_params = extract_specs(full_text)
    plans = extract_ga_images(pdf_path, boat_id, plans_dir, page_texts)
    marketing_images: List[Path] = []
    if images_dir:
        marketing_images = extract_marketing_images(pdf_path, boat_id, images_dir, page_texts)
    return boat_params, plans, marketing_images


def extract_text(pdf_path: Path) -> Tuple[str, List[str]]:
    page_texts: List[str] = []
    with pdfplumber.open(str(pdf_path)) as pdf:
        for page in pdf.pages:
            page_texts.append(page.extract_text() or "")
    full_text = "\n".join(page_texts)
    return full_text, page_texts


def extract_specs(text: str) -> Dict:
    lowered = text.lower()
    boat_params = {
        "model_name": infer_model_name(text),
        "loa_m": extract_metric_value(text, [r"\bloa\b", r"length overall"]),
        "beam_m": extract_metric_value(text, [r"\bbeam\b", r"width", r"breadth"]),
        "draft_m": extract_metric_value(text, [r"\bdraft\b", r"\bdraught\b"]),
        "decks": extract_int_value(text, [r"\bdecks?\b", r"number of decks"]),
        "has_aft_pool": bool(re.search(r"(aft.*pool|pool.*aft)", lowered)),
        "has_bow_jacuzzi": bool(re.search(r"(bow.*jacuzzi|jacuzzi.*bow)", lowered)),
        "has_side_balcony": bool(re.search(r"(side.*balcony|balcony.*side)", lowered)),
        "style": infer_style(lowered),
    }

    return boat_params


def infer_model_name(text: str) -> str:
    match = re.search(r"\b([A-Z]{2,}\s*\d{2,})\b", text)
    if match:
        return match.group(1).replace(" ", "")
    return "unknown_model"


def infer_style(text_lower: str) -> str:
    if "explorer" in text_lower:
        return "modern_explorer"
    if "sport" in text_lower:
        return "sport"
    return "modern_explorer"


def extract_metric_value(text: str, keywords: List[str]) -> float:
    for keyword in keywords:
        # Pattern 1: value in parentheses like "LOA: 134' 3\" (40.92m)"
        pattern1 = rf"{keyword}[^(]*\(([\d.,]+)\s*m\)"
        match = re.search(pattern1, text, re.IGNORECASE)
        if match:
            return normalize_number(match.group(1))

        # Pattern 2: direct value like "Length: 40.94m"
        pattern2 = rf"{keyword}\s*[:\-]?\s*([\d.,]+)\s*m"
        match = re.search(pattern2, text, re.IGNORECASE)
        if match:
            return normalize_number(match.group(1))
    return 0.0


def extract_int_value(text: str, keywords: List[str]) -> int:
    for keyword in keywords:
        pattern = rf"{keyword}\s*[:\-]?\s*(\d+)"
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return int(match.group(1))
    return 0


def normalize_number(value: str) -> float:
    return float(value.replace(",", "."))


def extract_ga_images(
    pdf_path: Path,
    boat_id: str,
    plans_dir: Path,
    page_texts: List[str],
) -> Dict[str, str]:
    plans: Dict[str, str] = {}
    page_numbers = find_ga_pages(pdf_path, page_texts)
    for page_index in page_numbers:
        deck_key = detect_deck_label(page_texts[page_index], page_index)
        filename = f"{boat_id}_{deck_key}.png"
        output_path = plans_dir / filename
        try:
            images = convert_from_path(
                str(pdf_path), first_page=page_index + 1, last_page=page_index + 1
            )
            if images:
                images[0].save(str(output_path), "PNG")
                plans[deck_key] = f"/plans/{filename}"
        except Exception as exc:
            logger.warning("Failed to extract GA image for page %s: %s", page_index, exc)
    return plans


def extract_marketing_images(
    pdf_path: Path,
    boat_id: str,
    images_dir: Path,
    page_texts: Optional[List[str]] = None,
    max_pages: int = 6,
) -> List[Path]:
    images_dir.mkdir(parents=True, exist_ok=True)
    if page_texts is None:
        _, page_texts = extract_text(pdf_path)

    candidates = [
        index
        for index, text in enumerate(page_texts)
        if len((text or "").strip()) < 250 and "general arrangement" not in text.lower()
    ]
    if not candidates:
        candidates = list(range(min(len(page_texts), max_pages)))

    results: List[Path] = []
    for page_index in candidates[:max_pages]:
        filename = f"{boat_id}_img_{page_index + 1}.png"
        output_path = images_dir / filename
        try:
            images = convert_from_path(
                str(pdf_path),
                first_page=page_index + 1,
                last_page=page_index + 1,
                dpi=150,
            )
            if images:
                images[0].save(str(output_path), "PNG")
                results.append(output_path)
        except Exception as exc:
            logger.warning("Failed to extract marketing image for page %s: %s", page_index, exc)
    return results


def find_ga_pages(pdf_path: Path, page_texts: List[str]) -> List[int]:
    ga_pages = [
        index
        for index, text in enumerate(page_texts)
        if "general arrangement" in text.lower()
    ]
    if ga_pages:
        return ga_pages

    reader = PdfReader(str(pdf_path))
    total_pages = len(reader.pages)
    start = max(0, total_pages - 4)
    return list(range(start, total_pages))


def detect_deck_label(page_text: str, page_index: int) -> str:
    lowered = page_text.lower()
    for label, key in DECK_LABELS.items():
        if label in lowered:
            return key
    return f"deck_{page_index + 1}"
