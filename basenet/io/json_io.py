from __future__ import annotations
import json
from typing import Any, Dict
from basenet.core.models import Network


def dumps(net: Network, indent: int = 2) -> str:
    return json.dumps(net.to_dict(), indent=indent)


def dump(net: Network, path: str, indent: int = 2) -> None:
    with open(path, "w", encoding="utf-8") as f:
        f.write(dumps(net, indent=indent) + "\n")


def loads(s: str) -> Dict[str, Any]:
    return json.loads(s)
