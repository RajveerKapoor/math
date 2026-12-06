"""Finite certificate check for the exact all-to-all comparison limit L(14).

Run with Python 3.10 or newer. All calculations use integers. The companion
fourteen-machines.pdf supplies the reduction to the two finite cases.
"""
from itertools import combinations, permutations
from math import lcm
from functools import reduce
from operator import or_


MACHINES = 14
ALL_MACHINES = (1 << MACHINES) - 1
# Distinct four-sets have intersection excess at most 2. Even with 14 sets,
# every denominator 3 + weighted degree is at most 29.
COMMON_DENOMINATOR = lcm(*range(1, 30))


def mask(indices):
    return sum(1 << i for i in indices)


def check_upper_bound():
    # Colin Barker's C(69,21,2) from the La Jolla Coverings Repository,
    # v1.2.1, https://zenodo.org/records/24119701 (CC BY 4.0).
    # Items with the same machine set are combined. Machine labels here
    # are 1-based, in the order of blocks in the archive.
    groups = [
        (6, (3, 7, 8, 12, 14)), (6, (4, 7, 9, 11, 14)),
        (6, (2, 7, 10, 13, 14)), (5, (1, 2, 3, 4)),
        (5, (1, 8, 9, 10)), (5, (1, 11, 12, 13)),
        (5, (2, 5, 8, 11)), (5, (2, 6, 9, 12)),
        (5, (4, 6, 8, 13)), (5, (3, 5, 9, 13)),
        (5, (4, 5, 10, 12)), (5, (3, 6, 10, 11)),
        (3, (1, 5, 6, 7)), (3, (1, 5, 6, 14)),
    ]
    items = []
    loads = [0] * MACHINES
    for count, labels in groups:
        indices = [label - 1 for label in labels]
        if len(indices) != len(set(indices)) or not all(0 <= i < MACHINES for i in indices):
            raise ValueError("Invalid machine labels")
        for i in indices:
            loads[i] += count
        items.extend([mask(indices)] * count)
    if len(items) != 69 or max(loads) != 21:
        raise ValueError("Incorrect witness dimensions")
    if any(a & b == 0 for a, b in combinations(items, 2)):
        raise ValueError("A pair is uncovered")
    print("Upper bound verified: all 2,346 pairs covered, maximum load 21/69.")


def within_deficit_budget(family, budget):
    """Use component inequalities even when only a prefix has been chosen."""
    size = len(family)
    neighbors = [[] for _ in family]
    degrees = [0] * size
    for i, first in enumerate(family):
        for j in range(i):
            excess = (first & family[j]).bit_count() - 1
            if excess < 0:
                raise ValueError("Disjoint machine sets in a search prefix")
            if excess:
                neighbors[i].append(j)
                neighbors[j].append(i)
                degrees[i] += excess
                degrees[j] += excess

    visited = set()
    lower_bound = 0
    for i in range(size):
        if not degrees[i] or i in visited:
            continue
        pending = [i]
        visited.add(i)
        degree_sum = 0
        maximum = 0
        while pending:
            vertex = pending.pop()
            degree_sum += degrees[vertex]
            maximum = max(maximum, degrees[vertex])
            for other in neighbors[vertex]:
                if other not in visited:
                    visited.add(other)
                    pending.append(other)
        lower_bound += 5 * degree_sum * (COMMON_DENOMINATOR // (3 + maximum))
    return lower_bound < budget * COMMON_DENOMINATOR


def machine_signatures(arms):
    # Signature of each non-pivot machine specifies exactly which arms use it.
    return tuple(sorted(mask(j for j, arm in enumerate(arms) if arm >> i & 1)
                        for i in range(1, MACHINES)))


def pencil_representatives():
    """Fix machine 0 and construct the five four-sets that contain it."""
    arms = [1 | mask(triple) for triple in combinations(range(1, MACHINES), 3)]
    representatives = [()]
    for length in range(1, 6):
        ordered = {}
        for prefix in representatives:
            for arm in arms:
                if arm in prefix:
                    continue
                family = prefix + (arm,)
                signature = machine_signatures(family)
                if signature not in ordered and within_deficit_budget(family, 9):
                    ordered[signature] = family
        # Equal sorted signatures mean an explicit relabeling of machines.
        # Try every permutation of the <= 5 arm labels as well.
        rename_tables = []
        for order in permutations(range(length)):
            rename_tables.append([mask(j for j, old in enumerate(order) if pattern >> old & 1)
                                  for pattern in range(1 << length)])
        remaining = set(ordered)
        representatives = []
        while remaining:
            signature = min(remaining)
            representatives.append(ordered[signature])
            for rename in rename_tables:
                remaining.discard(tuple(sorted(rename[value] for value in signature)))
    return representatives


def verify_extensions(arms_list, target, budget):
    candidates = [mask(points) for points in combinations(range(1, MACHINES), 4)]
    leaves = 0

    def extend(family, eligible, saturated, occupied):
        nonlocal leaves
        needed = target - len(family)
        if not needed:
            if occupied == ALL_MACHINES:
                raise ValueError(f"Counterexample to finite lemma: {family}")
            leaves += 1
            return

        for i, new in enumerate(eligible):
            if len(eligible) - i < needed:
                break
            enlarged = family + (new,)
            if not within_deficit_budget(enlarged, budget):
                continue
            new_saturated = saturated
            for machine in range(1, MACHINES):
                bit = 1 << machine
                if new & bit and sum(bool(bit & edge) for edge in enlarged) == 5:
                    new_saturated |= bit
            later = [edge for edge in eligible[i + 1:]
                     if edge & new and not edge & new_saturated]
            extend(enlarged, later, new_saturated, occupied | new)

    for arms in arms_list:
        if not within_deficit_budget(arms, budget):
            continue
        saturated = mask(i for i in range(MACHINES) if all(edge >> i & 1 for edge in arms))
        eligible = [edge for edge in candidates
                    if not edge & saturated and all(edge & arm for arm in arms)]
        extend(arms, eligible, saturated, reduce(or_, arms))
    print(f"h={target}, deficit<{budget}: {leaves} labeled completions, none uses all 14.")


if __name__ == "__main__":
    check_upper_bound()
    pencils = pencil_representatives()
    print(f"Five-set pencils after symmetry and deficit checks: {len(pencils)}.")
    verify_extensions(pencils, target=12, budget=9)
    verify_extensions(pencils, target=13, budget=5)
