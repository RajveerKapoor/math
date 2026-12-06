"""Verify the six lower bounds and three covering constructions with Python 3.

The block lists at the end of this file come from Daniel M. Gordon's
La Jolla Coverings Repository, version 1.2.1, CC BY 4.0.
https://zenodo.org/records/24119701
https://creativecommons.org/licenses/by/4.0/
Only formatting has changed. Construction credits accompany each list.
"""
from fractions import Fraction
from itertools import combinations
from math import comb


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load_bound(machines):
    # The proof handles loads >= 1/3 separately.
    candidates = [Fraction(1, 3)]
    for four_copy_groups in range(machines + 1):
        h = four_copy_groups
        occupancy = Fraction(15 + h, 3 * machines + 4 * h)
        only_four_and_five = Fraction(12 + 3 * machines + h, 15 * machines + h)
        candidates.append(max(occupancy, only_four_and_five))
        if h < machines:
            six_or_more = Fraction(69 + 5 * h + 3 * machines,
                                   17 * h + 27 * machines - 15)
            candidates.append(max(occupancy, six_or_more))
    return min(candidates)


def exceeds_published_formula(m, bound):
    # Theorem 1.5 of Hall, Horsley and Stinson (2024), specialized to s=4.
    # Compare to its radical by squaring two nonnegative quantities.
    s = 4
    require(s*s - s + 1 < m <= s*s + s + 1, "formula outside its range")
    rational_term = s*s + (2*m - 1)*s - 1
    discriminant = (s*s - s - 1)**2 + 4*m*(s-1)*(s*s+s+1-m)
    difference = 2*m*(s*s + s - 1)*bound - rational_term
    return difference > 0 and difference*difference > discriminant


def check_cover(points, capacity, machines, blocks):
    require(len(blocks) == machines, "wrong machine count")
    universe = set(range(1, points + 1))
    pairs = set()
    for block in blocks:
        require(len(block) == len(set(block)) == capacity, "invalid machine capacity")
        require(set(block) <= universe, "item outside the allowed range")
        pairs.update(combinations(sorted(block), 2))
    require(len(pairs) == comb(points, 2), "some pair never shares a machine")
    required_load = load_bound(machines - 1)
    require(Fraction(capacity, points) < required_load, "lower bound does not exclude one fewer machine")
    return len(pairs)


def main():
    expected = [Fraction(3, 10), Fraction(23, 79), Fraction(71, 251),
                Fraction(73, 265), Fraction(23, 86), Fraction(7, 27)]
    for machines, known in enumerate(expected, start=14):
        bound = load_bound(machines)
        require(bound == known, "unexpected lower bound")
        require(exceeds_published_formula(machines, bound), "comparison failed")
        print(f"L({machines}) >= {bound}")
    for points, capacity, machines, blocks in CONSTRUCTIONS:
        pairs = check_cover(points, capacity, machines, blocks)
        print(f"C({points}, {capacity}, 2) = {machines}; all {pairs:,} pairs checked")


