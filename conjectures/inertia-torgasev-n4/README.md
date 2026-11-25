# Inertia of graphs: the Akbari–Elphick–Kumar–Pragada–Tang conjecture and Torgašev's n⁺(4)

**Status:**
* **The conjecture itself was ALREADY DISPROVED before our work**, by Chen and Li (arXiv:2605.07196, May 2026). Our counterexample (found 2026-11-25) is an **independent rediscovery**: one of our two 15-vertex graphs is their W₅.
* **NEW as far as we know: the exact value of Torgašev's function at four negative eigenvalues.**
  > **Theorem.** If a graph G has exactly 4 negative adjacency eigenvalues, then it has at most **11** positive eigenvalues. The bound is attained.
  >
  > The reduced extremal graphs are exactly **W₅, a second 15-vertex graph Γ, and W₅ + K₁, Γ + K₁**.
* This is a computer-assisted proof. Its correctness depends on the code in `code/` (checked against brute force, with exact integer inertia). **Priority is uncertain**: we found no statement of n⁺(4) = 11 in the literature as of 2026-11-25. Chen–Li (May 2026) call n⁻ = 4 "the first unsettled case".
* **NEW as far as we know: Mohammadian's conjecture holds for k = 4.** The conjecture says a reduced graph with exactly k negative eigenvalues has at most 2^{k+1} − 2 vertices.
  > **Theorem.** n(4) = 30. Every reduced graph (no isolated vertices, no two vertices with equal neighbourhoods) with exactly 4 negative eigenvalues has at most **30** vertices.
  >
  > There are exactly **4** such graphs on 30 vertices. Each has inertia (4, 22, 4).
* By the user's rules both are *numeric cases* (k = 4) of open problems, so they are **partial progress, not resolutions** of named conjectures.

## Background
For a graph G with adjacency matrix A, let In(G) = (n⁺, n⁰, n⁻) count the positive, zero and negative eigenvalues. A graph is *reduced* if no two vertices have the same open neighbourhood. Removing one of two such "twins" deletes a zero eigenvalue and changes nothing else.

* **Torgašev (1980s).** For each k, reduced graphs with n⁻ = k have bounded order. The maximal n⁺ is 1, 3, 6 for k = 1, 2, 3.
* **Akbari, Elphick, Kumar, Pragada, Tang**, *A new conjecture on the inertia of graphs*, Discrete Math. 349 (2026) 114953, arXiv:2508.01163.
  * Conjecture 1.4: **2n⁺(G) ≤ n⁻(G)(n⁻(G)+1)** for every graph. This generalises the absolute bound for strongly regular graphs; it is tight for K₂, C₅, two 9-vertex graphs, the Schläfli complement and McLaughlin.
  * Problem 3.4: is there a reduced graph with n⁻ = 4 and n⁺ = 10?
  * They verified the conjecture for n ≤ 9 and on graph databases. *Remark (ours):* for n⁻ ≤ 3 it follows from Torgašev, so a counterexample needs n⁻ ≥ 4 and n⁺ ≥ 11, i.e. ≥ 15 vertices. Those checks therefore could not have found one.
* **Chen–Li**, arXiv:2605.07196 (May 2026).
  * W_k = K_k on {a_i} ∪ the Kneser graph K(k,2) on {b_S}, with a_i ~ b_S iff i ∈ S.
  * In(W_k) = (C(k,2)+1, 0, k−1). This disproves the conjecture by an additive 1, and W₅ − a₁ answers Problem 3.4.
  * Elphick–Kumar–Pragada–Spier (arXiv:2609.06319, Sep 2026) credit the family to Charles–Farber–Johnson–Kennedy-Shaffer (2013). They prove n⁺ = Θ(n⁻^{7/3}) is possible, which refutes O(n⁻²) as well.
  * **Neither paper determines the maximum n⁺ for n⁻ = 4.**

## Our results (2026-11-25)

