from __future__ import annotations
from dataclasses import dataclass


@dataclass(frozen=True)
class AppConfig:
    model: str = "erdos_renyi"
    nodes: int = 24
    p: float = 0.15
    directed: bool = False
    weighted: bool = False
    layout: str = "circular"
    seed: int | None = None
