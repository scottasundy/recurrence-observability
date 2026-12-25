import csv
from itertools import combinations, product


def analyze(L, defect):
    sites = range(L * L)
    pairs = list(combinations(sites, 2))

    def configurations():
        for axis in (0, 1):
            for a, b in product(pairs, repeat=2):
                yield tuple(
                    sorted([4 * i + axis for i in a] + [4 * i + axis + 2 for i in b])
                )
        for a in product(sites, repeat=4):
            yield tuple(sorted(4 * i + d for d, i in enumerate(a)))

    dest = [
        4 * ((i // L + y) % L * L + (i % L + x) % L) + d
        for i in sites
        for d, (x, y) in enumerate([(0, -1), (1, 0), (0, 1), (-1, 0)])
    ]

    def advance(s):
        masks = {}
        for q in s:
            masks[q // 4] = masks.get(q // 4, 0) | (1 << (q % 4))

        def go(q):
            i = q // 4
            rotate = masks[i] == 10 or (masks[i] == 5 and not (defect and i == 0))
            return dest[q ^ int(rotate)]

        return tuple(sorted(map(go, s)))

    def label(s):
        return tuple(q // 4 for q in s)

    memo = {}
    for x in configurations():
        if x in memo:
            continue
        path = {}
        while x not in memo and x not in path:
            path[x] = len(path)
            x = advance(x)
        if x in path:
            period = len(path) - path[x]
            for y, i in path.items():
                if i >= path[x]:
                    memo[y] = (0, period)
        for y in reversed(path):
            if y not in memo:
                m, p = memo[advance(y)]
                memo[y] = (m + 1, p)
    assert len(memo) == len(sites) ** 4 + 2 * len(pairs) ** 2
    tails = [x for x, (m, p) in memo.items() if m]
    if not defect:
        assert not tails
    early = 0
    for x in tails:
        seen = set()
        for _ in range(memo[x][0]):
            if label(x) in seen:
                early += 1
                break
            seen.add(label(x))
            x = advance(x)
    return [
        L,
        defect,
        len(memo),
        len(tails),
        max(m for m, p in memo.values()),
        max(p for m, p in memo.values()),
        early,
    ]


def main():
    with open("transient.csv", "w") as out:
        w = csv.writer(out)
        w.writerow(
            "L defect starts transient_starts longest_transient longest_period repeated_density_strictly_before_cycle".split()
        )
        for L in (3, 4, 5):
            for mode in (False, True):
                row = analyze(L, mode)
                print(row, flush=True)
                w.writerow(row)


if __name__ == "__main__":
    main()
