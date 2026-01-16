from __future__ import annotations
from typing import Optional


def require_int(name: str, value: int, minimum: Optional[int] = None) -> None:
    if not isinstance(value, int):
        raise TypeError(f"{name} must be int")
    if minimum is not None and value < minimum:
        raise ValueError(f"{name} must be >= {minimum}")


def require_prob(name: str, value: float) -> None:
    if not (0.0 <= value <= 1.0):
        raise ValueError(f"{name} must be in [0, 1]")


def require_range(name: str, lo: float, hi: float) -> None:
    if lo > hi:
        raise ValueError(f"{name}: low must be <= high")
