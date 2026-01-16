from __future__ import annotations
from typing import Optional
from basenet.core.models import Network
from basenet.algorithms import erdos_renyi, barabasi_albert, watts_strogatz


def generate(model: str, *, nodes: int, p: float, directed: bool, weighted: bool, seed: Optional[int],
             m: int = 2, k: int = 6, beta: float = 0.2) -> Network:
    model = model.lower().strip()
    if model in ("er", "erdos", "erdos_renyi", "erdos-renyi"):
        return erdos_renyi.generate(n=nodes, p=p, directed=directed, weighted=weighted, seed=seed)
    if model in ("ba", "barabasi", "barabasi_albert", "barabasi-albert"):
        return barabasi_albert.generate(n=nodes, m=m, seed=seed)
    if model in ("ws", "watts", "watts_strogatz", "watts-strogatz"):
        return watts_strogatz.generate(n=nodes, k=k, beta=beta, seed=seed)
    raise ValueError(f"Unknown model: {model}")