### 1. The structural lemmas (elementary; proofs below)
* **(L0) Bordered inertia.** Let H = G − v, and let b be v's neighbourhood vector in H.
  * If b ∉ col A(H), then In(G) = In(H) + (1, −1, 1).
  * If b = A(H)y, then In(G) = In(H) + In(−yᵀA(H)y).
  * *Proof.* Use the congruence with [[I,0],[−yᵀ,1]]. For b ∉ col, write b = Hy + z with 0 ≠ z ∈ ker H; the 2×2 block [[0,|z|²],[|z|²,c]] has one positive and one negative eigenvalue.
* **(L1)** If G is reduced and G − v is not, then **In(G − v) = In(G) − (1, −1, 1)**.
  * *Proof.* Twins u, u′ of G − v must be separated by v. Every vector of col A(G − v) has equal u- and u′-coordinates, while b does not. Apply (L0).
* **(L2) Core vertices.** If x ∈ ker A(G) and x_v ≠ 0, then In(G − v) = In(G) − (0, 1, 0). If G is also reduced, then **G − v is reduced**.
  * *Proof.* Row v of Ax = 0 gives b·x′ = 0. Also b = A(G−v)y with y = −x′/x_v, and yᵀA(G−v)y = yᵀb = 0, so (L0) gives the inertia. Reducedness follows from (L1), which would make the nullity go *up*.
* **(L3) Bondy's theorem (1972)** applied to the n distinct neighbourhoods. Every reduced graph has a vertex whose deletion leaves a reduced graph. *Consequence:* the class R_k of reduced graphs with n⁻ ≤ k, which is hereditary by interlacing, is generated from K₁ by single-vertex extensions inside R_k. We also checked directly that no reduced graph on ≤ 10 vertices fails this (`code/tc.c`).
* **(L4) Reduction to the nonsingular case.**
  * Remove twins, then delete core vertices by (L2). Every G with n⁻(G) = k contains a **nonsingular reduced** induced subgraph with the same n⁺ and n⁻.
  * Take a nonsingular reduced G with In = (p, 0, k) and order N = p + k, and delete Bondy vertices one at a time. Each deletion lowers n⁺ by at most 1. So for every M ≤ N there is a reduced induced subgraph of order M with n⁻ ≤ k and **n⁺ ≥ M − k**.

### 2. The computation
Let S(M) be the set of reduced graphs of order M with n⁻ ≤ 4 and n⁺ ≥ M − 4. By (L3) and (L4), S(M) is contained in the set of single-vertex extensions of S(M − 1).

* **Extension step (`code/extg.c`).** It runs over all 2^{M−1} neighbourhoods of the new vertex in Gray-code order and tests admissibility with (L0). Thresholds are deliberately generous (10⁻⁶), so the test can only *over*-accept. It also warns about any eigenvalue with 10⁻⁹ < |λ| < 10⁻⁵; no warnings occurred.
* **Isomorph rejection.** nauty `labelg`.
* **Exact filter (`code/exinert.c`).**
  * The characteristic polynomial is computed by Faddeev–LeVerrier in 128-bit integers, with an overflow guard.
  * Descartes' rule of signs is exact for real-rooted polynomials, which gives n⁺ and n⁻.
  * A consistency check n⁺ + n⁰ + n⁻ = n is enforced.
* **Validation.**
  * The same pipeline reproduces Torgašev's maximal orders 2, 6, 14 for k = 1, 2, 3, i.e. 3, 7, 15 including the one allowed isolated vertex. It also reproduces max n⁺ = 6 for k = 3.
  * It matches brute force (all graphs from `geng`) for every order ≤ 9 (k = 3) and for S(8), S(9), S(10) (k = 4).
  * The floating-point and exact inertia agree on every kept graph.

| M | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|
| \|S(M)\| | 10 401 | 14 424 | 10 810 | 4 473 | 993 | 110 | **2** | **0** |
| max n⁺ with n⁻ = 4 | 5 | 6 | 7 | 8 | 9 | 10 | **11** | — |

S(16) is empty, so S(M) is empty for all M ≥ 16. By (L4), a graph with n⁻ = 4 and n⁺ = p yields a member of S(p + 4). Hence **p ≤ 11**.

