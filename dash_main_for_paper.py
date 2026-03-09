from __future__ import annotations

import argparse
import os
from pathlib import Path

os.environ.setdefault("MPLBACKEND", "Agg")

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from dash_paper_functions import Basics, run


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Python port of Dash_main_for paper.jl")
    parser.add_argument("--method", default="DASH", choices=["DASH", "F-SHARP", "IMPACT", "CSA", "PA", "GA"])
    parser.add_argument("--gen", type=int, default=300)
    parser.add_argument("--generation-size", type=int, default=50)
    parser.add_argument("--mutation-start", type=float, default=0.02)
    parser.add_argument("--mutation-end", type=float, default=0.01)
    parser.add_argument("--lambda-decay", type=float, default=10.0)
    parser.add_argument("--power", type=int, default=5)
    parser.add_argument("--iterations", type=int, default=10)
    parser.add_argument("--cycles", type=int, default=1)
    parser.add_argument("--t-meas", type=float, default=200e-6)
    parser.add_argument("--bg", type=int, default=0)
    parser.add_argument("--n", type=int, default=16)
    parser.add_argument("--infl", type=int, default=2)
    parser.add_argument("--f", type=float, default=0.3)
    parser.add_argument("--type-specimen", default="layer")
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument(
        "--output-dir",
        default=str(Path(__file__).resolve().parent / "artifacts" / "figures" / "ported_julia"),
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    np.random.seed(args.seed)

    basics = Basics(args.n, args.infl, type_specimen=args.type_specimen)
    run(
        basics,
        args.method,
        args.gen,
        args.generation_size,
        (args.mutation_start, args.mutation_end),
        args.lambda_decay,
        args.power,
        args.iterations,
        args.cycles,
        args.t_meas,
        args.bg,
        args.f,
    )

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    for figure_number in plt.get_fignums():
        plt.figure(figure_number)
        plt.savefig(output_dir / f"dash_main_for_paper_figure{figure_number}.png", dpi=200, bbox_inches="tight")
    print(f"Saved figures to {output_dir}")


if __name__ == "__main__":
    main()
