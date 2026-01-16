from __future__ import annotations
import math
from typing import Dict, Tuple


def circular_layout(n: int, width: int, height: int, padding: int = 40) -> Dict[int, Tuple[float, float]]:
    cx, cy = width / 2, height / 2
    r = max(10.0, min(width, height) / 2 - padding)
    coords = {}
    for i in range(n):
        ang = 2 * math.pi * i / max(1, n)
        coords[i] = (cx + r * math.cos(ang), cy + r * math.sin(ang))
    return coords