### 3. The extremal graphs (`results/`)
* **S(15): exactly two graphs, both with In = (11, 0, 4).** Both characteristic polynomials and inertias were verified exactly with sympy as well.
  * **W₅** (Chen–Li): graph6 `NsOgq?bDSPoxMRWfidw`; degrees 8⁵5¹⁰; χ(x) = (x−1)⁵(x²−7x+4)(x²+3x−1)⁴.
  * **Γ (new as far as we know):** graph6 `NwC[SIOSpRcuQXPiEWW`; 42 edges; degrees 6⁹5⁶; diameter 2; χ = ω + 2 = 5; χ(x) = (x−2)(x−1)⁴(x²−6x+2)(x²+3x−1)⁴. It is not isomorphic to W₅, since the degree sequences differ.
* **Structure of Γ.** Take the 9 cells of a 3×3 grid, joining two cells iff they share neither a row nor a column; this graph is ≅ K₃□K₃. Add a vertex r_i for each row and c_j for each column, with the r_i forming a triangle and the c_j forming a triangle. Join r_i and c_j to cell (i, j). Then |Aut Γ| = 72.
  * This is the same "points + disjoint pairs" pattern as W₅ (W₅: points K₅, pairs = all 2-subsets, adjacent iff disjoint). In Γ the "pairs" are the 9 edges {r_i, c_j} of K₃,₃ and the point graph is 2K₃.
  * The analogous m×m grid family Γ_m has inertia n⁻ = 2m − 2 for m ≥ 3; the computed inertias for m = 2, …, 8 are (5,0,3), (11,0,4), (18,0,6), (27,0,8), (38,0,10), (51,0,12), (66,0,14). It violates 2n⁺ ≤ n⁻(n⁻+1) **only at m = 3**.
  * A scan of the general template, with any graph H on ≤ 8 points as the pair graph and point graph K, H, H̄ or empty, never beats W_k. Its maximum n⁺ at n⁻ = 1, …, 7 is 1, 3, 6, 11, 16, 22, 29.
* **Fractional chromatic number (observation).** χ_f(Γ) = 15/4 = 1 + n⁺/n⁻, certified by matching rational primal and dual LP solutions, so Γ is an equality case of the Elphick–Wocjan fractional inertia bound. This is automatic for nonsingular graphs with α = n⁻, since α ≤ n⁻ (Cvetković) gives χ_f ≥ n/α ≥ n/n⁻ = 1 + n⁺/n⁻. One (10,0,4) graph is also tight, with χ_f = 7/2. W₅ is not tight: χ_f(W₅) = 5.
* **All reduced graphs with (n⁺, n⁻) = (11, 4) and any nullity.** By (L2), each reduces to W₅ or Γ through reduced graphs with n⁺ = 11. Extending back gives exactly W₅ + K₁ and Γ + K₁ on 16 vertices, and nothing on 17 vertices (`results/n+11_nullity1_N16.txt`). Hence every graph with n⁻ = 4 and n⁺ = 11 is a blow-up (independent twin classes) of W₅ or Γ, possibly with one isolated vertex.
* **All 110 reduced nonsingular graphs with In = (10, 0, 4)** are in `results/inertia_10_0_4_reduced_all110.txt` (cf. Problem 3.4).

### 4. Negative results on the way (before we found Chen–Li)
* The Schläfli complement cannot be extended by one vertex to increase n⁺. By (L0) this needs bᵀA⁻¹b < 0 for a 0/1 vector b; with 50A⁻¹ = 40I + 10A − 5J, the minimum over all 2²⁷ vectors is 0 (`code/extq.c`).
* No circulant graph on ≤ 40 vertices violates the conjecture (`code/circ.py`); the maximum of 2n⁺ − n⁻(n⁻+1) is 0.

### 5. n⁻ = 5 (attempted, not finished)
* **The W-family is locally maximal.** For W₅, W₆ and W₇ (21 and 28 vertices for the last two), an exhaustive Gray-code search over all 2^n neighbourhood vectors gives min bᵀA⁻¹b = 0, so no single added vertex increases n⁺ (`code/extq.c`). For W₆ the only admissible one-vertex extension with n⁻ kept at 5 is W₆ + K₁ = (16, 1, 5), and that graph has **no** admissible extension.
* **Rigidity from n⁺(4) = 11.** Let G be a nonsingular graph with In = (p, 0, 5) and p ≥ 13. Deleting any vertex gives (p−1, 0, 5), because the alternatives (p, 0, 4) and (p−1, 1, 4) would need n⁺ ≥ 12 with n⁻ = 4. So all induced subgraphs of G down to n⁺ = 12 are nonsingular with n⁻ = 5.

