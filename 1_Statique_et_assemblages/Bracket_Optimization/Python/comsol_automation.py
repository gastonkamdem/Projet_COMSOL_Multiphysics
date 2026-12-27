"""Run an existing COMSOL MPH study in batch mode.

COMSOL performs the finite-element solve. This Python wrapper only starts the
COMSOL batch executable; it does not calculate the structural model itself.
COMSOL Multiphysics 6.4 batch syntax documented by COMSOL uses `batch`,
`-inputfile`, `-outputfile`, and `-study <tag>`.
"""

from __future__ import annotations

import os
import subprocess
from pathlib import Path


DEFAULT_COMSOL_EXE = Path(
    r"C:\Program Files\COMSOL\COMSOLv2027\Multiphysics\bin\win64\comsol.exe"
)


def run_stationary(
    model_file: Path,
    output_file: Path,
    study_tag: str = "std1",
    comsol_exe: Path | None = None,
) -> Path:
    executable = comsol_exe or Path(os.environ.get("COMSOL_EXE", DEFAULT_COMSOL_EXE))
    if not executable.is_file():
        raise FileNotFoundError(
            f"COMSOL executable not found at {executable}; set COMSOL_EXE to the installed COMSOL command."
        )
    if not model_file.is_file():
        raise FileNotFoundError(f"Input MPH file not found: {model_file}")
    output_file.parent.mkdir(parents=True, exist_ok=True)
    batch_log = output_file.with_suffix(".batch.log")
    command = [
        str(executable),
        "batch",
        "-inputfile",
        str(model_file.resolve()),
        "-study",
        study_tag,
        "-outputfile",
        str(output_file.resolve()),
        "-batchlog",
        str(batch_log.resolve()),
    ]
    subprocess.run(command, check=True)
    if not output_file.is_file():
        raise RuntimeError(f"COMSOL batch returned without creating {output_file}")
    return output_file
