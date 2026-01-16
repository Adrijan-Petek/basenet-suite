from __future__ import annotations
from typing import Optional
from basenet.core.models import Node, Edge, Network
from basenet.core.validation import require_int, require_prob, require_range
from basenet.core.randomness import RNG


def generate(
    n: int,
    p: float,
    directed: bool = False,
    weighted: bool = False,
    seed: Optional[int] = None,
    w_min: float = 0.1,
    w_max: float = 1.0,
) -> Network:
    """Erdos–Renyi G(n,p) generator."""
    require_int("n", n, minimum=1)
    require_prob("p", p)
    if weighted:
        require_range("weight", w_min, w_max)

    rng = RNG(seed).instance()
    nodes = [Node(i, label=str(i)) for i in range(n)]
    edges: list[Edge] = []

    if directed:
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                if rng.random() < p:
                    w = round(rng.uniform(w_min, w_max), 4) if weighted else None
                    edges.append(Edge(i, j, w))
    else:
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < p:
                    w = round(rng.uniform(w_min, w_max), 4) if weighted else None
                    edges.append(Edge(i, j, w))

    return Network(directed=directed, nodes=nodes, edges=edges)
