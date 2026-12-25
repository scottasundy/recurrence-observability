"""Make sure the interactive release and documented examples match the model."""
import runpy
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def test_guide_matches_source():
    build = runpy.run_path(str(ROOT / "guide" / "build.py"))
    assert build["render"]() == (ROOT / "Explore-Recurrence.html").read_text(encoding="utf8")


def test_guide_survivors():
    events = runpy.run_path(str(ROOT / "src" / "events.py"))
    entries, pred, gaps, periods = events["build"]()
    values = entries % 512 // 64
    for tag, counts in [(values, (44, 44)), (values * 512 + gaps, (24, 2))]:
        for groups in events["partitions"](tag, pred):
            pass
        for state, count, period in zip([64, 5231], counts, [6, 26]):
            mask = groups == groups[np.searchsorted(entries, state)]
            assert mask.sum() == count
            expected = {6, 8, 20, 26, 34} if count == 44 else {period}
            assert set(periods[mask]) == expected
