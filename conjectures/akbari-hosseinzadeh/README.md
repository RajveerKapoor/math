# The Akbari–Hosseinzadeh conjecture (energy of nonsingular graphs)

**Status: ALREADY (CLAIMED) RESOLVED IN THE LITERATURE — not counted as a new solution here.**

* **Priority:** S. A. Mojallal, *Rank–Average-Degree Bound for Graph Energy*, arXiv:2608.22139.
  v1 was posted 22 Aug 2026 and v2 on 25 Aug 2026. It is an unrefereed preprint as far as we know.
  It proves E(G) ≥ rank(A) + d̄ − 1 for every graph of order n ≥ 5. For nonsingular G this gives E ≥ n − 1 + d̄ ≥ Δ + δ.
  We found this paper only *after* doing the work below; our initial priority check missed it.
* **What this folder adds:**
  1. an **independent, computer-assisted proof** of the conjecture (inequality and equality case) by a *different* method. It has been self-audited but not refereed.
  2. independent exhaustive checks: of the conjecture for all connected graphs with n ≤ 11, and of Mojallal's stronger bound for all graphs with n ≤ 10.
  3. a conjectural strengthening (twin-free graphs, "Conjecture T"), and a conjectural complement inequality ("Lemma D") that would imply it. As far as we can tell, both are still open.

## Statement

G is a simple graph with adjacency matrix A, eigenvalues λ₁ ≥ … ≥ λₙ, energy E(G) = Σ|λᵢ|, m edges, average degree d̄ = 2m/n,
maximum degree Δ and minimum degree δ.

> **Conjecture (Akbari–Hosseinzadeh).** If A is nonsingular then E(G) ≥ Δ + δ, with equality iff G is complete.

Attribution: S. Akbari and M. A. Hosseinzadeh. It is stated as Conjecture 21 in Liu–Ning, arXiv:2305.10290.
Earlier partial results are by Al-Yakoob–Filipovski–Stevanović (*Mathematics* 9 (2021) 1687); Filipovski–Jajcay (hyperenergetic graphs); Akbari–Alazemi (line graphs);
Akbari–Dabirian–Ghasemi (arXiv:2207.04599: bipartite graphs, planar graphs, and d̄ ≤ n − 2 ln n − 3); and Akbari et al. (MATCH 86, integer spectral radius).

## Independent proof (summary)

Notation: H = Ḡ is the complement, with eigenvalues μ₁ ≥ … ≥ μₙ, max/min degree Δ_H, δ_H and m̄ edges. Write
N(H) := Σ_{μ<−1}(|μ|−1). This is the total magnitude of the negative eigenvalues of A(H)+I.
Further: f(x) = x−1−ln x, g(x) = x²−1−2ln x, r(x) = f(x)/g(x) (with r(1) = 1/4), and
ρ := (δ−1+√((δ+1)²+4(2m−δn)))/2. ρ is the Hong–Shu–Fang upper bound for λ₁ (JCTB 81 (2001) 177–183, connected graphs).

**Elementary facts.**
* (F1) r is strictly decreasing on (0,∞), with 0 < r < 1/2 and r(x) ≥ 1/(2(x+1)) for x ≥ 1.
  *Proof.* f′g − fg′ = −((x−1)/x)(x²−1−2x ln x). Also x²−1−2x ln x = x(x − 1/x − 2ln x) has the sign of x−1, because x − 1/x − 2ln x has derivative (1−1/x)² ≥ 0 and vanishes at 1.
  Next, 2f − g = −(x−1)² ≤ 0. Finally, 2(x+1)f − g = x²−1−2x ln x ≥ 0 for x ≥ 1. ∎
* (F2) Nonsingular ⇒ no twins (two vertices with equal open neighbourhoods give equal rows).
  Hence H has no *adjacent true twins*. If G is not complete, H has an edge uv and a vertex z adjacent to exactly one of u, v, so H contains an induced P₃.
  By Cauchy interlacing (Ky Fan), N is monotone under induced subgraphs, so N(H) ≥ N(P₃) = √2−1.
  Also δ ≤ n−3. Otherwise H would be a nonempty matching, and the ends of a matching edge would be twins in G.
* (F3) Weyl. A(G) = J − I − A(H), and J is positive semidefinite of rank one. So λᵢ(G) ∈ [−1−μ_{n+1−i}, −1−μ_{n+2−i}] for i ≥ 2. In particular:
  max_{i≥2}|λᵢ(G)| ≤ n−δ, and E(G) = 2Σ_{λ<0}|λ| ≥ 2[(n−1) − μ₁ + N(H)].