The same method applies to k = 5, but the nonsingular class (5, 0, 5) alone has 4.3 million reduced graphs at order 10, which is too large for this session. We know only P(5) ≥ 16 (W₆). **Determining n⁺(5) remains open.**

### 6. Mohammadian's conjecture for k = 4: n(4) = 30 (`code/ack2.c`, `code/ack3.c`)
*Background.* Torgašev showed n(k) is finite, with n(1), n(2), n(3) = 2, 6, 14. Mohammadian conjectured n(k) ≤ 2^{k+1} − 2, and the Kotlov–Lovász construction shows this would be tight. It is stated as Conjecture 2.3 in Akbari et al. and was open for k ≥ 4 as of 2026-11-25.

*Basis lemma (standard).* Let G have rank ρ.
* G has a nonsingular induced subgraph H on ρ vertices (a *basis*), and A(G) = Cᵀ A(H)⁻¹ C with C = A(G)[V(H), ·].
* By Sylvester's law, n⁺(G) = n⁺(H) and n⁻(G) = n⁻(H).
* Each further vertex x is determined by its neighbourhood vector b_x ∈ {0,1}^{V(H)}. It must satisfy b_xᵀ adj(H) b_x = 0, because there are no loops.
* Two such vertices are adjacent iff b_xᵀ adj(H) b_y = det H, and non-adjacent iff the value is 0. No other value is allowed.
* Distinct nonzero vectors give exactly the reduced graphs without isolated vertices.

Hence the reduced graphs with basis H are exactly the cliques of an explicit *compatibility graph* on the admissible vectors. Every test is exact integer arithmetic: the adjugate comes from a floating inverse, rounded, and then verified by H·adj = det·I.

*Computation.*
* By Section 2, the nonsingular graphs with n⁻ = 4 are exactly those of order 5–15: 1, 17, 295, 3 648, 10 384, 14 422, 10 810, 4 473, 993, 110, 2 graphs, **45 155** in all (`results/nonsingular_bases_nminus4_all45155.g6`).
* For each one, an exact branch-and-bound maximum-clique search (greedy-colouring bound) gives the largest reduced graph with that basis.
* *Validation:* the same code reproduces Torgašev's n(1), n(2), n(3) = 2, 6, 14 from all nonsingular bases with n⁻ = 1, 2, 3. It also reproduces the Akbari–Cameron–Khosrovshahi maxima m(r) = 2, 3, 6, 8, 14, 18, 30, 38 for ranks r = 2, …, 9.
* *Result:* the maximum over all 45 155 bases is **30** (`results/mohammadian_k4_summary.txt`). It is attained by 3 260 bases, which give **4 pairwise non-isomorphic graphs** on 30 vertices, with 155, 187, 211 and 225 edges (`results/mohammadian_k4_extremal_order30.g6`). Each has exact rank 8 and inertia (4, 22, 4).

*Refinement: maximum order by inertia.* The same computation gives, for each n⁺, the largest reduced graph with exactly k negative eigenvalues (no isolated vertices):

| k = n⁻ | n⁺ = 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 3 | **6** | 5 | | | | | | | | |
| 3 | 4 | 8 | **14** | 12 | 10 | 9 | | | | | |
| 4 | 5 | 10 | 18 | **30** | 26 | 22 | 20 | 17 | 15 | 15 | 15 |

The maximum always sits at n⁺ = n⁻, with value 2^{k+1} − 2, and the order decreases once n⁺ > n⁻. This fits the observation in `conjectures/akbari-cameron-khosrovshahi`: the ACK conjecture implies Mohammadian's conjecture for all graphs with n⁺ ≤ n⁻, so only the decreasing right half of each row needs a separate argument.

## Process note (honesty)
We searched for a counterexample before checking for later refutations of the conjecture. The check made afterwards found Chen–Li. Our counterexample is therefore *not* new, and we do not claim it. We claim only the exact value n⁺(4) = 11, the classification, and the graph Γ, all with uncertain priority.
