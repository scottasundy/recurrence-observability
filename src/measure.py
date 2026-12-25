"""Generate matched observer comparisons under the uniform event-entry prior."""

import csv
from collections import Counter

import numpy as np

from events import build, homogeneous, partitions


def write(name, rows):
    with open(name + ".csv", "w", newline="") as out:
        csv.writer(out, lineterminator="\n").writerows(rows)


def cond_state_entropy(z):
    sizes = np.bincount(z)
    return np.dot(sizes, np.log2(sizes)) / len(z)


def main():
    E, pred, gap, T = build()
    trigger = E % 512 // 64
    future = trigger[np.argsort(pred)]
    left, right = E // 8 % 8, E % 8
    tokens = {
        "site0": trigger,
        "sites01": E % 512 // 8,
        "sites012": E % 512,
        "site0_plus_flag": 2 * trigger + (gap > 1),
        "site0_plus_gap": trigger * int(gap.max() + 1) + gap,
        "sorted_neighbors": trigger * 64
        + np.minimum(left, right) * 8
        + np.maximum(left, right),
        "left_parity": 2 * trigger + left % 2,
        "left_high": 2 * trigger + (left >= 4),
        "left_zero": 2 * trigger + (left == 0),
        "high_xor": 2 * trigger + ((left >= 4) ^ (right >= 4)),
        "right_high": 2 * trigger + (right >= 4),
        "high_count": 3 * trigger + (left >= 4) + (right >= 4),
    }
    records = [
        "sites memory classes starts gap_known hidden_known hidden_total state_known next_symbol_known".split()
    ]
    summary = [
        "protocol memory classes entries exact_state exact_gap exact_period state_bits_left best_state_probability".split()
    ]
    classes = ["protocol class_size number_of_classes".split()]
    curve = [
        "protocol memory conditional_state_bits conditional_next_bits exact_period".split()
    ]
    for name, token in tokens.items():
        for m, z in enumerate(partitions(token, pred), 1):
            groups = z.max() + 1
            if name == "site0" and m == 87:
                z87 = z.copy()
            ok = homogeneous(z, gap)
            unique = np.bincount(z)[z] == 1
            nxt = homogeneous(z, future)
            determined = homogeneous(z, T)
            if name in ("site0", "sites01", "sites012"):
                records.append(
                    [
                        {"site0": 1, "sites01": 2, "sites012": 3}[name],
                        m,
                        groups,
                        len(E),
                        ok.sum(),
                        (ok & (gap > 1)).sum(),
                        (gap > 1).sum(),
                        unique.sum(),
                        nxt.sum(),
                    ]
                )
            if m in [1, 2, 3, 4, 8, 16, 32, 64] or nxt.all():
                h = cond_state_entropy(z)
                both = np.unique(z * 8 + future, return_inverse=True)[1]
                curve.append(
                    [
                        name,
                        m,
                        f"{h:.9f}",
                        f"{abs(h - cond_state_entropy(both)):.9f}",
                        determined.sum(),
                    ]
                )
        assert nxt.all()
        for k, n in sorted(Counter(np.bincount(z)).items()):
            classes.append([name, k, n])
        summary.append(
            [
                name,
                m,
                groups,
                len(E),
                unique.sum(),
                ok.sum(),
                determined.sum(),
                f"{cond_state_entropy(z):.9f}",
                f"{groups / len(E):.9f}",
            ]
        )
        if name == "site0":
            i, j = np.searchsorted(E, [64, 5231])
            assert z[i] == z[j] and tuple(T[[i, j]]) == (6, 26)
            write(
                "witness",
                [
                    ["state", "gap", "class_size"],
                    *[[E[q], gap[q], (z == z[q]).sum()] for q in [i, j]],
                ],
            )
            # A certificate of the worst-case lookback: same 87 readings, different successors.
            assert m == 88
            k = z87
            u = np.flatnonzero(~homogeneous(k, future))[0]
            v = np.flatnonzero((k == k[u]) & (future != future[u]))[0]
            rows = [["entry", "next_site0", "history_oldest_first"]]
            for j in (u, v):
                seq = []
                b = j
                for _ in range(87):
                    seq.append(str(trigger[b]))
                    b = pred[b]
                rows.append([E[j], future[j], "".join(seq[::-1])])
            assert rows[1][-1] == rows[2][-1]
            write("memory_witness", rows)
    for filename, table in [
        ("records", records),
        ("protocols", summary),
        ("class_sizes", classes),
        ("information", curve),
    ]:
        write(filename, table)


if __name__ == "__main__":
    main()