**Lemma A (AM–GM with variance).** If G is nonsingular, M = max_{i≥2}|λᵢ| and 0 ≤ κ ≤ r(M), then
E(G) ≥ λ₁ + n − 1 − ln λ₁ + κ[(2m−n) − g(λ₁)].
*Proof.* By (F1), x ≥ 1 + (1−2κ)ln x + κ(x²−1) for 0 < x ≤ M. Sum this over |λᵢ|, i ≥ 2.
Use Σ_{i≥2} ln|λᵢ| = ln|det A| − ln λ₁ ≥ −ln λ₁ (det A is a nonzero integer), and Σ_{i≥2}λᵢ² = 2m−λ₁². ∎
With λ₁ ≤ ρ and ρ² = (δ−1)ρ + δ + (2m−δn), one gets (2m−n) − g(λ₁) ≥ (δ−1)(n−1−ρ). We also have M ≤ min(ρ, n−δ).
Taking κ = r(min(ρ, n−δ)), or κ = 0, gives
**E ≥ (d̄ − ln d̄) + (n−1) + K, where K := r(min(ρ, n−δ))·max(0, (δ−1)(n−1−ρ)).** (★)

**Lemma P (pinching).** Let P = I − J/n. The pinching inequality gives E(G) ≥ 1ᵀA1/n + ‖PAP‖_*. Now PAP = −P(I+A_H)P, so we may test against S = sign(I+A_H). After algebra (verified numerically to 5·10⁻¹⁴):
E(G) ≥ 2(n−1) − 2d̄_H + 2N(H) − [4q + (1+d̄_H)(2p+p₀)]/n.
Here q = 1ᵀ(I+A_H)⁻1, and p, p₀ are the squared norms of the projections of 1 onto the negative and null eigenspaces of I+A_H.
For each component K of H with h_K vertices, the bound 1ᵀB₊1 ≤ β_max|P₊1|² gives
q_K + (1+μ₁(K))(p_K+p₀_K) ≤ h_K(μ₁(K) − d̄_K).

**Proof of the theorem.** Disconnected nonsingular graphs follow from the connected case, because energies add and each component has δ ≥ 1, so the inequality is strict.
Let G be connected, nonsingular and not complete.
1. **n ≤ 11: exhaustive computer check** (`code/check_energy_bound.py`): all 1 018 690 327 connected graphs on ≤ 11 vertices (n = 11: 1 006 700 565 graphs, 48 residue classes, completed). Minimum slack E−(Δ+δ) over non-complete nonsingular graphs ≥ 0.96 (≥ 2.14 at n = 11). See `results/energy_bound_n11.txt`.
2. **Δ+δ ≤ n:** by AM–GM, E ≥ n|det A|^{1/n} ≥ n ≥ Δ+δ. Equality would force A² = I, i.e. G = K₂.
   From now on Δ+δ ≥ n+1, so δ ≥ 2, and D := Δ_H = n−1−δ ≥ 2.
3. **Case A: 2m̄ ≤ n/4.** Then d̄_H ≤ 1/4. The non-isolated part of H has h ≤ 2m̄ ≤ n/4 vertices, and every component with an edge has μ₁ ≥ 1.
   Lemma P gives E ≥ 2(n−1) + 2N(H) − (4/n)Σ_K h_K μ₁(K) ≥ 2(n−1) − D + 2N(H) > 2(n−1) − D − δ_H = Δ+δ, using (F2).
4. **Case B, D = 2.** The components of H are isolated vertices, paths P_k (k ≥ 3) and cycles C_k (k ≥ 4); K₂ and K₃ are excluded by (F2).
   By (F3) it suffices to show N(H) > μ₁(H) − 1 − δ_H/2. Let K be a component with μ₁(K) = μ₁(H).
   * Odd cycle: N ≥ 2(2cos(π/5)−1) > 1 = μ₁−1.
   * Bipartite K: N(K) ≥ μ₁−1, with equality iff λ₂(K) ≤ 1, i.e. K ∈ {P₃,P₄,P₅,C₄,C₆}. Another nontrivial component adds ≥ √2−1, and δ_H ≥ 1 also gives strictness.
   The remaining graphs are complements of K ∪ tK₁ with K in that list, t ≥ 1 and (Case B) n < 8|E(K)|. These are finitely many, and they are checked directly for n ≥ 12 (`code/sanity_pinching_and_exceptions.py`; min slack 2.17).
