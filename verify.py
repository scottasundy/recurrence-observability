"""Rebuild into temporary storage. Never rewrite committed outputs in a test."""

import argparse
import csv
import math
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FILES = {
    "measure": [
        "records",
        "protocols",
        "memory_witness",
        "witness",
        "information",
        "class_sizes",
    ],
    "independent": ["identification", "witness-traces"],
    "transient": ["transient"],
    "waves": ["frequencies"],
    "speeds": ["speeds"],
}
DECIMALS = {
    "protocols": {7, 8},
    "information": {2, 3},
    "frequencies": {1, 2, 3, 4},
    "speeds": {3},
}


def check(name, folder):
    def read(root):
        with (root / (name + ".csv")).open(encoding="utf-8", newline="") as f:
            return list(csv.reader(f))

    ref = read(ROOT / "data")
    got = read(folder)
    assert len(ref) == len(got) and got[0] == ref[0], name
    for i, (a, b) in enumerate(zip(ref[1:], got[1:]), 2):
        assert len(a) == len(b) == len(ref[0]), (name, i)
        for j, (left, right) in enumerate(zip(a, b)):
            if j in DECIMALS.get(name, set()):
                tol = 1e-8 if name == "frequencies" and j >= 3 else 1.0e-10
                assert math.isclose(
                    float(left), float(right), rel_tol=1.0e-9, abs_tol=tol
                ), (name, i, j)
            else:
                assert left == right, (name, i, j)
    print("PASS", name, len(ref) - 1, "rows", flush=True)


def main():
    if not __debug__ or os.getenv("PYTHONOPTIMIZE"):
        raise RuntimeError("Enable Python assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out", type=Path, help="Retain regenerated data in a new directory"
    )
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        if args.out:
            folder = args.out.resolve()
            folder.mkdir(parents=True, exist_ok=False)
        for script, tables in FILES.items():
            subprocess.run(
                [sys.executable, str(ROOT / "src" / (script + ".py"))],
                cwd=folder,
                check=True,
                env={**os.environ, "OPENBLAS_NUM_THREADS": "1"},
            )
            for name in tables:
                check(name, folder)
        assert {p.name for p in folder.glob("*.csv")} == {
            p.name for p in (ROOT / "data").glob("*.csv")
        }


if __name__ == "__main__":
    main()
