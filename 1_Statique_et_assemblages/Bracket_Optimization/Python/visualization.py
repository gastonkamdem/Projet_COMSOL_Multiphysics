"""Create labelled comparison figures from the COMSOL-derived comparison CSV."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


DISPLAY_NAMES = {
    "maximum_von_mises": "Maximum von Mises stress",
    "maximum_displacement": "Maximum displacement",
    "maximum_equivalent_strain": "Maximum equivalent strain",
    "maximum_principal_stress": "Maximum principal stress",
    "mass": "Mass",
    "safety_factor": "Safety factor",
}


def plot_comparison(comparison_csv: Path, output_png: Path) -> None:
    frame = pd.read_csv(comparison_csv)
    available = frame.dropna(subset=["initial_value", "optimized_value"])
    if available.empty:
        raise ValueError("No metrics contain both initial and optimized COMSOL values.")

    count = len(available)
    figure, axes = plt.subplots(1, count, figsize=(7 * count, 5), squeeze=False)
    colors = {"Initial design": "#245b87", "Reinforced candidate": "#23a6a1"}

    for axis, (_, row) in zip(axes[0], available.iterrows(), strict=True):
        values = [row["initial_value"], row["optimized_value"]]
        bars = axis.bar(list(colors), values, color=list(colors.values()), width=0.62)
        metric = str(row["metric"])
        title = DISPLAY_NAMES.get(metric, metric.replace("_", " ").title())
        unit = str(row["unit"])
        reduction = row["reduction_percent"]
        change_text = "reduction not available" if pd.isna(reduction) else f"reduction {float(reduction):.2f}%"
        axis.set_title(f"{title}\n{change_text}", fontsize=12, weight="bold")
        axis.set_ylabel(unit)
        axis.grid(axis="y", alpha=0.25)
        axis.set_axisbelow(True)
        axis.tick_params(axis="x", labelrotation=10)
        for bar, value in zip(bars, values, strict=True):
            axis.annotate(
                f"{float(value):.5g} {unit}",
                (bar.get_x() + bar.get_width() / 2, bar.get_height()),
                xytext=(0, 5),
                textcoords="offset points",
                ha="center",
                va="bottom",
                fontsize=10,
            )
    figure.suptitle("COMSOL stationary results — initial vs reinforced candidate", fontsize=16, weight="bold")
    figure.legend(list(colors), loc="lower center", ncol=2, frameon=False)
    figure.text(
        0.5,
        0.015,
        "Measured in a previously confirmed COMSOL run; current rerun and mesh convergence are pending.",
        ha="center",
        fontsize=9,
        color="#53677d",
    )
    figure.tight_layout(rect=(0.02, 0.08, 0.98, 0.90))
    output_png.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(output_png, dpi=220, bbox_inches="tight")
    plt.close(figure)
