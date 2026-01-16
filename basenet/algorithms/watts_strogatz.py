from __future__ import annotations
from typing import Optional
from basenet.core.models import Node, Edge, Network
from basenet.core.validation import require_int, require_prob
from basenet.core.randomness import RNG


def generate(n: int, k: int, beta: float, seed: Optional[int] = None) -> Network:
    """Watts–Strogatz small-world model (undirected)."""
    require_int("n", n, minimum=4)
    require_int("k", k, minimum=2)
    require_prob("beta", beta)
    if k >= n:
        raise ValueError("k must be < n")
    if k % 2 != 0:
        raise ValueError("k must be even")

    rng = RNG(seed).instance()
    nodes = [Node(i, label=str(i)) for i in range(n)]
    edges_set = set()

    # ring lattice
    for i in range(n):
        for d in range(1, k // 2 + 1):
            j = (i + d) % n
            edges_set.add((min(i, j), max(i, j)))

    # rewire
    edges = list(edges_set)
    edges_set.clear()
    for (a, b) in edges:
        if rng.random() < beta:
            # rewire a -> new_b
            new_b = rng.randrange(n)
            while new_b == a or (min(a, new_b), max(a, new_b)) in edges_set:
                new_b = rng.randrange(n)
            edges_set.add((min(a, new_b), max(a, new_b)))
        else:
            edges_set.add((a, b))

    out = [Edge(a, b, None) for (a, b) in sorted(edges_set)]
    return Network(directed=False, nodes=nodes, edges=out)
