from __future__ import annotations
from typing import Dict, Tuple, Optional
from basenet.core.randomness import RNG


def random_layout(n: int, width: int, height: int, seed: Optional[int] = None, padding: int = 30) -> Dict[int, Tuple[float, float]]:
    rng = RNG(seed).instance()
    coords = {}
    for i in range(n):
        x = rng.uniform(padding, max(padding + 1, width - padding))
        y = rng.uniform(padding, max(padding + 1, height - padding))
        coords[i] = (x, y)
    return coords
