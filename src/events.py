"""Finite event system. State = two consecutive triples, base eight."""

import numpy as np


def build():
    # Precompute all local forces on the 512 present slices.
    x = np.arange(512)
    angles = np.column_stack([x // 64, x // 8 % 8, x % 8])
    u = np.pad(angles, ((0, 0), (1, 1)), mode="wrap") * (np.pi / 4)
    z = u[:, 1:-1]
    forces = (
        (
            0.36 * np.diff(np.sin(np.diff(u, axis=1)), axis=1)
            - 0.36 / 16 * (np.sin(z) + np.sin(2 * z))
        )
        * 4
        / np.pi
    )
    assert np.min(abs(abs(forces) - 0.5)) > 1e-5 and np.max(abs(forces)) < 1.5
    kick = np.rint(forces).astype(int)
    s = np.arange(512**2)
    now = s % 512
    step = now * 512 + (
        (2 * angles[now] - angles[s // 512] + kick[now]) % 8
    ) @ np.array([64, 8, 1])
    inv = np.argsort(step)
    assert np.array_equal(step[inv], s)
    label = now // 64
    entries = s[label != label[inv]]
    prev = inv[entries].copy()
    gap = np.ones(len(entries), dtype=int)
    while True:
        same = label[prev] == label[inv[prev]]
        if not same.any():
            break
        prev[same] = inv[prev[same]]
        gap[same] += 1
    pred = np.searchsorted(entries, prev)
    assert np.array_equal(np.sort(pred), np.arange(len(entries)))
    # A second clock counts actual updates accumulated between consecutive triggers.
    period = np.zeros(len(entries), dtype=int)
    for i in range(len(entries)):
        if period[i]:
            continue
        cycle = [i]
        j = pred[i]
        while j != i:
            cycle.append(j)
            j = pred[j]
        period[cycle] = gap[cycle].sum()
    return entries, pred, gap, period


def homogeneous(z, y):
    """Mask entries whose target y is constant throughout their current class."""
    lo = np.full(z.max() + 1, y.max())
    hi = np.full_like(lo, y.min())
    np.minimum.at(lo, z, y)
    np.maximum.at(hi, z, y)
    return lo[z] == hi[z]


def partitions(token, pred):
    """Return the partition for each suffix length through its first fixed point."""
    _, current = np.unique(token, return_inverse=True)
    base = int(current.max()) + 1
    z = current
    for _ in range(len(pred)):
        yield z
        new = np.unique(z[pred] * base + current, return_inverse=True)[1]
        if new.max() == z.max():
            assert homogeneous(z, z[pred]).all()
            return
        z = new
    raise AssertionError("finite refinement failed")