CONSTRUCTIONS = [
    # Jan de Heer and Steve Muir, 2010
    (55, 16, 16, [
        [1, 2, 10, 13, 16, 18, 20, 23, 27, 31, 37, 43, 46, 47, 51, 54],
        [1, 3, 5, 6, 7, 9, 11, 12, 16, 18, 20, 24, 26, 39, 48, 54],
        [1, 4, 14, 16, 18, 20, 21, 25, 29, 33, 38, 40, 41, 42, 44, 54],
        [1, 8, 16, 18, 19, 20, 22, 28, 32, 36, 45, 49, 50, 52, 54, 55],
        [1, 9, 10, 15, 17, 21, 25, 30, 33, 34, 35, 36, 44, 45, 53, 55],
        [2, 3, 4, 5, 24, 28, 29, 36, 40, 41, 42, 43, 45, 50, 51, 55],
        [2, 6, 7, 9, 11, 12, 14, 19, 21, 25, 32, 33, 43, 44, 49, 51],
        [2, 8, 15, 17, 22, 26, 30, 34, 35, 38, 39, 43, 48, 51, 52, 53],
        [3, 5, 8, 10, 14, 21, 22, 24, 25, 31, 33, 37, 44, 46, 47, 52],
        [3, 5, 13, 15, 17, 19, 23, 24, 27, 30, 32, 34, 35, 38, 49, 53],
        [4, 6, 7, 8, 9, 11, 12, 13, 22, 23, 27, 29, 40, 41, 42, 52],
        [4, 7, 12, 14, 15, 16, 17, 28, 29, 30, 34, 35, 37, 41, 50, 53],
        [4, 10, 19, 26, 29, 31, 32, 37, 39, 40, 41, 42, 46, 47, 48, 49],
        [6, 7, 9, 10, 11, 12, 28, 31, 36, 37, 38, 45, 46, 47, 50, 55],
        [6, 11, 15, 17, 18, 20, 30, 31, 34, 35, 40, 42, 46, 47, 53, 54],
        [13, 14, 21, 23, 25, 26, 27, 28, 33, 36, 39, 44, 45, 48, 50, 55],
    ]),
    # Flavio Perona, 2011
    (69, 19, 18, [
        [1, 2, 10, 11, 13, 17, 19, 23, 24, 31, 32, 35, 44, 45, 51, 53, 63, 66, 68],
        [1, 3, 4, 5, 6, 7, 9, 29, 35, 36, 38, 40, 41, 42, 43, 49, 52, 56, 65],
        [1, 8, 15, 16, 21, 22, 25, 26, 30, 35, 47, 50, 54, 55, 57, 58, 59, 60, 69],
        [1, 12, 14, 18, 20, 27, 28, 33, 34, 35, 37, 39, 46, 48, 49, 61, 62, 64, 67],
        [2, 3, 4, 8, 15, 17, 18, 19, 20, 22, 33, 37, 38, 39, 51, 53, 54, 65, 67],
        [2, 5, 17, 18, 19, 25, 26, 30, 33, 37, 39, 51, 53, 56, 58, 59, 60, 67, 69],
        [2, 6, 7, 12, 17, 19, 21, 27, 36, 40, 41, 46, 47, 51, 53, 55, 57, 61, 64],
        [2, 9, 14, 16, 17, 19, 20, 28, 29, 34, 42, 43, 48, 49, 50, 51, 52, 53, 62],
        [3, 4, 5, 11, 12, 13, 16, 27, 32, 38, 45, 46, 50, 56, 59, 61, 64, 65, 66],
        [3, 4, 5, 14, 24, 25, 26, 28, 31, 34, 38, 44, 48, 59, 60, 62, 65, 68, 69],
        [3, 4, 10, 14, 21, 23, 28, 30, 34, 38, 47, 48, 55, 56, 57, 58, 62, 63, 65],
        [5, 8, 10, 15, 20, 21, 22, 23, 24, 31, 44, 47, 49, 54, 55, 56, 57, 63, 68],
        [6, 7, 8, 11, 13, 14, 15, 22, 28, 32, 34, 36, 40, 41, 45, 48, 54, 62, 66],
        [6, 7, 10, 16, 18, 23, 24, 31, 33, 36, 37, 39, 40, 41, 44, 50, 63, 67, 68],
        [6, 7, 11, 13, 20, 25, 26, 30, 32, 36, 40, 41, 45, 49, 58, 59, 60, 66, 69],
        [8, 9, 12, 15, 24, 27, 29, 30, 31, 42, 43, 44, 46, 52, 54, 58, 61, 64, 68],
        [9, 10, 12, 22, 23, 25, 26, 27, 29, 42, 43, 46, 52, 59, 60, 61, 63, 64, 69],
        [9, 11, 13, 18, 21, 29, 32, 33, 37, 39, 42, 43, 45, 47, 52, 55, 57, 66, 67],
    ]),
    # Michael Dambmann, 2008
    (40, 11, 18, [
        [1, 2, 6, 7, 18, 20, 23, 27, 29, 31, 34],
        [1, 3, 8, 11, 14, 19, 27, 28, 30, 31, 32],
        [1, 4, 5, 9, 10, 16, 24, 27, 31, 33, 38],
        [1, 12, 13, 17, 18, 22, 26, 27, 29, 31, 36],
        [1, 15, 21, 25, 27, 31, 32, 35, 37, 39, 40],
        [2, 3, 4, 5, 15, 20, 28, 30, 34, 38, 40],
        [2, 6, 9, 11, 13, 20, 24, 26, 33, 34, 35],
        [2, 7, 8, 12, 14, 19, 20, 21, 22, 34, 39],
        [2, 10, 16, 17, 20, 23, 25, 32, 34, 36, 37],
        [3, 6, 13, 17, 21, 23, 26, 28, 30, 36, 39],
        [3, 7, 9, 12, 22, 24, 25, 28, 30, 33, 37],
        [3, 8, 10, 14, 16, 18, 19, 28, 29, 30, 35],
        [4, 5, 6, 8, 13, 14, 19, 25, 26, 37, 38],
        [4, 5, 7, 11, 12, 17, 22, 23, 35, 36, 38],
        [4, 5, 9, 18, 21, 24, 29, 32, 33, 38, 39],
        [6, 7, 10, 12, 13, 15, 16, 22, 26, 32, 40],
        [8, 9, 14, 15, 17, 19, 23, 24, 33, 36, 40],
        [10, 11, 15, 16, 18, 21, 25, 29, 37, 39, 40],
    ]),
]


if __name__ == "__main__":
    main()
