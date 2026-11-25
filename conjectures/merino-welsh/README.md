# Merino–Welsh conjecture (graph version)

**Status: ATTEMPT (exploratory computation only). NOT solved. No counterexample found.**

## Statement
> **Conjecture (Merino–Welsh 1999).** For every connected loopless bridgeless graph G,
> max(T_G(2,0), T_G(0,2)) ≥ T_G(1,1).
>
> Equivalently: max(#acyclic orientations, #totally cyclic orientations) ≥ #spanning trees.

## Prior work (checked 2026-11-25)
* The matroid version is **false** (Beke–Csáji–Csikvári–Pituk, Adv. Math. 2024, arXiv:2311.01932).
* The graph version is open, as far as we found.
* Known cases: Thomassen proved it for sparse graphs (|E| ≤ 16|V|/15) and for dense graphs. Noble–Royle proved the multiplicative form for series–parallel graphs.
* Csikvári (Europ. J. Combin. 2026) improved Jackson's inequality.

## What we computed
`code/mw2.c` computes three exact counts by subset dynamic programming, all in O(3ⁿ):
* τ = T(1,1), by the matrix-tree theorem;
* #acyclic orientations = T(2,0), via a(S) = Σ_{I indep ⊆ S} (−1)^{|I|+1} a(S∖I);
* #strongly connected orientations = T(0,2), via the source-component recurrence 2^{e(S)} = Σ_{∅≠T⊆S} (−1)^{c(T)+1} ∏_{K comp of G[T]} f(K) · 2^{e(S∖T)}.

The last DP was validated against brute force for cubic graphs with n ≤ 14.

Per-vertex growth rates on random d-regular graphs (`results/`):

| d | τ^{1/n} at n = 18 (limit) | T(2,0)^{1/n} | T(0,2)^{1/n} | max/τ at n = 18 |
|---|---|---|---|---|
| 3 | ≈ 2.13 (→ 4/√3 ≈ 2.309) | ≈ 2.67 | ≈ 2.08 | ≈ 60–90 |
| 4 | ≈ 3.00 (→ 27/8 = 3.375) | ≈ 3.29 | **≈ 3.485** | ≈ 15–17 |
| 5 | ≈ 3.83 (→ 4.21) | ≈ 3.82 | ≈ 5.30 | ≈ 340 |
| 6 | ≈ 4.62 (→ 5.12) | ≈ 4.25 | ≈ 7.75 | ≈ 10⁴ |

(Limits for τ are McKay's (d−1)^{d−1}/(d(d−2))^{d/2−1}.)

**Observation.** For 4-regular graphs of large girth, the totally cyclic count, about 3.485ⁿ, beats the spanning-tree count, 3.375ⁿ·poly(n), by only about 3% per vertex. Acyclic orientations, about 3.29ⁿ, lose to spanning trees asymptotically. This is the tightest regime we saw. Graphs with average degree near 4 but irregular degrees, for example mixing degrees 3 and 5, would be the natural place to look for a graph counterexample. We did not pursue this further.

## Biregular and mixed-degree graphs (where the margin is thinnest)
Exact counts for small graphs are in `results/biregular_mixed_exact.txt`. Asymptotic spanning-tree rates come from sparse log-determinants of large random (a,b)-biregular graphs with n ≈ 2–4·10³ (`code/treerate*.py`). The totally cyclic rate uses the heuristic 2^{m/n}·∏(1 − 2^{1−d})^{share}, which matches the exact values within about 1% where we can check.

| family | τ-rate (asymptotic) | totally cyclic rate | acyclic rate (exact, n ≈ 16–18; still increasing) |
|---|---|---|---|
| (3,5)-biregular | ≈ 3.04 | ≈ 2.99 (**below τ**) | ≈ 3.11 |
| (3,6)-biregular | ≈ 3.24 | ≈ 3.265 (exact) | ≈ 3.27 |
| (3,7)-biregular | ≈ 3.37 | ≈ 3.49 | n/a |
| 4-regular | ≈ 3.37 | ≈ 3.485 | ≈ 3.29 (**below τ**) |

So in each family at least one orientation count beats spanning trees, but by margins as small as about 1% per vertex. The totally cyclic rate drops below τ for (3,5), while acyclic orientations drop below τ for 4-regular graphs.
A graph counterexample, if one exists, would plausibly come from a degree distribution where both cross below τ simultaneously. We did not find one. Proving a lower bound on acyclic-orientation growth rates for such families would be the next step.
