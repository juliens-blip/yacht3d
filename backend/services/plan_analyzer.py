from __future__ import annotations

from pathlib import Path
from typing import Iterable, List, Optional, Tuple

import cv2
import numpy as np


def build_width_profile(
    image_paths: Iterable[Path],
    points: int = 80,
    debug_path: Optional[Path] = None,
) -> List[Tuple[float, float]]:
    selected = select_top_view_plan(image_paths)
    if not selected:
        return []
    return extract_width_profile(selected, points=points, debug_path=debug_path)


def select_top_view_plan(image_paths: Iterable[Path]) -> Optional[Path]:
    best_score = -1.0
    best_path: Optional[Path] = None
    for path in image_paths:
        score = score_plan_image(path)
        if score > best_score:
            best_score = score
            best_path = path
    return best_path


def score_plan_image(image_path: Path) -> float:
    image = cv2.imread(str(image_path))
    if image is None:
        return -1.0

    height, width = image.shape[:2]
    if width < 400 or height < 200:
        return -1.0

    if height > width:
        image = cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)
        height, width = image.shape[:2]

    ratio = width / max(height, 1)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 40, 140)
    edge_density = float(np.mean(edges)) / 255.0

    mask = build_plan_mask(gray)
    contour_area_ratio = largest_contour_ratio(mask)

    score = ratio * 1.5 + edge_density * 2.0 + contour_area_ratio * 2.5
    if ratio < 1.4:
        score -= 1.0
    return score


def extract_width_profile(
    image_path: Path,
    points: int = 80,
    debug_path: Optional[Path] = None,
) -> List[Tuple[float, float]]:
    image = cv2.imread(str(image_path))
    if image is None:
        return []

    if image.shape[0] > image.shape[1]:
        image = cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    mask = build_plan_mask(gray)

    contour = largest_contour(mask)
    if contour is None:
        return []

    filled = np.zeros_like(gray)
    cv2.drawContours(filled, [contour], -1, 255, thickness=-1)

    x, y, w, h = cv2.boundingRect(contour)
    if w <= 0 or h <= 0:
        return []

    crop = filled[y : y + h, x : x + w]
    profile = width_profile_from_mask(crop, points=points)

    if debug_path:
        cv2.imwrite(str(debug_path), crop)

    return profile


def build_plan_mask(gray: np.ndarray) -> np.ndarray:
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    _, thresh = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    closed = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel, iterations=2)
    return closed


def largest_contour(mask: np.ndarray) -> Optional[np.ndarray]:
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        return None
    largest = max(contours, key=cv2.contourArea)
    if cv2.contourArea(largest) < 500:
        return None
    return largest


def largest_contour_ratio(mask: np.ndarray) -> float:
    contour = largest_contour(mask)
    if contour is None:
        return 0.0
    area = cv2.contourArea(contour)
    total = float(mask.shape[0] * mask.shape[1])
    return min(area / max(total, 1.0), 1.0)


def width_profile_from_mask(mask: np.ndarray, points: int) -> List[Tuple[float, float]]:
    height, width = mask.shape[:2]
    if width <= 1 or height <= 1:
        return []

    step = max(int(width / points), 1)
    samples: List[Tuple[float, float]] = []
    widths: List[int] = []

    for x in range(0, width, step):
        column = mask[:, x]
        ys = np.where(column > 0)[0]
        if ys.size == 0:
            continue
        y_min = int(ys.min())
        y_max = int(ys.max())
        width_px = y_max - y_min
        widths.append(width_px)
        x_norm = x / float(width - 1)
        samples.append((x_norm, width_px))

    if len(samples) < 4 or not widths:
        return []

    max_width = max(widths)
    normalized = [(x, width / max(max_width, 1)) for x, width in samples]
    return smooth_curve(normalized, window=3)


def smooth_curve(points: List[Tuple[float, float]], window: int = 3) -> List[Tuple[float, float]]:
    if window <= 1 or len(points) < window:
        return points

    smoothed: List[Tuple[float, float]] = []
    radius = window // 2
    for i, (x, y) in enumerate(points):
        start = max(i - radius, 0)
        end = min(i + radius + 1, len(points))
        window_points = points[start:end]
        avg_y = sum(p[1] for p in window_points) / len(window_points)
        smoothed.append((x, avg_y))
    return smoothed
