#!/usr/bin/env python3
import contextlib
import io
import os
import runpy
import sys
from pathlib import Path

os.environ.setdefault("MPLBACKEND", "Agg")

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

REPO_DIR = Path(__file__).resolve().parents[1]
ARTIFACT_DIR = REPO_DIR / "artifacts" / "figures" / "python"
ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)

if not hasattr(np, "int"):
    np.int = int  # type: ignore[attr-defined]

stdout_buffer = io.StringIO()
stderr_buffer = io.StringIO()

with contextlib.redirect_stdout(stdout_buffer), contextlib.redirect_stderr(stderr_buffer):
    runpy.run_path(
        str(REPO_DIR / "DASH_simulation.py"),
        init_globals={"np": np},
        run_name="__main__",
    )

sys.stdout.write(stdout_buffer.getvalue())
sys.stderr.write(stderr_buffer.getvalue())

figure_numbers = plt.get_fignums()
if not figure_numbers:
    raise RuntimeError("DASH_simulation.py did not create any matplotlib figures")

for figure_number in figure_numbers:
    plt.figure(figure_number)
    plt.savefig(ARTIFACT_DIR / f"DASH_simulation_figure{figure_number}.png", dpi=200, bbox_inches="tight")
