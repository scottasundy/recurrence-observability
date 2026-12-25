"""Frequency-ratio experiment in two ideal periodic scalar networks."""

import csv
import itertools
import math

K = 0.16


def omega(rule, v, L):
    total = 3 / L**2
    for link in itertools.product([-1, 0, 1], repeat=3):
        order = sum(abs(j) for j in link)
        if not order:
            continue
        weights = {
            "face": [1 / 3, 1 / 6, 0],
            "cube": [4 / 9, 1 / 9, 1 / 36],
            "improved": [4 / 3, 0, 0],
        }[rule]
        t = sum(a * b for a, b in zip(v, link))
        total += weights[order - 1] * (1 - math.cos(t))
        if rule == "improved" and order == 1:
            total -= (1 - math.cos(2 * t)) / 12
    A = K * total
    if rule == "improved":
        A *= 1 - A / 12
    return 2 * math.asin(math.sqrt(A) / 2)


def ratio(rule, n):
    unit = 2 * math.pi / n
    return omega(rule, [2 * unit, 2 * unit, unit], 32) / omega(
        rule, [3 * unit, 0, 0], 32
    )


def main():
    with open("frequencies.csv", "w") as out:
        w = csv.writer(out)
        w.writerow(
            ["N", "face_ratio", "cube_ratio", "gap_ppm", "max_half_width_ppm_exclusive"]
        )
        for n in [12, 18, 24, 36, 48, 72, 144, 288]:
            a, b = ratio("face", n), ratio("cube", n)
            d = abs(a - b) * 1e6
            w.writerow([n, a, b, d, d / 2])
            print(n, a, b, d)
    for i, j, k in itertools.product(range(10), repeat=3):
        v = [a / 3 for a in (i, j, k)]
        diff = 2 * (math.cos(omega("face", v, 32)) - math.cos(omega("cube", v, 32)))
        assert abs(diff - K * 2 / 9 * math.prod(1 - math.cos(x) for x in v)) < 1e-13
    ref = math.sqrt(K * (1 + 3 / 1024**2))
    print("Fixed-k error, axis", abs(omega("improved", [1, 0, 0], 1024) / ref - 1))


if __name__ == "__main__":
    main()
