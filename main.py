"""Exact minimum set cover for a batch of instances.

Iterative-deepening search over bitmasks. A greedy cover caps the
answer from above; a packing of elements that pairwise share no
subset, together with the largest subset size, bounds it from below.
The search then tries to cover within the lower bound, one more
subset, and so on, always branching on the uncovered element that
the fewest subsets can cover (elements are renumbered so that this
element is the lowest set bit). States already proven impossible
within a budget are remembered across rounds.
"""

import os
import sys

sys.setrecursionlimit(10000)


def minimum_cover(universe, subsets):
    goal = (1 << universe) - 1
    unique = []
    seen = set()
    covered_by_all = 0
    for mask in subsets:
        covered_by_all |= mask
        if mask and mask not in seen:
            seen.add(mask)
            unique.append(mask)
    if covered_by_all != goal:
        return -1

    # A subset that fits inside another one is never needed.
    unique.sort(key=lambda mask: -mask.bit_count())
    useful = []
    for mask in unique:
        if not any(mask & bigger == mask for bigger in useful):
            useful.append(mask)
    if useful[0] == goal:
        return 1

    # Renumber the elements hardest-first: fewest covering subsets,
    # then fewest elements sharing a subset with it.
    degree = [0] * universe
    neighbours = [0] * universe
    for mask in useful:
        bits = mask
        while bits:
            bit = bits & -bits
            index = bit.bit_length() - 1
            degree[index] += 1
            neighbours[index] |= mask
            bits -= bit
    ranking = sorted(range(universe),
                     key=lambda e: (degree[e], neighbours[e].bit_count()))
    new_place = [0] * universe
    for place, element in enumerate(ranking):
        new_place[element] = place
    moved = []
    for mask in useful:
        rebuilt = 0
        bits = mask
        while bits:
            bit = bits & -bits
            rebuilt |= 1 << new_place[bit.bit_length() - 1]
            bits -= bit
        moved.append(rebuilt)
    useful = sorted(moved, key=lambda mask: -mask.bit_count())
    widest = useful[0].bit_count()

    by_element = [[] for _ in range(universe)]
    neighbours = [0] * universe
    for mask in useful:
        bits = mask
        while bits:
            bit = bits & -bits
            index = bit.bit_length() - 1
            by_element[index].append(mask)
            neighbours[index] |= mask
            bits -= bit

    def packing_bound(uncovered):
        bound = 0
        pool = uncovered
        while pool:
            bit = pool & -pool
            bound += 1
            pool &= ~neighbours[bit.bit_length() - 1]
        return bound

    # Greedy cover: the first upper bound.
    remaining = goal
    upper = 0
    while remaining:
        pick = max(useful, key=lambda mask: (mask & remaining).bit_count())
        remaining &= ~pick
        upper += 1
    lower = max(-(-universe // widest), packing_bound(goal))
    if lower >= upper:
        return upper

    hopeless = {}

    def can_cover(uncovered, budget):
        if uncovered == 0:
            return True
        if budget == 0 or hopeless.get(uncovered, -1) >= budget:
            return False
        if (-(-uncovered.bit_count() // widest) > budget
                or packing_bound(uncovered) > budget):
            if hopeless.get(uncovered, -1) < budget:
                hopeless[uncovered] = budget
            return False
        hardest = (uncovered & -uncovered).bit_length() - 1
        for mask in by_element[hardest]:
            if can_cover(uncovered & ~mask, budget - 1):
                return True
        if hopeless.get(uncovered, -1) < budget:
            hopeless[uncovered] = budget
        return False

    for budget in range(lower, upper):
        if can_cover(goal, budget):
            return budget
    return upper


def run(raw):
    values = [int(token) for token in raw.split()]
    if not values:
        return ""
    cursor = 1
    lines = []
    for _case in range(values[0]):
        universe = values[cursor]
        total = values[cursor + 1]
        cursor += 2
        subsets = []
        for _subset in range(total):
            size = values[cursor]
            cursor += 1
            mask = 0
            for element in values[cursor:cursor + size]:
                mask |= 1 << element
            cursor += size
            subsets.append(mask)
        lines.append(str(minimum_cover(universe, subsets)))
    return "\n".join(lines) + "\n"


def main():
    entries = os.listdir("/input") if os.path.isdir("/input") else []
    if entries:
        name = entries[0]
        with open("/input/" + name, "rb") as source:
            answer = run(source.read())
        target = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        with open("/output/" + target, "w") as sink:
            sink.write(answer)
    else:
        sys.stdout.write(run(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
