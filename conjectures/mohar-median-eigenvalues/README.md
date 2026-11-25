# Mohar's median-eigenvalue conjecture (HOMO–LUMO), maximum degree d

**Status: PARTIAL PROGRESS — NEW THEOREM (computer-assisted; priority uncertain, see below).**
* **Proved here: 61 of the 64 values of d that were open, including d = 4** (Acharya–Jiang–Zhang's Conjecture 6.1, the case they singled out). For d ∈ {4, 7, 8, 9, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 24, 25, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 38, 39, 40, 41} and for **every d with 42 ≤ d ≤ 74**, every graph of maximum degree ≤ d has median eigenvalues ≥ −√(d−1).
* Combined with Acharya–Jiang–Zhang (2026), **Mohar's conjecture holds for every d ≥ 3 except possibly d ∈ {6, 11, 12}**. Certification of most of these remaining ten is in progress (see the end of this file).

## The conjecture
Let G have n vertices, maximum degree ≤ d, and adjacency eigenvalues λ₁ ≥ … ≥ λₙ. The median eigenvalues are λ_h and λ_ℓ, with h = ⌊(n+1)/2⌋ and ℓ = ⌈(n+1)/2⌉.

> **Mohar's conjecture** (B. Mohar, *Median eigenvalues and the HOMO–LUMO index of graphs*, JCTB 112 (2015)). For d ≥ 3, the median eigenvalues of every graph of maximum degree d lie in [−√(d−1), √(d−1)].

Mohar proved the bound √d. The bound √(d−1) is attained by incidence graphs of projective planes of order d−1.

## State of the art before this work (checked 2026-11-25)
* **Acharya, Jiang, Zhang**, *Bounds on median eigenvalues of graphs of bounded degree*, arXiv:2603.27434 (March 2026):
  * the **upper side** λ_h ≤ √(d−1) for **all** d ≥ 3;
  * the **lower side** λ_ℓ ≥ −√(d−1) for triangle-free graphs, for d−1 a perfect square, and for **d ≥ 75**.
  * They state that the conjecture is confirmed "for all but 64 values of d": the open set is d ∈ {4, …, 74} ∖ {5, 10, 17, 26, 37, 50, 65}. They single out d = 4.
* d = 3 is settled by Acharya–Jeter–Jiang (subcubic graphs).
* Chen–Wang–Zhang (arXiv:2608.09353, Aug 2026) prove two-sided bounds only for restricted classes (Δ ≤ 4 with mad ≤ 8/3; triangle-free graphs of low average degree; K₄- or K₂,₃-minor-free graphs). They do not touch the open values of d for general graphs.
* We found no later work closing any open d (searches 2026-11-25). Priority is nevertheless uncertain.

## Our method: an arithmetic moment linear program with rigorous certificates
Let X be uniform on the eigenvalues of G, a = √(d−1) and s = average degree. A violation λ_ℓ < −a means at least ⌊(n+1)/2⌋ ≥ n/2 eigenvalues are < −a, i.e. **P(X < −a) ≥ 1/2**. We prove P(X < −a) < 1/2 using only the following valid facts:

1. X ∈ [−d, d]; E X = 0; E X² = s ≤ d. For s < d − 1, Cantelli gives P(X ≤ −a) ≤ s/(s + a²) < 1/2, so only **s ∈ [d−1, d]** matters.
2. E X³ = 6·#triangles/n ≥ 0.
3. E X⁴ = (1/n)[Σ_v(2d_v² − d_v) + 8·#C₄] ≥ 2s² − s, by Jensen.
4. **Integrality.** The characteristic polynomial χ is monic in ℤ[x]. For any nonzero p ∈ ℤ[x], let q be the product of the irreducible factors of χ that do not divide p. Then Π_{λ: p(λ)≠0} p(λ) = ±Res(q, p) is a nonzero integer, so **E[log|p(X)| ; p(X) ≠ 0] ≥ 0**.
5. **Galois orbits.** An eigenvalue that is a root of an irreducible factor f forces every root of f to be an eigenvalue with the same multiplicity. So f must be monic, since its roots are algebraic integers, and totally real.

**Certificate.** For each d and each s-interval [s₁, s₂] we produce a function

  F(x) = c₀ + c₁x + c₂x² + c₃x³ + c₄x⁴ − Σⱼ yⱼ log|pⱼ(x)|

with yⱼ ≥ 0, c₃ ≤ 0 and c₄ ≤ 0. Then for every admissible spectrum,

  P(X < −a) ≤ E F + δ₁ + δ₂ ≤ c₀ + max(c₂s₁, c₂s₂) + c₄(2s₁² − s₁) + δ₁ + δ₂, where:

* δ₁ is a rigorous bound on max_{x∈[−d,d]} (1[x < −a] − F(x)). It is computed by outward-rounded double-precision interval arithmetic with adaptive bisection (`code/verify.c`). Near roots of pⱼ the term −yⱼ log|pⱼ| → +∞, which only helps.
* δ₂ is the Galois-orbit deficiency at exact roots of the pⱼ, where log|pⱼ| is excluded from the constraint. It equals max_f max(0, Σ_{roots r of f}(1[r < −a] − F̃(r)))/deg f, evaluated at 60 digits.

**Finding certificates.** Column generation over integer polynomials (degree ≤ 5, small coefficients) supplies the pⱼ (`code/orblp.py`). Atoms at every admissible Galois orbit are included, so the LP is a genuine relaxation. An exchange-method grid refinement follows (`code/exch.py`). The LP only *finds* certificates; correctness rests entirely on the checks below.

**Independent final check (`code/final_check.py`).** For every certificate it:
* re-reads only (d, s₁, s₂, c₀..c₄, pⱼ, yⱼ);
* asserts the signs;
* recomputes the bound in exact rational arithmetic;
* re-runs the interval verifier and the orbit check;
* confirms that the certified intervals cover [d−1, d].

**Sanity checks.**
* The verifier reports the exact deficiency on hand-made false certificates (0.5, 1, and 0.45109 against numerical 0.45109) and 0 on a valid one.
* 30-digit spot checks of the d = 43 and d = 64 certificates at 4·10⁵ points find a worst F − 1[x < −a] of −5·10⁻⁸, inside the certified δ₁ ≈ 1.5·10⁻⁷.

## Results (`certificates/cert3_d*.json`, `results/final_check_*.txt`)
| d | certified max P(X < −√(d−1)) over s ∈ [d−1, d] |
|---|---|
| 4 | 0.4997997 (11 s-intervals; integer polynomials up to degree 5) |
| 7, 9, 13, 16, 18, 19, 21–25, 27, 28, 30–36, 38–41 | 0.4995–0.4999990 (each in `results/final_check_small.txt`) |
| 42–49, 51–64, 66–74 | between 0.4996 and 0.4999991 (each listed in `results/final_check_42_74.txt`) |

The margins are small (down to 8.8·10⁻⁷ at d = 64) but fully accounted for: every quantity in the bound is either exact or rigorously enclosed.

**Theorem (computer-assisted).** Let d ∈ {4, 7, 8, 9, 13, 14, 15, 16, 18, 19, 20, 21, 22, 23, 24, 25, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 38, 39, 40, 41} ∪ {42, …, 74}. Then every graph of maximum degree at most d satisfies λ_{⌈(n+1)/2⌉} ≥ −√(d−1). Together with Acharya–Jiang–Zhang, Mohar's conjecture holds for all d ≥ 3 except possibly d ∈ {6, 11, 12}.

**Note on the polynomial families.** Small d need larger integer-polynomial pools: quadratics with constant term up to about 8d, and polynomials of degree up to 7. Some useful constraints are non-monic, e.g. 2x² + x − 34. Candidates targeted at clusters of the current extremal measure also help.

## Why smaller d is harder (and what remains)
* With moments and integrality alone, the valid LP value at s = d is just above 1/2 for several d < 42: d = 4 (0.5012), 8 (0.5011), 20 (0.5003), 22, 30, 33, 35, 38, 40, 41 (0.50000–0.5001).
* The worst measures mix Paley-type spectra with clusters just below −√(d−1). For example, Paley(13) at d = 6 has 6/13 of its eigenvalues equal to (−1−√13)/2 < −√5.
* An exhaustive check of all connected 4-regular graphs with ≤ 15 vertices and all graphs of max degree 4 on ≤ 12 vertices (`code/med.c`) finds a maximum fraction of 0.44 below −√3, so the conjecture looks true for d = 4. A proof needs stronger constraints, such as higher walk counts or local (per-vertex) spectral measures.

## Reproduce
```
gcc -O2 -o verify code/verify.c -lm
python3 code/final_check.py 'certificates/cert3_d*.json'     # independent re-verification of all certificates
python3 code/certify3.py <d>                                    # regenerate certificates for one d (LP + exchange + checks)
```

## d = 14, 15 (formerly the hardest cases; now PROVED)
* For d = 15 the refined LP bound is below 1/2 for every average degree s ≤ 14.995 (0.499928 at s = 14.995), but **0.500007 at s = 15**.
* For d = 14 it fails only for s ≥ 13.99.
* So the only graphs not covered there are regular or nearly regular. The extremal measure mimics a 15-regular graph on about 217 vertices whose eigenvalues lie in three narrow bands, at −3.80…−3.76, ≈3.17 and ≈4.17.
* Larger polynomial pools, degree-10 LLL polynomials fitted to the atoms, and the closed-5-walk identity tr A⁵ = 10c₅ + 30t + 10Σ_T Σ_{v∈T}(d_v − 2) did not move this value.
* What worked was **integer-Chebyshev LLL**: lattice reduction for integer polynomials that are small across whole clusters, with sample points spread over each cluster and weighted by cluster mass. This found degree-5 constraints that push the bound below 1/2. With a per-d polynomial bank, both d = 14 (max 0.499791) and d = 15 (max 0.499895) are certified.
