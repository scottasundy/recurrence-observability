"""Independent cycle and primitive word verifier. Standard library only."""

import csv
import math


def digits(a):
    return (a // 64, a // 8 % 8, a % 8)


def sin(j):
    return math.sin(j * math.pi / 4)


def step(old, new):
    a, b = digits(old), digits(new)
    out = 0
    for i, x in enumerate(b):
        kick = (
            0.36
            * 4
            / math.pi
            * (sin(b[i - 1] - x) + sin(b[(i + 1) % 3] - x) - (sin(x) + sin(2 * x)) / 16)
        )
        out = out * 8 + (2 * x - a[i] + round(kick)) % 8
    return new, out


def primitive(word):
    n = len(word)
    for p in range(1, n + 1):
        if n % p == 0 and word[:p] * (n // p) == word:
            return word[:p]


def main():
    seen = set()
    groups = [{} for _ in range(12)]
    witness = {}
    cycles = 0
    for i in range(512**2):
        if i in seen:
            continue
        cycles += 1
        old, new = divmod(i, 512)
        path = []
        while old * 512 + new not in seen:
            seen.add(old * 512 + new)
            path.append(old * 512 + new)
            old, new = step(old, new)
        assert old * 512 + new == i
        entries = [j for j, x in enumerate(path) if x // 512 // 64 != x % 512 // 64]
        if not entries:
            continue
        for n in range(12):
            if n < 3:
                symbols = [(path[j] % 512) // (8 ** (2 - n)) for j in entries]
            elif n >= 5:
                symbols = []
                for j in entries:
                    a, b, c = map(int, format(path[j] % 512, "03o"))
                    x, y = sorted((b, c))
                    side = (
                        8 * x + y,
                        b & 1,
                        b >> 2,
                        int(not b),
                        (b ^ c) >> 2,
                        c >> 2,
                        (b >> 2) + (c >> 2),
                    )[n - 5]
                    symbols.append(64 * a + side)
            else:
                gaps = [
                    (j - entries[t - 1]) % len(path) or len(path)
                    for t, j in enumerate(entries)
                ]
                assert max(gaps) < 512
                symbols = [
                    512 * (path[j] % 512 // 64) + (int(g > 1) if n == 3 else g)
                    for j, g in zip(entries, gaps)
                ]
            # Every periodic word is encoded starting at the current event and going forward.
            a = primitive(symbols)
            word = bytes(v for x in a for v in divmod(x, 256))
            both = word * 2
            for t, j in enumerate(entries):
                k = 2 * (t % len(a))
                key = both[k : k + len(word)]
                gap = (j - entries[t - 1]) % len(path) or len(path)
                g = groups[n].setdefault(key, [0, gap, gap, len(path)])
                g[0] += 1
                if g[3] != len(path):
                    g[3] = 0
                g[1] = min(gap, g[1])
                g[2] = max(gap, g[2])
                if n == 0 and path[j] in (64, 5231):
                    witness[path[j]] = (
                        key,
                        gap,
                        len(path),
                        [x[1] for x in zip(key[::2], key[1::2])],
                    )
    assert witness[64][0] == witness[5231][0]
    assert (witness[64][1], witness[5231][1]) == (1, 8)
    print(
        "Witness gap, period and site-0 event word",
        [(i, witness[i][1:]) for i in witness],
    )
    assert cycles == 6736 and len(seen) == 262144
    data = list(csv.DictReader(open("records.csv")))
    for n, table in enumerate(groups, 1):
        protocol = list(csv.DictReader(open("protocols.csv")))[n - 1]
        vals = list(table.values())
        assert len(table) == int(protocol["classes"])
        assert sum(c for c, l, h, p in vals if p) == int(protocol["exact_period"])
        assert sum(c for c, l, h, p in vals if l == h) == int(protocol["exact_gap"])
        assert sum(c == 1 for c, l, h, p in vals) == int(protocol["exact_state"])
        assert (
            abs(
                sum(c * math.log2(c) for c, l, h, p in vals) / 229376
                - float(protocol["state_bits_left"])
            )
            < 1e-8
        )
        if n > 3:
            continue
        r = [row for row in data if int(row["sites"]) == n][-1]
        result = [
            len(table),
            sum(c for c, l, h, p in table.values()),
            sum(c for c, l, h, p in table.values() if l == h),
            sum(c for c, l, h, p in table.values() if l == h and l > 1),
            sum(c == 1 for c, l, h, p in table.values()),
        ]
        assert result == [
            int(r[k])
            for k in ("classes", "starts", "gap_known", "hidden_known", "state_known")
        ]
        print(n, result, "period known", sum(c for c, l, h, p in table.values() if p))
    with open("identification.csv", "w") as out:
        wr = csv.writer(out)
        wr.writerow(
            [
                "sites",
                "entry_count",
                "classes",
                "unique_next",
                "unique_gap",
                "unique_period",
                "unique_state",
            ]
        )
        for i, g in enumerate(groups[:3], 1):
            vals = list(g.values())
            total = sum(v[0] for v in vals)
            assert total == 229376
            wr.writerow(
                [
                    i,
                    total,
                    len(g),
                    total,
                    sum(c for c, l, h, p in vals if l == h),
                    sum(c for c, l, h, p in vals if p),
                    sum(c == 1 for c, l, h, p in vals),
                ]
            )
    with open("witness-traces.csv", "w") as out:
        wr = csv.writer(out)
        wr.writerow(["start", "step", "old", "now", "trigger", "site0"])
        for i in (64, 5231):
            old, new = divmod(i, 512)
            for n in range(witness[i][2]):
                wr.writerow(
                    [
                        i,
                        n,
                        format(old, "03o"),
                        format(new, "03o"),
                        int(old // 64 != new // 64),
                        new // 64,
                    ]
                )
                old, new = step(old, new)


if __name__ == "__main__":
    main()
