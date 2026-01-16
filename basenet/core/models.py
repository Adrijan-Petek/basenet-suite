from __future__ import annotations
from dataclasses import dataclass, asdict
from typing import Any, Dict, List, Optional


@dataclass(frozen=True)
class Node:
    id: int
    label: str = ""

    def to_dict(self) -> Dict[str, Any]:
        d = asdict(self)
        if not d["label"]:
            d.pop("label", None)
        return d


@dataclass(frozen=True)
class Edge:
    src: int
    dst: int
    weight: Optional[float] = None

    def to_dict(self) -> Dict[str, Any]:
        d = asdict(self)
        if d["weight"] is None:
            d.pop("weight", None)
        return d


@dataclass(frozen=True)
class Network:
    directed: bool
    nodes: List[Node]
    edges: List[Edge]

    def to_dict(self) -> Dict[str, Any]:
        return {
            "directed": self.directed,
            "nodes": [n.to_dict() for n in self.nodes],
            "edges": [e.to_dict() for e in self.edges],
        }
