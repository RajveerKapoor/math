# The Elphick–Linz–Wocjan conjecture (multi-eigenvalue strengthening of Bollobás–Nikiforov)

**Status: PARTIAL PROGRESS (computational evidence). NOT solved.**

## Statement
C. Elphick, W. Linz, P. Wocjan, *Two conjectured strengthenings of Turán's theorem*, Linear Algebra Appl. 684 (2024) 23–36; arXiv:2101.05229. It is Conjecture 4 in Liu–Ning, arXiv:2305.10290.
For a graph G with m edges, clique number ω, and n⁺ positive adjacency eigenvalues λ₁ ≥ λ₂ ≥ …, let l = min(ω, n⁺). Then
> λ₁² + … + λ_l² ≤ 2(1 − 1/ω) m.

When l ≤ 2 this is the Bollobás–Nikiforov inequality. That was claimed in full by Coutinho–Liu–Spier–Tang–Zhang (2026), for nonnegative edge weights. So **the new content is the case n⁺ ≥ 3, ω ≥ 3**.

## Priority / status check (2026-11-24)
* No resolution found.
* A public tracker (github.com/1337isnot1337/solved-conjectures, issue #314, opened 2026-11-24) records it as open. It also reports, unverified by us, an integer-weighted 10-vertex matrix with K₄-free support that violates the naive *weighted* rank-3 analogue. According to that issue, the weighted counterexample does not transfer to simple graphs by density scaling.
* The companion "positive square energy" conjecture of Elphick–Wocjan (√s⁺ ≤ (1−1/ω)n) is a *different* statement. It was claimed proved in arXiv:2607.18044.

## What we did
0. **Entire House of Graphs database** (30 127 graphs with edges, ≤ 250 vertices): no violation. The maximum of LHS − RHS is 6·10⁻¹², at equality cases (`../house-of-graphs-checks/`).
1. **Exhaustive check, all graphs n ≤ 10** (`code/check_elw.py`; clique numbers by bitmask enumeration).
   There are 12 005 167 graphs at n = 10. **No violation.** The maximum of LHS − RHS is ≤ 4·10⁻¹⁴, so there are many equality cases. Examples: disjoint unions of at most ω copies of K_ω, and complete balanced ω-partite graphs.
2. **Vertex-weighted blowups.** Replace each vertex u of H by an independent set of size proportional to d_u, and each edge by a complete bipartite graph. The result is a *simple* graph with the same ω and the same inertia (Sylvester). Its spectrum is governed by D^{1/2}A_H D^{1/2}. So ELW for all blowups of H is equivalent to
   max_{d>0} Σ_{i≤l} λᵢ(D^{1/2}A_H D^{1/2})² / (dᵀA_H d) ≤ 1 − 1/ω.
   We maximised this numerically (L-BFGS, several random starts; `code/blowup_search.py`):
   * ω = 3: all graphs with n ≤ 8. (An n = 9 run restricted to n⁺ ≥ 3 was started but lost in a worker restart before reporting, so n = 9 is NOT covered.)
   * ω = 4: all graphs with n ≤ 8.
   The maximum is always **exactly** 1 − 1/ω, and is never exceeded. For n⁺ ≥ 3 it is attained only by degenerate weights that collapse onto a K_ω.
3. Simple reason the weighted counterexample does not transfer: in a simple graph every edge contributes 1 to ‖A‖²_F. Emulating weight w by w-regular bipartite blocks of size N ≥ w keeps λ(B) in the spectrum, but inflates ‖·‖²_F by the factor N·Σw/Σw² ≥ 1.

## What remains open
The conjecture itself. Any proof must use the 0/1 nature of A. If the tracker's weighted counterexample is correct, the naive weighted version is false.
