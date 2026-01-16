from __future__ import annotations
from basenet.core.models import Network


def to_dot(net: Network) -> str:
    lines = []
    g = "digraph" if net.directed else "graph"
    connector = "->" if net.directed else "--"
    lines.append(f"{g} basenet {{")
    for n in net.nodes:
        lines.append(f'  {n.id} [label="{n.label or n.id}"];')
    for e in net.edges:
        if e.weight is None:
            lines.append(f"  {e.src} {connector} {e.dst};")
        else:
            lines.append(f'  {e.src} {connector} {e.dst} [label="{e.weight}"];')
    lines.append("}")
    return "\n".join(lines) + "\n"
