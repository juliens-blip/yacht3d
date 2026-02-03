from __future__ import annotations

import math
from pathlib import Path
from typing import Iterable, List, Optional, Tuple

import cv2
import numpy as np


def select_profile_image(image_paths: Iterable[Path]) -> Optional[Path]:
    best_score = -1.0
    best_path: Optional[Path] = None
    for path in image_paths:
        score = score_profile_image(path)
        if score > best_score:
            best_score = score
            best_path = path
    return best_path


def score_profile_image(image_path: Path) -> float:
    image = cv2.imread(str(image_path))
    if image is None:
        return -1.0

    height, width = image.shape[:2]
    if width < 500 or height < 200:
        return -1.0

    ratio = width / max(height, 1)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 40, 120)
    edge_density = float(np.mean(edges)) / 255.0
    detail = float(cv2.Laplacian(gray, cv2.CV_64F).var())

    score = ratio * 1.2 + edge_density * 4.0 + min(detail / 1000.0, 1.5)
    if ratio < 1.3:
        score -= 1.0
    return score


def extract_silhouette_curve(
    image_path: Path,
    points: int = 80,
    debug_path: Optional[Path] = None,
) -> List[Tuple[float, float]]:
    image = cv2.imread(str(image_path))
    if image is None:
        return []

    image = resize_to_max_width(image, 1600)
    mask = build_silhouette_mask(image)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        return []

    largest = max(contours, key=cv2.contourArea)
    if cv2.contourArea(largest) < 500:
        return []

    filled = np.zeros(mask.shape[:2], dtype=np.uint8)
    cv2.drawContours(filled, [largest], -1, 255, thickness=-1)

    x, y, w, h = cv2.boundingRect(largest)
    if w <= 0 or h <= 0:
        return []

    crop = filled[y : y + h, x : x + w]
    curve = silhouette_to_curve(crop, points)

    if debug_path:
        cv2.imwrite(str(debug_path), crop)

    return curve


def build_silhouette_mask(image: np.ndarray) -> np.ndarray:
    height, width = image.shape[:2]
    mask = np.zeros((height, width), np.uint8)
    rect = (
        int(width * 0.05),
        int(height * 0.2),
        int(width * 0.9),
        int(height * 0.6),
    )

    bgd_model = np.zeros((1, 65), np.float64)
    fgd_model = np.zeros((1, 65), np.float64)
    grab_mask = None
    try:
        cv2.grabCut(image, mask, rect, bgd_model, fgd_model, 4, cv2.GC_INIT_WITH_RECT)
        grab_mask = np.where(
            (mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0
        ).astype("uint8")
    except cv2.error:
        grab_mask = None

    if grab_mask is None or cv2.countNonZero(grab_mask) < 500:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        blur = cv2.GaussianBlur(gray, (5, 5), 0)
        edges = cv2.Canny(blur, 30, 100)
        edges = cv2.dilate(edges, np.ones((3, 3), np.uint8), iterations=2)
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
        return cv2.morphologyEx(edges, cv2.MORPH_CLOSE, kernel, iterations=2)

    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
    return cv2.morphologyEx(grab_mask, cv2.MORPH_CLOSE, kernel, iterations=2)


def build_silhouette_curve(
    image_paths: Iterable[Path],
    points: int = 80,
    debug_path: Optional[Path] = None,
) -> List[Tuple[float, float]]:
    selected = select_profile_image(image_paths)
    if not selected:
        return []
    return extract_silhouette_curve(selected, points=points, debug_path=debug_path)


def resize_to_max_width(image: np.ndarray, max_width: int) -> np.ndarray:
    height, width = image.shape[:2]
    if width <= max_width:
        return image
    scale = max_width / float(width)
    new_size = (max_width, int(math.ceil(height * scale)))
    return cv2.resize(image, new_size, interpolation=cv2.INTER_AREA)


def silhouette_to_curve(mask: np.ndarray, points: int) -> List[Tuple[float, float]]:
    height, width = mask.shape[:2]
    if width <= 1 or height <= 1:
        return []

    upper: List[Tuple[float, float]] = []
    lower: List[Tuple[float, float]] = []
    step = max(int(width / points), 1)

    for x in range(0, width, step):
        column = mask[:, x]
        ys = np.where(column > 0)[0]
        if ys.size == 0:
            continue
        y_min = int(ys.min())
        y_max = int(ys.max())
        x_norm = x / float(width - 1)
        top = 1.0 - (y_min / float(height - 1))
        bottom = 1.0 - (y_max / float(height - 1))
        upper.append((x_norm, top))
        lower.append((x_norm, bottom))

    if len(upper) < 4 or len(lower) < 4:
        return []

    upper = smooth_curve(upper, window=3)
    lower = smooth_curve(lower, window=3)
    return upper + list(reversed(lower))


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
