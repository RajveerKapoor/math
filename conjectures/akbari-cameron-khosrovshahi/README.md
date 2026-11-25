# Akbari–Cameron–Khosrovshahi conjecture (order vs. rank of reduced graphs)

**Status: PARTIAL PROGRESS. Rank 10 is being checked (see the bottom section). NOT a resolution.**

## Statement
A graph is *reduced* if it has no isolated vertices and no two vertices with the same neighbourhood. Its rank is the rank of its adjacency matrix over ℝ.

> **Conjecture (Akbari, Cameron, Khosrovshahi 2004).** Every reduced graph of rank r has at most
> m(r) = 2^{(r+2)/2} − 2 vertices (r even), or m(r) = 5·2^{(r−3)/2} − 2 vertices (r odd).
> The bound is attained for every r.

Known results (checked 2026-11-25):
* **Kotlov–Lovász:** order O(2^{r/2}).
* **Ghorbani–Mohammadian–Tayfeh-Rezaie** (Combinatorica; arXiv:1201.3060):
  * the unconditional bound 8m(r) + 14;
  * **if the conjecture fails, it fails at some rank ≤ 46**;
  * computer verification for **rank ≤ 9**, extending the rank ≤ 8 check of Akbari et al.
* **Haemers–Peeters:** the case where G contains an induced matching of size r/2.
* We found no resolution and no check beyond rank 9.

## Exact finite formulation (standard ideas; our implementation)
Let G be a graph of rank r.
* G has a nonsingular induced subgraph H on r vertices (a basis), and A(G) = Cᵀ A(H)⁻¹ C with C = A(G)[V(H), ·].
* Every vertex x of G is determined by its neighbourhood vector b_x on V(H), which satisfies b_xᵀ adj(H) b_x = 0.
* Two vertices are adjacent iff b_xᵀ adj(H) b_y = det H, and non-adjacent iff the value is 0.
* Reduced graphs without isolated vertices correspond to sets of distinct nonzero vectors.

Hence the maximum order of a reduced graph of rank r is r + max over nonsingular graphs H on r vertices of ω(Compat_H). Here Compat_H is the graph on admissible non-seed vectors, with edges between pairs whose form value lies in {0, det H}.

`code/ack.c` implements this with exact integers. The adjugate is obtained by rounding a floating inverse scaled by the exact Bareiss determinant, then verified by H·adj = det·I. Maximum cliques are found by exact branch-and-bound with a greedy-colouring bound.

## Validation (`results/validation_r2-9.txt`)
Over all graphs on r ≤ 9 vertices, the computed maxima are 2, 3, 6, 8, 14, 18, 30, 38 for r = 2, …, 9. These are **exactly m(r)**, which reproduces the known verification for rank ≤ 9 in under 30 s.

## Rank 10 (2026-11-25)
All 11 716 571 graphs on 10 vertices are being processed in four parallel parts. See the results section below for the outcome.
