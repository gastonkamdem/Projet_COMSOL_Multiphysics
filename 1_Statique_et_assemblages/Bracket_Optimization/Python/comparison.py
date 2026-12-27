"""Compare initial and optimized metrics exported from COMSOL."""

from __future__ import annotations

from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = {"metric", "value", "unit", "source_status"}


def _read_metrics(path: Path) -> pd.DataFrame:
    frame = pd.read_csv(path)
    missing = REQUIRED_COLUMNS.difference(frame.columns)
    if missing:
        raise ValueError(f"{path} is missing columns: {', '.join(sorted(missing))}")
    if frame["metric"].duplicated().any():
        raise ValueError(f"Duplicate metric names in {path}.")
    frame["value"] = pd.to_numeric(frame["value"], errors="coerce")
    return frame.set_index("metric")


def build_comparison(initial_file: Path, optimized_file: Path, output_file: Path) -> pd.DataFrame:
    initial = _read_metrics(initial_file)
    optimized = _read_metrics(optimized_file)
    rows: list[dict[str, object]] = []

    for metric in sorted(set(initial.index) | set(optimized.index)):
        irow = initial.loc[metric] if metric in initial.index else None
        orow = optimized.loc[metric] if metric in optimized.index else None
        initial_value = None if irow is None or pd.isna(irow["value"]) else float(irow["value"])
        optimized_value = None if orow is None or pd.isna(orow["value"]) else float(orow["value"])
        initial_unit = "" if irow is None else str(irow["unit"])
        optimized_unit = "" if orow is None else str(orow["unit"])
        if initial_unit and optimized_unit and initial_unit != optimized_unit:
            raise ValueError(f"Unit mismatch for {metric}: {initial_unit} vs {optimized_unit}")
        unit = initial_unit or optimized_unit
        reduction = None
        if initial_value is not None and optimized_value is not None and initial_value != 0:
            reduction = (initial_value - optimized_value) / abs(initial_value) * 100.0
        statuses = []
        if irow is not None and pd.notna(irow["source_status"]):
            statuses.append(f"initial: {irow['source_status']}")
        if orow is not None and pd.notna(orow["source_status"]):
            statuses.append(f"optimized: {orow['source_status']}")
        rows.append(
            {
                "metric": metric,
                "initial_value": initial_value,
                "optimized_value": optimized_value,
                "unit": unit,
                "reduction_percent": reduction,
                "source_status": " | ".join(statuses),
            }
        )

    result = pd.DataFrame(rows)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(output_file, index=False)
    return result
