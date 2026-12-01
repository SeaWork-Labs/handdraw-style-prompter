"""Canonical paths for numbered style-generation assets (flattened: all under images/)."""
from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
IMAGE_ROOT = ROOT / "images"


def number_value(number: str | int) -> int:
    value = int(number)
    if value < 1:
        raise ValueError("Style number must be positive.")
    return value


def asset_dir(number: str | int) -> Path:
    return IMAGE_ROOT


def single_path(number: str | int) -> Path:
    return IMAGE_ROOT / f"{number_value(number):03}.webp"


def grid_path(number: str | int) -> Path:
    return IMAGE_ROOT / f"{number_value(number):03}_grid.webp"
