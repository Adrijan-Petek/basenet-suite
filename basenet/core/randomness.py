from __future__ import annotations
import random
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class RNG:
    seed: Optional[int] = None

    def instance(self) -> random.Random:
        return random.Random(self.seed)
