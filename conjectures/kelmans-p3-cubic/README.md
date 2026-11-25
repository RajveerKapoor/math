# Kelmans' problem / Akiyama–Kano conjecture: 3-vertex path factors in 3-connected cubic graphs

**Status: PARTIAL PROGRESS. (P) is verified for all 3-connected cubic graphs with ≤ 32 vertices, so the Akiyama–Kano conjecture holds for all orders below 36 (cubic orders divisible by 3 are 6, 12, …, 30, 36). NOT solved.**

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

   *(Superseded by item 8: the 32-vertex case is now complete as well.)*

6. **The entire House of Graphs database.** All **8 471** 3-connected cubic graphs among its 30 161 graphs satisfy (P), checked by exact CP-SAT feasibility (`code/kel_hog.py`, `results/hog_all_3conn_cubic_P.txt`).
7. **Corollary for Reed's domination conjecture (3-connected cubic case; priority uncertain).** A traceable cubic graph has γ ≤ ⌈n/3⌉: take every third vertex of a Hamiltonian path. For the 10 non-traceable 3-connected cubic graphs on 28 and 30 vertices, the exact domination numbers are 8 or 9, below ⌈n/3⌉ = 10. Hence:
   > **Reed's conjecture γ(G) ≤ ⌈n/3⌉ holds for every 3-connected cubic graph with ≤ 30 vertices.**

   It also holds for all 355 non-traceable 3-connected cubic graphs with ≤ 34 vertices that we have (`code/reed.py`, `results/reed_domination_nontraceable_le34.txt`).

8. **Complete verification up to 32 vertices (2026-11-25).**
   *Construction.* A **blocking fragment** is F = G′ − v, where G′ is a non-Hamiltonian cubic graph; its three *ports* are the former neighbours of v. Take a 3-connected cubic host H on 4, 6 or 8 vertices. Replace three of its vertices by blocking fragments, joining the three host edges at each replaced vertex to the three ports in every one of the 3! orders. Keep the results that are 3-connected.
   *Lemma (every such graph is non-traceable; elementary).* Suppose a Hamiltonian path Q of G has no end inside a fragment F. Then Q meets F in subpaths that enter and leave through ports. There are only 3 ports, so Q meets F in a single subpath, which is a Hamiltonian path of F between two ports a, b. Adding v gives a Hamiltonian cycle a…b v a of G′, a contradiction. So each of the three fragments contains an end of Q. A path has only two ends, so no Hamiltonian path exists.
   *Fragments used (`code/frags.py`, `results/blocking_fragments_le13.txt`).* All non-Hamiltonian 3-connected cubic graphs on 10, 12 and 14 vertices: 1, 1 and 4 graphs, decided by CP-SAT `AddCircuit`. Removing one vertex from each vertex orbit gives 25 fragments, of orders 9 (1 fragment), 11 (3) and 13 (21). On ≤ 32 vertices, three fragments of order ≥ 9 leave room only for size patterns (9,9,9) on 8-vertex hosts, (9,9,11) on 6-vertex hosts, and (9,9,13) or (9,11,11) on K₄. Order 13 is the largest fragment that can occur, which is why 14-vertex graphs G′ suffice.
   *Result (`code/subst3.py`; canonical forms by nauty `labelg`).* The construction gives exactly **1, 9 and 126** pairwise non-isomorphic 3-connected cubic graphs on 28, 30 and 32 vertices. These are *exactly* the numbers of non-traceable 3-connected cubic graphs found by the complete enumeration of Goedgebeur–Ozeki–Van Cleemput–Wiener (arXiv:1806.04451). Each constructed graph is non-traceable by the Lemma, so each constructed list **is** the complete list. As cross-checks, the 28- and 30-vertex lists coincide with the House of Graphs sets, and all 32 House-of-Graphs graphs on 32 vertices are among our 126. The lists are in `results/nontraceable_3conn_cubic_n{28,30,32}.g6`.
   *Check (`code/lam32.c`, exact backtracking; `results/P_t2_check_n32.txt`).* All 126 graphs on 32 vertices have λ = 10 = ⌊32/3⌋. They also satisfy Kelmans' stronger claim (t2): G − {x, y} has a Λ-factor for **every** edge xy. Hence:
   > **(P) holds for every 3-connected cubic graph with at most 32 vertices.**
   (The Akiyama–Kano statement concerns only orders divisible by 3. Its status is therefore unchanged: verified for orders ≤ 30, with 33 not occurring for cubic graphs and 36 the next open order.)
   *Reed.* All 126 have γ = 9 ≤ ⌈32/3⌉ = 11 (exact CP-SAT). So **Reed's domination conjecture holds for every 3-connected cubic graph with ≤ 32 vertices.** (For the 10 graphs on 28 and 30 vertices, item 7 gives γ ∈ {8, 9}, recomputed here.)
   *Dependence.* The completeness claim depends on the published count 126 from arXiv:1806.04451. Our list is a set of 126 distinct non-traceable graphs, so it equals the complete set whenever that count is right.
   *Priority.* We know of no earlier statement of (P) or of Reed's bound for 3-connected cubic graphs on 32 vertices. The fragment construction itself is standard: it is how the smallest non-traceable examples are usually built, e.g. by Grünbaum, Zamfirescu and others. Priority for the observation that it is exhaustive at these orders is uncertain.

## What remains open
(P) itself, for n ≥ 34. At 34 vertices our construction (or House of Graphs, which has 313) gives many non-traceable graphs, but no published complete count is available to certify completeness. A full proof of (P) for general n is not in sight from these methods.
