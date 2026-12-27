"""Compare COMSOL-exported initial and reinforced bracket results."""

from __future__ import annotations

import argparse
from pathlib import Path

from comparison import build_comparison
from visualization import plot_comparison


ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--initial",
        type=Path,
        default=ROOT / "Data" / "Initial" / "metrics.csv",
        help="Normalized metrics exported from the initial COMSOL model.",
    )
    parser.add_argument(
        "--optimized",
        type=Path,
        default=ROOT / "Data" / "Optimized" / "metrics.csv",
        help="Normalized metrics exported from the reinforced COMSOL candidate.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "Results" / "Comparison" / "comparison.csv",
    )
    parser.add_argument(
        "--figure",
        type=Path,
        default=ROOT / "Figures" / "metrics_comparison.png",
    )
    args = parser.parse_args()
    comparison = build_comparison(args.initial, args.optimized, args.output)
    plot_comparison(args.output, args.figure)
    print(f"Wrote {len(comparison)} comparison rows to {args.output}")
    print(f"Wrote comparison figure to {args.figure}")


if __name__ == "__main__":
    main()
