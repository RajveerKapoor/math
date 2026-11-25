# Kelmans' problem / Akiyama–Kano conjecture: 3-vertex path factors in 3-connected cubic graphs

**Status: PARTIAL PROGRESS. (P) and the Akiyama–Kano conjecture are verified for all 3-connected cubic graphs with ≤ 30 vertices. NOT solved.**

## Statement
Let λ(G) be the maximum number of vertex-disjoint 3-vertex paths in G (a *Λ-packing*). Call a Λ-packing covering every vertex a *Λ-factor* (P₃-factor).

> **Problem (Kelmans 1984; arXiv:0910.2766, Problem 1.10).** Is it true that **(P)** λ(G) = ⌊v(G)/3⌋ for every 3-connected cubic graph G?
>
> **Conjecture (Akiyama–Kano).** Every 3-connected cubic graph whose order is divisible by 3 has a P₃-factor.
>
> Open Problem Garden: "Partition of a cubic 3-connected graphs into paths of length 2".

If (P) holds, then **Reed's domination conjecture γ(G) ≤ ⌈n/3⌉ holds for 3-connected cubic graphs** (Kelmans). That case is also open (OPG "Domination in cubic graphs"). The general cubic case was disproved by Kostochka–Stodolsky, and the 2-connected case by Kelmans.

## Prior work (checked 2026-11-25)
* Kelmans built infinitely many **2-connected** cubic bipartite planar graphs with λ < ⌊v/3⌋ (arXiv:0712.4151). He also built cyclically 6-connected graphs where a two-path strengthening fails. Neither settles the 3-connected question.
* Kelmans (arXiv:0910.2766, Thm 3.1) proved that, over the class of 3-connected cubic graphs, (P) is **equivalent** to several stronger statements:
  * (z1) a Λ-factor exists when v ≡ 0 (mod 6);
  * (z3) every edge lies in some Λ-factor;
  * (z7) G − X has a Λ-factor for every set X of 2 edges;
  * (z8) G − L has a Λ-factor for every 3-vertex path L;
  * (f1), (f2) for v ≡ 4 (mod 6): G − x, resp. G − x − e, has a Λ-factor;
  * (t2) for v ≡ 2 (mod 6): G − {x, y} has a Λ-factor for every edge xy.
* Known for claw-free cubic 3-connected graphs (Kelmans).
* We found no record of a computer search and no resolution up to Nov 2026.

## Our contributions
1. **Elementary reduction (folklore-level; priority uncertain).** If G has a Hamiltonian path, cutting it into consecutive 3-vertex segments gives ⌊n/3⌋ disjoint paths. So **any counterexample to (P) is non-traceable.**
   The smallest non-traceable 3-connected cubic graphs have 28 vertices: 1 graph on 28, 9 on 30, 126 on 32 (Goedgebeur–Ozeki–Van Cleemput–Wiener, arXiv:1806.04451, complete up to 32 vertices).
   Hence **(P) holds for every 3-connected cubic graph with ≤ 26 vertices.**
2. **Exhaustive check of the stronger equivalent claims** for all 3-connected cubic graphs with 8–22 vertices (`code/lam.c`, `code/lam22.c`; graphs from `nauty-geng -c -d3 -D3`, filtered by 3-edge-connectivity).
   * The claims checked were (z1), (z3), (z7), (z8) at n ∈ {12, 18}; (f1), (f2) at n ∈ {10, 16}; (t2) at n ∈ {8, 14, 20}; and (f1) at n = 22, over all 5 909 292 3-connected cubic graphs, i.e. all 7 319 447 connected cubic graphs filtered.
   * **No violation.** At n = 20 there are 396 150 3-connected cubic graphs.
   * These claims are not implied by traceability, so this is new evidence. By Kelmans' equivalence, any violation would have produced a counterexample to (P).
   * The checker was validated on non-3-connected cubic graphs, where it does find violations: at n = 18, 4 graphs with no Λ-factor and 3 285 edges lying in no Λ-factor.
3. **All "hard" 3-connected cubic graphs in the House of Graphs satisfy (P).** Every connected cubic graph returned by the keyword searches "2-connected non-traceable", "non-traceable", "hypohamiltonian" and "snark" that is 3-connected was checked. That is **2 444 graphs with 10–194 vertices**, including at least 345 confirmed non-traceable. Each has λ = ⌊n/3⌋ (`results/hog_checks.txt`). For n ≡ 0 (mod 3) and n ≤ 64, every edge was checked and lies in a Λ-factor; for larger graphs, 12 edges per graph were checked. We used exact backtracking for n ≤ 64 and CP-SAT (exact feasibility) for larger n.
4. **Petersen-fragment substitutions.** We replaced vertices of 3-connected cubic graphs on 4, 6 or 8 vertices by copies of the vertex-deleted Petersen graph, which is the construction behind the smallest non-traceable examples (`code/subst.py`). Up to 40 vertices this gives 140 graphs. The 1 + 5 + 37 + 1 + 5 + 50 of them that are non-traceable all satisfy (P) and, where applicable, (z3) (`results/petersen_substitutions_le40.txt`). The construction reproduces the unique 28-vertex non-traceable graph, but only 5 of the 9 at 30 vertices.

5. **Complete verification up to 30 vertices.** The House of Graphs search returns exactly **1** non-traceable 3-connected cubic graph on 28 vertices and exactly **9** on 30 vertices. These match the complete counts in arXiv:1806.04451. House of Graphs stores canonical forms, so distinct IDs are non-isomorphic graphs. All 10 satisfy (P); the nine 30-vertex graphs have P₃-factors and satisfy (z3). Combined with item 1:
   > **(P) holds for every 3-connected cubic graph with at most 30 vertices.** In particular, the Akiyama–Kano conjecture (a P₃-factor exists when 3 | n) holds for all 3-connected cubic graphs on ≤ 30 vertices.

   At 32 vertices we have only 41 of the 126 non-traceable 3-connected cubic graphs: 32 from House of Graphs and 37 from substitutions, overlapping in 28. All of them satisfy (P).

6. **The entire House of Graphs database.** All **8 471** 3-connected cubic graphs among its 30 161 graphs satisfy (P), checked by exact CP-SAT feasibility (`code/kel_hog.py`, `results/hog_all_3conn_cubic_P.txt`).
7. **Corollary for Reed's domination conjecture (3-connected cubic case; priority uncertain).** A traceable cubic graph has γ ≤ ⌈n/3⌉: take every third vertex of a Hamiltonian path. For the 10 non-traceable 3-connected cubic graphs on 28 and 30 vertices, the exact domination numbers are 8 or 9, below ⌈n/3⌉ = 10. Hence:
   > **Reed's conjecture γ(G) ≤ ⌈n/3⌉ holds for every 3-connected cubic graph with ≤ 30 vertices.**

   It also holds for all 355 non-traceable 3-connected cubic graphs with ≤ 34 vertices that we have (`code/reed.py`, `results/reed_domination_nontraceable_le34.txt`).

## What remains open
(P) itself, for n ≥ 32. The next step would be the complete list of 126 non-traceable 3-connected cubic graphs on 32 vertices, and more beyond that; this needs snarkhunter plus a traceability filter.
