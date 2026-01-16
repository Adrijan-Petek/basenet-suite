from __future__ import annotations
from typing import Optional
import random
from basenet.core.models import Node, Edge, Network
from basenet.core.validation import require_int
from basenet.core.randomness import RNG


def generate(n: int, m: int, seed: Optional[int] = None) -> Network:
    """Barabási–Albert preferential attachment model.
    Creates an undirected graph with n nodes, adding each node with m edges.
    """
    require_int("n", n, minimum=2)
    require_int("m", m, minimum=1)
    if m >= n:
        raise ValueError("m must be < n")

    rng = RNG(seed).instance()
    nodes = [Node(i, label=str(i)) for i in range(n)]
    edges: list[Edge] = []

    # start with a fully connected seed of size m+1
    seed_size = m + 1
    degree = [0] * n
    for i in range(seed_size):
        for j in range(i + 1, seed_size):
            edges.append(Edge(i, j, None))
            degree[i] += 1
            degree[j] += 1

    # helper list for preferential attachment
    targets = []
    for i in range(seed_size):
        targets.extend([i] * degree[i])

    for new in range(seed_size, n):
        chosen = set()
        while len(chosen) < m:
            chosen.add(rng.choice(targets))
        for t in chosen:
            edges.append(Edge(new, t, None))
            degree[new] += 1
            degree[t] += 1
        # update targets
        targets.extend([new] * degree[new])
        for t in chosen:
            targets.append(t)

    return Network(directed=False, nodes=nodes, edges=edges)