5. **Case B, D ≥ 3.** We must show Ψ := ε − ln(δ+ε) + K > 0. Here ε = d̄ − δ ∈ [0, D − 1/4); the upper limit is exactly the Case B condition. We took the worst case Δ = n−1 and used (★).
   * ε ≥ ln n is trivial.
   * **12 ≤ n ≤ 20 000:** certified on a cell decomposition of ε (`code/certify_caseB2.py`). The bracket ε − ln(δ+ε) increases in ε and K decreases, so on [a,b] we have Ψ ≥ (a − ln(δ+a)) + K(b). Over 1.6·10⁹ cells the minimum lower bound is **+0.00233** (attained at n = 26), far above floating-point error.
   * **n > 20 000: analytic.** Use ρ ≤ δ + min(nε/(δ+1), √(nε)) and r(x) ≥ 1/(2(x+1)). The sub-cases are:
     (δ+1 ≥ n/2, D ≤ 4 ln n) K > (n−4)/(16(8ln n+4)) ≥ ln n;
     (δ+1 ≥ n/2, D > 4 ln n) K ≥ 0.075n − 0.3;
     (δ+1 < n/2, δ ≤ √n/4) use λ₁ ≥ √Δ ≥ 0.99√n in the κ = 0 bound;
     (δ+1 < n/2, δ > √n/4) K > n/(60√(ln n)).
     Each of these is ≥ ln n > ln(δ+ε) − ε. Details are in `PROOF.md`.

Equality is impossible in every non-complete case above. For K_n, E = 2(n−1) = Δ+δ. ∎

The full write-up with every inequality spelled out is in [`PROOF.md`](PROOF.md).

## Computations (all reproducible)

| check | scope | outcome | file |
|---|---|---|---|
| E ≥ Δ+δ, nonsingular, connected | all graphs n ≤ 10 (11.7 M at n = 10) | 0 violations | `results/energy_bound_n*.txt` |
| same | n = 11 (1 006 700 565 graphs) | 0 violations; min slack 2.14 (nonsingular), 1.99 (twin-free) | `results/energy_bound_n11.txt` |
| twin-free strengthening (Conjecture T) | connected n ≤ 10 (and n = 11 run) | 0 violations | same files |
| Lemma D (complement inequality) | all graphs n ≤ 10 | 0 violations; equality cases P₃,P₄,P₅,C₄,C₆,CP(k),K₁∨CP(k) | `results/lemma_D_*.txt` |
| Mojallal's bound E ≥ rank + d̄ − 1 | all graphs 5 ≤ n ≤ 10 | 0 violations (n = 4: only P₄ and the paw fail, as the paper states) | `results/mojallal_bound_*.txt` |
| Case B, D ≥ 3 certification | 12 ≤ n ≤ 20 000 | min cell lower bound +0.00233 | `results/certify_caseB2_n12-20000.txt` |
| Lemma A, HSF, Weyl, pinching identities | ≈3000 random graphs | hold up to rounding | `results/sanity_*.txt` |

## Still open (as far as we know)

> **Conjecture T.** Every twin-free non-complete graph satisfies E(G) > Δ + δ.

> **Lemma D (conjecture).** If H has no two adjacent vertices with the same closed neighbourhood, then λ₁(H) − N(H) ≤ Δ(H)/2.
> Equivalently: Σ_{i≥2} min(1, −λᵢ(H)) ≤ Δ(H)/2.

Lemma D ⇒ Conjecture T, by (F3). Mojallal's theorem does not cover singular twin-free graphs.
Lemma D is proved here for bipartite H and for Δ(H) ≤ 2. It has been checked on all graphs with ≤ 10 vertices, and a random search on 11–24 vertices found no counterexample.

## Audit notes / caveats

* The proof is **computer-assisted** in two places: the exhaustive check for n ≤ 11, and the floating-point cell certification for 12 ≤ n ≤ 20 000. The certification uses IEEE doubles, not interval arithmetic. The minimum margin 2.3·10⁻³ exceeds the rounding error by > 10¹⁰, but a fully formal proof would redo it with interval arithmetic.
* External results used: Weyl/Cauchy interlacing, the pinching inequality and trace-norm duality (standard), and the Hong–Shu–Fang bound (2001).
* Nothing here is refereed. Mojallal's preprint has priority for the resolution.
