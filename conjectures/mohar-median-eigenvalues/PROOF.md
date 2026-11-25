# Lower bounds for median eigenvalues of graphs of bounded degree: a computer-assisted proof

*Draft, 2026-11-25. All certificates and verification code are in this folder.*

## 1. Statement
For a simple graph G on n vertices with adjacency eigenvalues λ₁ ≥ … ≥ λₙ, the median eigenvalues are λ_h and λ_ℓ, with h = ⌊(n+1)/2⌋ and ℓ = ⌈(n+1)/2⌉.

**Mohar's conjecture** (JCTB 112, 2015). For every d ≥ 3, every graph of maximum degree d has λ_h ≤ √(d−1) and λ_ℓ ≥ −√(d−1).

**Known** (Acharya–Jiang–Zhang, arXiv:2603.27434):
* Thm 1.1: the upper side for all d ≥ 3.
* Thm 1.3: the lower side when d−1 is a perfect square.
* Thm 1.4: the lower side for d ≥ 75.

d = 3 follows from Acharya–Jeter–Jiang (arXiv:2502.13139). The open set was D₀ = {4, …, 74} ∖ {5, 10, 17, 26, 37, 50, 65}, with |D₀| = 64.

**Theorem.** For every d in the certified set D (listed in `README.md`) and every graph G of maximum degree at most d, λ_ℓ(G) ≥ −√(d−1). If D = D₀, then Mohar's conjecture holds for every d ≥ 3.

## 2. Reduction to a statement about the eigenvalue distribution
Let a = √(d−1), and let X be a uniformly random eigenvalue of G (with multiplicity). If λ_ℓ < −a, then λ_ℓ, …, λₙ are all < −a. That is n − ℓ + 1 = ⌊(n+1)/2⌋ ≥ n/2 eigenvalues. **So it suffices to prove P(X < −a) < 1/2.**

Let s = 2|E|/n be the average degree. Then:
* (M0) X ∈ [−d, d];
* (M1) E X = 0;
* (M2) E X² = s ≤ d;
* (M3) E X³ = 6t/n ≥ 0, where t is the number of triangles;
* (M4) E X⁴ = (1/n)(Σ_v (2d_v² − d_v) + 8q) ≥ 2s² − s, where q is the number of 4-cycles, by Jensen.

If s < d − 1, Cantelli's inequality gives P(X ≤ −a) ≤ s/(s + a²) < 1/2. So we may assume s ∈ [d−1, d].

**(I) Integrality.** The characteristic polynomial χ is monic in ℤ[x]. Let p ∈ ℤ[x] be nonzero, and let q be the product (with multiplicity) of the irreducible factors of χ that do not divide p. Then
  Π_{λ: p(λ) ≠ 0} p(λ) = ± Res(q, p) ∈ ℤ ∖ {0}, hence Σ_{λ: p(λ) ≠ 0} log|p(λ)| ≥ 0.

**(G) Galois orbits.** If λ is a root of an irreducible factor f of χ, then every root of f is an eigenvalue with the same multiplicity. f is monic and has only real roots in [−d, d].

## 3. Certificates
A certificate for (d, [s₁, s₂]) consists of reals c₀, …, c₄ and pairs (pⱼ, yⱼ) with pⱼ ∈ ℤ[x] and yⱼ ≥ 0, subject to c₃ ≤ 0 and c₄ ≤ 0. Set

  F(x) = Σ_{k≤4} c_k x^k − Σⱼ yⱼ Lⱼ(x), where Lⱼ(x) = log|pⱼ(x)| and Lⱼ := 0 at roots of pⱼ.

Let:
* δ₁ ≥ sup_{x∈[−d,d]} (1[x < −a] − F(x)), taken over points that are not roots of any pⱼ;
* δ₂ ≥ max over the monic, totally real irreducible factors f of the pⱼ with roots in [−d, d] of (1/deg f)·max(0, Σ_{f(r)=0}(1[r < −a] − F(r))).

Then for G with s ∈ [s₁, s₂]:

  P(X < −a) ≤ E F(X) + δ₁ + δ₂ ≤ c₀ + max(c₂s₁, c₂s₂) + c₄(2s₁² − s₁) + δ₁ + δ₂.

This uses c₁·E X = 0, c₃ E X³ ≤ 0, c₄ E X⁴ ≤ c₄(2s₁² − s₁), and −yⱼ E Lⱼ ≤ 0 from (I). The orbit term is justified by (G): an orbit of size k carrying multiplicity w contributes at most w·max(0, ·), and Σ k w ≤ n. **The certificate is valid if this total is below 1/2.**

## 4. Verification (`code/final_check.py`)
For each certificate:
1. **Signs.** Check yⱼ ≥ 0, c₃ ≤ 0, c₄ ≤ 0 and s₁ ≥ 1/4.
2. **Bound.** Compute c₀ + max(c₂s₁, c₂s₂) + c₄(2s₁² − s₁) in exact rational arithmetic from the stored doubles.
3. **δ₁.** Use `code/verify.c`: double-precision interval arithmetic with outward rounding (`nextafter` after every operation; `log` widened by 4 ulps).
   * It starts from 20 000 subintervals of [−d, d] and bisects adaptively.
   * Intervals reaching below an enclosure of −a must satisfy F ≥ 1; the others F ≥ 0.
   * Lower bounds of −yⱼ log|pⱼ| use an upper bound of |pⱼ| on the interval, so log singularities near roots only help.
   * The reported value is a rigorous upper bound on the deficiency.
4. **δ₂.** Factor each pⱼ over ℚ (sympy), keep monic, totally real factors with roots in [−d, d], and evaluate the orbit sums at 60 significant digits.
5. **Coverage.** Check that the certified intervals cover [d−1, d].

**Sanity checks.**
* The verifier reports deficiencies 0.5, 1 and 0.45109 on deliberately invalid certificates (numerical truth: 0.5, 1, 0.451086) and 0 on a valid one.
* 30-digit sampling of F − 1[x < −a] at 4·10⁵ points per certificate (d = 43, 64) stays above −5·10⁻⁸, within the certified δ₁ ≈ 1.5·10⁻⁷.

## 5. How the certificates were found (not needed for correctness)
They come from a linear program over measures supported on a grid of [−d, d], plus Galois-orbit atoms. The constraints are (M1)–(M4), and (I) for a growing family of integer polynomials.

Column generation proposes those polynomials from several sources:
* exhaustive pools of small integer polynomials, up to degree 7;
* roundings of products over clusters of the extremal measure;
* LLL-reduced integer polynomials that are small at the atoms;
* LLL-reduced integer polynomials that are small across the clusters (integer-Chebyshev type). These were essential for d = 14 and 15.

An exchange method refines the grid until the dual function satisfies F ≥ 1[x < −a] − 10⁻⁷ on a dense grid. Duals give F.

## 6. Remarks
* The margins 1/2 − (certified bound) range from about 10⁻⁶ to 10⁻². Small margins are expected: incidence graphs of projective planes attain the bound with equality.
* The method is uniform in d. For smaller d it needs richer integrality families, reflecting the Schur–Siegel–Smyth-type phenomenon that arithmetic constraints act only through polynomials of growing degree.
