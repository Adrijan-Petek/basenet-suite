from __future__ import annotations
import argparse
from basenet.app.dispatch import generate
from basenet.io.json_io import dumps, dump
from basenet.io.dot_io import to_dot
from basenet.utils.logging import configure


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="basenet", description="BaseNet Suite: random network generator")
    p.add_argument("--model", choices=["erdos_renyi", "barabasi_albert", "watts_strogatz"], default="erdos_renyi")
    p.add_argument("--nodes", type=int, default=24)
    p.add_argument("--p", type=float, default=0.15, help="Erdos–Renyi edge probability (used for erdos_renyi)")
    p.add_argument("--directed", action="store_true", help="Directed edges (erdos_renyi only)")
    p.add_argument("--weighted", action="store_true", help="Random edge weights (erdos_renyi only)")
    p.add_argument("--seed", type=int, default=None)
    p.add_argument("--format", choices=["json", "dot"], default="json")
    p.add_argument("--out", type=str, default="", help="Write output to file instead of stdout")
    p.add_argument("--log-level", type=str, default="INFO")
    # Model-specific knobs
    p.add_argument("--m", type=int, default=2, help="BA: edges per new node")
    p.add_argument("--k", type=int, default=6, help="WS: nearest neighbors (even)")
    p.add_argument("--beta", type=float, default=0.2, help="WS: rewiring probability")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    configure(args.log_level)

    net = generate(
        args.model,
        nodes=args.nodes,
        p=args.p,
        directed=args.directed,
        weighted=args.weighted,
        seed=args.seed,
        m=args.m,
        k=args.k,
        beta=args.beta,
    )

    if args.format == "dot":
        payload = to_dot(net)
        if args.out:
            with open(args.out, "w", encoding="utf-8") as f:
                f.write(payload)
        else:
            print(payload, end="")
        return 0

    payload = dumps(net, indent=2)
    if args.out:
        dump(net, args.out, indent=2)
    else:
        print(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
