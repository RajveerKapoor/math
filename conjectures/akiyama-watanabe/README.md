# The Akiyama–Watanabe conjecture (induced forests in bipartite planar graphs)

**Status: PARTIAL PROGRESS (computational evidence + a negative result about one construction). NOT solved.**

## Statement
> **Conjecture (Akiyama–Watanabe 1987; independently Albertson–Haas).** Every simple bipartite planar graph on n vertices contains an induced forest on at least 5n/8 vertices.

The bound is tight for the cube Q₃ (n = 8, a = 5) and for some graphs built from cubes.
The best known general bound is ⌈(4n+3)/7⌉, due to Wang–Xie–Yu (arXiv:1605.00047).

## Priority check (2026-11-24)
* Searches for proofs and counterexamples found nothing newer than 2025 claiming a resolution. arXiv:2501.05145 (2025) still lists it as open.
* Context: the sibling **Albertson–Berman conjecture** (all planar graphs, n/2) was disproved in August 2026, first by J. Heejae (Zenodo, 15/31 family, AI-assisted) and then independently by D. Makarov (arXiv:2608.13964; 39-vertex example, ratio 19/39). This motivated trying the same gadget idea here.

## What we did
Write a(G) for the maximum induced forest size. Deleting edges never decreases a(G), so it suffices to consider maximal bipartite planar graphs, i.e. **quadrangulations** (2n − 4 edges).

1. **Exhaustive check, n ≤ 14.** All connected bipartite graphs with min degree ≥ 2 and 2n−4 edges were enumerated (`nauty-geng -c -b -d2`), filtered for planarity, and a(G) was computed exactly by branch and bound (`code/exh.py`).

   | n | quadrangulations found | min a/n |
   |---|---|---|
   | 8 | 9 | 5/8 (Q₃) |
   | 9 | 18 | 2/3 |
   | 10 | 61 | 7/10 |
   | 11 | 194 | 8/11 |
   | 12 | 773 | 2/3 |
   | 13 | 3205 | 9/13 |
   | 14 | 14805 | 9/14 |

   No counterexample for any 8 ≤ n ≤ 14. (Smaller n are trivial.)
2. **n = 16, minimum degree ≥ 3** (3-connected-type quadrangulations): 64 graphs, min a/n = 10/16 = 5/8 (tight, no counterexample). The full n = 16 class with degree-2 vertices was not enumerated: there are 2.8·10⁸ bipartite candidates, too many for our planarity filter.
3. **Radial graphs of polyhedra.** We computed a(G) exactly with CP-SAT (`code/cpsat_forest.py`). The tetrahedron gives Q₃ (5/8). The octahedron and cube give 10/14, and the icosahedron and dodecahedron give 23/32. Larger maps move *away* from 5/8.
4. **The Albertson–Berman-type "triangle of gadgets" construction cannot work with small gadgets.**
   Glue three copies of a gadget H at pairs of same-coloured terminals x, y, z, giving 3n_H − 3 vertices. Then
   FVS(G) ≥ min_T Σ_e f_H(T∩e) − |T|,
   where f_H records the minimum FVS size of H given which terminals are deleted (proof in `code/gadget.py`, header).
   We show that a counterexample by this route requires 8·FVS(H) > 3n_H − 3, together with the terminal restrictions f(neither) ≥ c+1 and f(both) ≥ c+2.
   *Result:* among all quadrangulations with n_H ≤ 14, and all 3-connected ones with n_H = 16, every graph meeting the size condition has completely **flexible** terminals (f ≡ c). So no gadget of this size works; the best triangle bound is ratio 1/3 < 3/8.

## What remains open
Everything: the conjecture itself. Ideas not yet tried:
* gadgets with degree-2 vertices at n_H ≥ 16;
* gadgets with three or more terminals;
* other base graphs (K₄, the octahedron);
* local search over quadrangulations with n ≥ 20 using face-expansion/contraction moves.

## Reproducibility
`python3 code/exh.py 14`, `python3 code/exh_d3.py 16`, `python3 code/gadget.py 14`, `python3 code/radial_test.py`.
Requires nauty, networkx, ortools.
