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
2. **n = 15 and n = 16, all quadrangulations (new, via growth).** Every simple quadrangulation with a degree-2 vertex x arises from one with n−1 vertices by inserting x across a face diagonal. So the class with n vertices is the grown class united with the min-degree-≥3 class (`code/grow.py`, canonical forms by `nauty-labelg`).
   The method was validated by reproducing exactly the 14 805 quadrangulations with n = 14 from the 3 205 with n = 13, plus the 12 of min degree 3.
   Results:
   * **n = 15:** 70 837 quadrangulations, all with a ≥ 10 = ⌈5n/8⌉.
   * **n = 16:** 355 359 quadrangulations, all with a ≥ 10 = 5n/8.
   * **n = 17:** 1 828 468 quadrangulations (1 828 313 with a degree-2 vertex, obtained by growth from n = 16, plus 155 of minimum degree ≥ 3, obtained by filtering all 9 999 197 connected bipartite graphs with min degree ≥ 3 and 30 edges from `nauty-geng -c -b -d3 17 30:30` for planarity). All have a ≥ 11 = ⌈5n/8⌉.
   * **No counterexample.** Lower bounds were certified by randomized greedy induced forests (`code/check_aw.py`); the exact solver was never needed.
   * Counts are of *graphs* (not maps), so they can be smaller than counts of quadrangulations as embedded maps for non-3-connected cases.
2b. **n = 16, minimum degree ≥ 3:** 64 graphs, min a/n = 10/16 = 5/8 (tight, no counterexample). (The degree-2 part of n = 16 was handled by growth, item 2.)
   **Summary: the Akiyama–Watanabe bound holds for every bipartite planar graph with at most 17 vertices.** (Every bipartite planar graph on n ≥ 4 vertices is a spanning subgraph of a quadrangulation on the same vertex set, and deleting edges cannot decrease a(G).)
3. **Radial graphs of polyhedra.** We computed a(G) exactly with CP-SAT (`code/cpsat_forest.py`). The tetrahedron gives Q₃ (5/8). The octahedron and cube give 10/14, and the icosahedron and dodecahedron give 23/32. Larger maps move *away* from 5/8.
4. **The Albertson–Berman-type "triangle of gadgets" construction cannot work with small gadgets.**
   Glue three copies of a gadget H at pairs of same-coloured terminals x, y, z, giving 3n_H − 3 vertices. Then
   FVS(G) ≥ min_T Σ_e f_H(T∩e) − |T|,
   where f_H records the minimum FVS size of H given which terminals are deleted (proof in `code/gadget.py`, header).
   We show that a counterexample by this route requires 8·FVS(H) > 3n_H − 3, together with the terminal restrictions f(neither) ≥ c+1 and f(both) ≥ c+2.
   *Result:* among all quadrangulations with n_H ≤ 14, and all 3-connected ones with n_H = 16, every graph meeting the size condition has completely **flexible** terminals (f ≡ c). So no gadget of this size works; the best triangle bound is ratio 1/3 < 3/8.


## 5. A gluing lemma: forced vertices would disprove the conjecture (proved)

**Lemma.** Let H be bipartite planar with a = a(H). Let s, t be vertices of the same colour that lie on a common face. Glue two copies H₁, H₂ by identifying s₁ = t₂ =: X and t₁ = s₂ =: Y. The result G is bipartite and planar, with 2n_H − 2 vertices.
Suppose (i) every maximum induced forest of H contains s or t, and (ii) either no maximum induced forest contains s but not t, or no maximum induced forest contains t but not s. Then a(G) ≤ 2a − 2.
Consequently, if 8a(H) < 5n_H + 3, then G violates the Akiyama–Watanabe bound.

*Proof.* Let F be an induced forest of G and F_i = F ∩ V(H_i). Each F_i is an induced forest of H_i, and |F| = |F₁| + |F₂| − |F ∩ {X,Y}|.
* If X, Y ∈ F, then |F| ≤ 2a − 2.
* If neither is in F, (i) gives |F_i| ≤ a − 1, so |F| ≤ 2a − 2.
* If exactly one is in F, say X: then F₁ contains s but not t, and F₂ contains t but not s. By (ii) one of them has size ≤ a − 1, so |F| ≤ a + (a−1) − 1.
* Y alone is symmetric.

Finally, 2a − 2 < 5(2n_H − 2)/8 ⟺ 8a < 5n_H + 3. ∎

In particular, it suffices to find a *forced* vertex s (one lying in every maximum induced forest) in a graph with 8a(H) ≤ 5n_H + 2.
Among the quadrangulations we enumerated (all with n ≤ 14, plus those with n = 16 and min degree ≥ 3), the only ones meeting this condition have (n, a) = (8, 5), (14, 9) or (16, 10). For n = 15 and n = 17 none can meet it, since all have a ≥ ⌈5n/8⌉ and 8⌈5n/8⌉ ≥ 5n + 3 for those n. The n = 16 graphs with degree-2 vertices were checked only for the bound, not for forced vertices.

**Search result:** `code/forced.py` checked all such graphs: Q₃, the 13 quadrangulations with n = 14 and a = 9, and the 4 with n = 16, a = 10, min degree ≥ 3. **None has a forced vertex.** In each of them, every vertex is avoided by some maximum induced forest (`results/forced_vertices_n8_n14_n16d3.txt`).
The stricter two-terminal variant (`code/glue2.py`) likewise found nothing for n_H ≤ 14.
This "flexibility" of near-extremal graphs is suggestive evidence *for* the conjecture. Proving that tight graphs never have forced vertices would rule out this whole family of constructions.

## What remains open
Everything: the conjecture itself. Ideas not yet tried:
* gadgets with degree-2 vertices at n_H ≥ 16;
* gadgets with three or more terminals;
* other base graphs (K₄, the octahedron);
* local search over quadrangulations with n ≥ 20 using face-expansion/contraction moves.

## Reproducibility
`python3 code/exh.py 14`, `python3 code/exh_d3.py 16`, `python3 code/gadget.py 14`, `python3 code/radial_test.py`.
Requires nauty, networkx, ortools.
