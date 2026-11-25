# Hong's problem (minimisers of λ₁ − d̄ are near-regular?)

**Status: PARTIAL PROGRESS (computational evidence only). NOT solved.**

## Statement
Posed by Y. Hong (1993); Problem 5 in Liu–Ning, arXiv:2305.10290.
Among connected graphs with n vertices and m edges, let G minimise λ₁(G) − 2m/n, equivalently λ₁(G), since m is fixed. Is Δ(G) − δ(G) ≤ 1?
Known: true for m = n−1, n, n+1, and whenever 2m/n is an integer (regular graphs exist and λ₁ ≥ d̄). The question is open in general.

## What we did (2026-11-24)
* **Exhaustive, all m, n ≤ 10** (`code/hong.py`). For every n ≤ 10 and every m, *every* connected graph attaining min λ₁ has Δ − δ ≤ 1. Raw output is in `results/`.
* **Sparse range, n = 11–14, m = n+2 … n+4** (where n = 14 was done up to m = 18; `code/hong_m.py`). Every minimiser has Δ − δ = 1. This covers up to 4.2·10⁷ graphs per (n, m).
* We found no counterexample. Heuristically, increasing degree variance raises λ₁ (λ₁ ≥ √(Σd²/n)), which supports a positive answer. We have no proof.

## Prior work found later (2026-11-24)
* **Cioabă, Gupta, Marques**, *On the minimum spectral radius of connected graphs of given order and size*, Special Matrices (2024), arXiv:2405.15046. They answer Hong's question affirmatively for dense graphs, m ≥ C(n−1,2) − 2, plus sporadic cases.
* arXiv:2607.17895 (2026) gives a weighted relaxation that implies Hong's statement for those (n, m) where the simple-graph minimiser attains the weighted optimum.

## An elementary proof of a (known) dense special case
**Proposition.** Let m = C(n,2) − t with 1 ≤ t ≤ n/2. Among graphs with n vertices and m edges, the unique minimiser of λ₁ is K_n minus a matching of size t. In particular Δ − δ ≤ 1.

*Proof.* Write G = K_n − H with |E(H)| = t, and let h be the number of non-isolated vertices of H, so h ≤ 2t with equality iff H is a matching.
Take the test vector y equal to a on V(H′) and b elsewhere. Then yᵀAy = (ha+(n−h)b)² − ha² − (n−h)b² − 2ta². Maximising the Rayleigh quotient over (a, b) gives
λ₁(G) ≥ Φ(s) := [n − 2 − s + √((n+s)² − 8t)]/2, with s = 2t/h ≥ 1.
Φ is strictly increasing in s, because (n+s)/√((n+s)²−8t) > 1. For H a matching, the partition {matched, unmatched} is equitable, so λ₁(K_n − tK₂) = Φ(1) exactly. Hence λ₁(G) ≥ Φ(2t/h) > Φ(1) whenever H is not a matching. ∎

This covers only part of the Cioabă–Gupta–Marques range, so it is **not new**. It was checked by brute force for all n ≤ 10 and t ≤ n/2 (`code/dense_check.py`).

## What remains open
The question itself. A proof seems to need a structural argument about extremal graphs for every (n, m).
