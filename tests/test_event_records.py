"""Invariants and short certificates independent of the long refinement calculation."""

import csv
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from events import build
from independent import primitive, step
from waves import omega

sys.path.pop(0)


def rows(name):
    with (ROOT / "data" / f"{name}.csv").open() as f:
        return list(csv.DictReader(f))


def test_two_period_certificate():
    expected = [1, 0, 7, 0]
    for start, period in [(64, 6), (5231, 26)]:
        state = divmod(start, 512)
        observations = []
        for n in range(period):
            p, x = state
            if p // 64 != x // 64:
                observations.append(x // 64)
            state = step(p, x)
            assert (state == divmod(start, 512)) == (n == period - 1)
        assert primitive(observations) == expected


def test_87_event_lower_bound():
    cert = rows("memory_witness")
    assert len(cert) == 2

    def inverse(p, x):
        # For the centered evolution, swapping the slices undoes a step.
        return step(x, p)[::-1]

    for r in cert:
        state = divmod(int(r["entry"]), 512)
        a = state
        seq = []
        for _ in range(5000):
            if a[0] // 64 != a[1] // 64:
                seq.append(str(a[1] // 64))
            if len(seq) == 87:
                break
            a = inverse(*a)
        assert "".join(seq[::-1]) == r["history_oldest_first"]
        a = step(*state)
        while a[0] // 64 == a[1] // 64:
            a = step(*a)
        assert a[1] // 64 == int(r["next_site0"])
    assert cert[0]["history_oldest_first"] == cert[1]["history_oldest_first"]
    assert cert[0]["next_site0"] != cert[1]["next_site0"]


def test_site_exchange_bound():
    E, _, _, _ = build()

    def same(x):
        return x % 8 == (x // 8) % 8

    assert np.count_nonzero(same(E) & same(E // 512)) == 3584
    assert int(rows("protocols")[0]["exact_state"]) <= 3584


def test_hpp_transients():
    a = rows("transient")
    assert len(a) == 6
    assert all(int(r["transient_starts"]) == 0 for r in a if r["defect"] == "False")
    assert sum(int(r["transient_starts"]) for r in a) == 11224
    assert sum(int(r["repeated_density_strictly_before_cycle"]) for r in a) == 1025


def test_counts_information_and_bounds():
    for r in rows("protocols"):
        a = [
            (int(x["class_size"]), int(x["number_of_classes"]))
            for x in rows("class_sizes")
            if x["protocol"] == r["protocol"]
        ]
        assert sum(x * n for x, n in a) == 229376
        assert sum(n for _, n in a) == int(r["classes"])
        assert sum(n for x, n in a if x == 1) == int(r["exact_state"])
        h = sum(x * n * math.log2(x) for x, n in a) / 229376
        assert math.isclose(h, float(r["state_bits_left"]), abs_tol=1e-9)
        assert (
            abs(int(r["classes"]) / 229376 - float(r["best_state_probability"])) < 1e-9
        )


def test_nonplanar_measurement():
    for k in [(0, 0.3, 0.8), (0.8, 0, 0.3), (0.3, 0.8, 0)]:
        assert abs(omega("face", k, 32) - omega("cube", k, 32)) < 1e-13
    k = (0.5, 0.7, 0.8)
    assert omega("cube", k, 32) > omega("face", k, 32)


def test_rounding_certificate_for_every_local_input():
    """Integer intervals enclose the kick. No half-integer tie can change the graph."""
    from fractions import Fraction as Q
    from itertools import product
    from math import sin, pi

    # Decimal rational enclosures for 1/sqrt(2) and pi.
    a = Q(70710678, 10**8)
    b = a + Q(1, 10**8)
    assert 2 * a * a < 1 < 2 * b * b
    low, high = Q(314159265, 10**8), Q(314159266, 10**8)
    exact = [(0, 0), (a, b), (1, 1), (a, b), (0, 0), (-b, -a), (-1, -1), (-b, -a)]
    for left, x, right in product(range(8), repeat=3):
        terms = [(1, left - x), (1, right - x), (-Q(1, 16), x), (-Q(1, 16), 2 * x)]
        lo = hi = Q(0)
        for coeff, j in terms:
            values = [coeff * t for t in exact[j % 8]]
            lo += min(values)
            hi += max(values)
        ends = [Q(36, 25) * u / v for u in (lo, hi) for v in (low, high)]
        measured = round(1.44 / pi * sum(float(c) * sin(j * pi / 4) for c, j in terms))
        assert min(ends) > measured - Q(1, 2) and max(ends) < measured + Q(1, 2)


def test_equal_budget_sensors():
    """Build the last 72 readings for both protocols using ordered pair refinement."""
    e, pred, _, period = build()
    center = (e // 64) % 8
    left = (e // 8) % 8 >= 4
    right = e % 8 >= 4
    for flag, expected in [(left, (203423, 218224)), (left ^ right, (3004, 224160))]:
        token = 2 * center + flag
        assert np.all(np.bincount(token) == 14336)
        prefix = token
        for _ in range(71):
            prefix = np.unique(16 * prefix[pred] + token, return_inverse=True)[1]
        unique = (np.bincount(prefix) == 1).sum()
        low = np.full(prefix.max() + 1, period.max())
        high = np.zeros_like(low)
        np.minimum.at(low, prefix, period)
        np.maximum.at(high, prefix, period)
        assert (unique, (low[prefix] == high[prefix]).sum()) == expected


def test_reflection_controls():
    table = {r["protocol"]: r for r in rows("protocols")}
    assert len(table) == 12
    a, b = table["left_high"], table["right_high"]
    assert all(a[k] == b[k] for k in a if k != "protocol")
    for name in (
        "site0",
        "site0_plus_gap",
        "site0_plus_flag",
        "high_xor",
        "high_count",
        "sorted_neighbors",
    ):
        assert int(table[name]["exact_state"]) <= 3584
    hist = {
        int(r["class_size"]): int(r["number_of_classes"])
        for r in rows("class_sizes")
        if r["protocol"] == "sorted_neighbors"
    }
    assert hist == {1: 3584, 2: 111640, 4: 628}
    assert table["sorted_neighbors"]["exact_period"] == "229376"
