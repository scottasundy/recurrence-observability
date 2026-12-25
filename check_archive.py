"""Repeat the two HPP studies and run the three-dimensional table checks in isolation."""

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import shutil


def main():
    if not __debug__ or os.getenv("PYTHONOPTIMIZE"):
        raise RuntimeError("Enable assertions")
    with tempfile.TemporaryDirectory() as d:
        for name, scripts in [
            ("hpp", [("study", "results"), ("followup", "followup-results")]),
            ("lattice", [("verify", None)]),
        ]:
            root = Path(d) / name
            shutil.copytree(
                Path(__file__).resolve().parent / "experiments" / name, root
            )
            for script, record in scripts:
                out = subprocess.check_output(
                    [sys.executable, script + ".py"], cwd=root, text=True
                )
                if record:
                    assert (
                        out.splitlines()
                        == (root / (record + ".txt")).read_text().splitlines()
                    ), script
                print("PASS", name, script)


if __name__ == "__main__":
    main()
