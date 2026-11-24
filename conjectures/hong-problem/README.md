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

## What remains open
The question itself. A proof seems to need a structural argument about extremal graphs for every (n, m).
