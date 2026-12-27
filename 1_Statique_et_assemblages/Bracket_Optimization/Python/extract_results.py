"""Validate and normalize a COMSOL-exported metrics CSV.

COMSOL remains responsible for all finite-element calculations. This script
only checks and records values exported from the Results tables in COMSOL.
Expected input columns are: metric, value, unit. Empty values are retained as
missing; this module never fills them with estimates.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = {"metric", "value", "unit"}


def normalize_export(source: Path, destination: Path, source_status: str) -> None:
    frame = pd.read_csv(source)
    missing = REQUIRED_COLUMNS.difference(frame.columns)
    if missing:
        raise ValueError(f"COMSOL export is missing columns: {', '.join(sorted(missing))}")
    frame = frame[["metric", "value", "unit"]].copy()
    frame["metric"] = frame["metric"].astype("string").str.strip()
    frame["unit"] = frame["unit"].fillna("").astype("string").str.strip()
    frame["value"] = pd.to_numeric(frame["value"], errors="coerce")
    if frame["metric"].isna().any() or frame["metric"].eq("").any():
        raise ValueError("Every exported result row must have a metric name.")
    if frame["metric"].duplicated().any():
        duplicated = frame.loc[frame["metric"].duplicated(), "metric"].tolist()
        raise ValueError(f"Duplicate metric names in COMSOL export: {duplicated}")
    frame["source_status"] = source_status
    destination.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(destination, index=False)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="COMSOL Results table exported as CSV")
    parser.add_argument("destination", type=Path, help="Normalized metrics CSV")
    parser.add_argument("--source-status", required=True, help="How and when COMSOL confirmed this export")
    args = parser.parse_args()
    normalize_export(args.source, args.destination, args.source_status)
