"""Two scalar fields coupled by a common mass matrix. Only NumPy needed."""

import csv

import numpy as np


def frequencies(q, L, c2):
    X = 4 * L**2 * np.sum(np.sin(q / (2 * L)) ** 2, axis=-1)
    a = 0.16 * X + 0.48
    b = c2**2 * X + 0.92
    gap = np.hypot(a - b, 2 * 0.13)
    E = np.stack([(a + b - gap) / 2, (a + b + gap) / 2], axis=-1)
    return 2 * L * np.arcsin(np.sqrt(E) / (2 * L))


def main():
    i = np.arange(4096)
    z = (2 * i + 1) / 4096 - 1
    t = i * np.pi * (3 - np.sqrt(5))
    x = np.sqrt(1 - z * z)
    p = 4 * np.vstack(
        [
            np.stack([x * np.cos(t), x * np.sin(t), z], axis=1),
            np.eye(3),
            [1, 1, 0] / np.sqrt(2),
            np.ones(3) / np.sqrt(3),
        ]
    )
    with open("speeds.csv", "w") as out:
        w = csv.writer(out)
        w.writerow(["c2", "L", "mode", "max_boost_residual"])
        for c2 in [0.4, 0.404]:
            for L in [16, 32, 64, 128, 256, 512, 1024]:
                for mode in [0, 1]:
                    f = frequencies(p, L, c2)[:, mode]
                    fb = (f - 0.6 * 0.4 * p[:, 0]) / 0.8
                    pb = p.copy()
                    pb[:, 0] = (p[:, 0] - 0.6 * f / 0.4) / 0.8
                    w.writerow(
                        [
                            c2,
                            L,
                            mode,
                            max(abs(frequencies(pb, L, c2)[:, mode] / fb - 1)),
                        ]
                    )


if __name__ == "__main__":
    main()
