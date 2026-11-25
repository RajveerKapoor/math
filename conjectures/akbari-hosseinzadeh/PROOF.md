# Independent proof of the Akbari–Hosseinzadeh conjecture (computer-assisted)

**Priority:** the conjecture was already (claimed) resolved by S. A. Mojallal, arXiv:2608.22139 (Aug 2026), by a different route.
This file gives an independent argument. It is self-audited, not refereed.

**Theorem.** If G is a simple graph whose adjacency matrix A is nonsingular, then E(G) ≥ Δ(G) + δ(G), with equality iff G is complete.

Notation as in `README.md`: n, m, d̄ = 2m/n, eigenvalues λ₁ ≥ … ≥ λₙ of A.
For the complement H we write A_H, μ₁ ≥ … ≥ μₙ, m̄ = |E(H)|, d̄_H = 2m̄/n, Δ_H = n−1−δ, δ_H = n−1−Δ, D := Δ_H,
and N(H) := Σⱼ (−1−μⱼ)⁺.
Further, f(x) = x−1−ln x, g(x) = x²−1−2ln x, r = f/g with r(1) = 1/4.

---

## 0. Reductions

**Disconnected G.** If G = G₁ ∪ … ∪ G_k (k ≥ 2), each Gᵢ is nonsingular, since det A = ∏ det Aᵢ. A nonsingular graph has no isolated vertex, so each Δᵢ ≥ δᵢ ≥ 1.
Assume the theorem for connected graphs, and let G₁ have Δ₁ = Δ. Then
E(G) = Σ E(Gᵢ) ≥ Σ(Δᵢ+δᵢ) ≥ (Δ + δ₁) + (Δ₂+δ₂) > Δ + δ. So we may assume G is connected.

**(F2) No twins.** Equal open neighbourhoods give equal rows of A, so nonsingular graphs are twin-free.
For H = Ḡ this says no edge uv of H has N_H[u] = N_H[v].
* If G ≠ K_n, H has an edge uv, and some z ∉ {u,v} is adjacent to exactly one of u, v. Then {u,v,z} induces P₃ in H.
* N(·) is monotone under induced subgraphs. Indeed N(X) = max_{0⪯Y⪯I} −tr(XY) (Ky Fan), applied to X = I + A_H, and restricting Y to a coordinate subspace gives the induced subgraph.
  Hence **N(H) ≥ N(P₃) = √2 − 1**.
* δ ≤ n−3. If δ ≥ n−2, H is a nonempty matching, and for a matching edge uv we get N_G(u) = V∖{u,v} = N_G(v).

**(F3) Weyl.** A = X + J with X = −I − A_H and J = 11ᵀ ⪰ 0 of rank one. Hence λᵢ(X) ≤ λᵢ(A) ≤ λ_{i−1}(X) for i ≥ 2, where λ_k(X) = −1 − μ_{n+1−k}. Consequences:
* (a) For i ≥ 2: λ₂ ≤ −1 − μₙ ≤ D − 1 and λₙ ≥ −1 − μ₁ ≥ −1 − D. So M := max_{i≥2}|λᵢ| ≤ D+1 = n−δ.
  Also M ≤ λ₁ (Perron–Frobenius).
* (b) tr A = 0 gives E = 2Σ_{λ<0}|λ|. We have λ₁ > 0 and (−λᵢ)⁺ ≥ (1+μ_{n+2−i})⁺ for i ≥ 2. Since x⁺ = x + (−x)⁺ and Σμⱼ = 0,
  E ≥ 2Σ_{j=2}^{n}(1+μⱼ)⁺ = 2[(n−1) − μ₁ + N(H)].

**(F1) Properties of r.** We claim r is strictly decreasing on (0,∞), 0 < r < 1/2, and r(x) ≥ 1/(2(x+1)) for x ≥ 1.
Write h(x) = x − 1/x − 2ln x. Then h(1) = 0 and h′ = (1−1/x)² ≥ 0, so h has the sign of x−1.
* f′g − fg′ = −((x−1)/x)·x·h(x) < 0 for x ≠ 1, so r is decreasing.
* 2f − g = −(x−1)² ≤ 0, so r ≤ 1/2.
* 2(x+1)f − g = x·h(x) ≥ 0 for x ≥ 1, which is the lower bound.

**Pointwise inequality.** For 0 < x ≤ M and 0 ≤ κ ≤ r(M): f(x) = r(x)g(x) ≥ r(M)g(x) ≥ κ g(x). Equivalently
x ≥ 1 + (1−2κ) ln x + κ(x²−1).

## 1. Lemma A and the Hong–Shu–Fang (HSF) bound

**Lemma A.** For nonsingular G and κ ∈ [0, r(M)]:
E ≥ λ₁ + n − 1 − ln λ₁ + κ·[2m − λ₁² − (n−1) + 2 ln λ₁].

*Proof.* Apply the pointwise inequality to xᵢ = |λᵢ| for i ≥ 2, which are all nonzero. Then use:
* Σ_{i≥2} ln|λᵢ| = ln|det A| − ln λ₁ ≥ −ln λ₁, since det A ∈ ℤ∖{0};
* 1 − 2κ ≥ 0;
* Σ_{i≥2}λᵢ² = 2m − λ₁². ∎

**HSF** (Hong–Shu–Fang, J. Combin. Theory Ser. B 81 (2001) 177–183). For connected G,
λ₁ ≤ ρ := (δ−1+√((δ+1)²+4X))/2 with X := 2m − δn.
Then ρ² = (δ−1)ρ + δ + X. Using 2 ln λ₁ ≥ 0 and λ₁ ≤ ρ, the bracket in Lemma A satisfies
2m − λ₁² − (n−1) + 2ln λ₁ ≥ nδ + X − ρ² − n + 1 = (δ−1)(n−1−ρ).

**Consequence (★).** Choose κ = r(min(ρ, n−δ)) if (δ−1)(n−1−ρ) > 0, and κ = 0 otherwise. This choice is admissible because M ≤ min(ρ, n−δ) and r is decreasing.
Also λ₁ ≥ d̄ ≥ 1, and t ↦ t − ln t is increasing on [1,∞). Therefore
E ≥ (d̄ − ln d̄) + (n−1) + K, where K := r(min(ρ, n−δ))·max(0, (δ−1)(n−1−ρ)).
If instead we use λ₁ ≥ √Δ in the κ = 0 bound, we get E ≥ √Δ − ½ ln Δ + n − 1.

## 2. Lemma P (pinching)

Let P = I − J/n and B := I + A_H. The pinching inequality ‖A‖_* ≥ ‖QAQ‖_* + ‖(I−Q)A(I−Q)‖_* holds for an orthogonal projection Q.
Take Q = J/n. Since PAP = −PBP,
E(G) ≥ 2m/n + ‖PBP‖_* ≥ 2m/n + tr(PBP·S) for S = sign(B), because ‖S‖ ≤ 1.

Write 1 = Σ c_k u_k in an eigenbasis (β_k, u_k) of B, and set
q = Σ_{β<0}|β|c², p = Σ_{β<0}c², p₀ = Σ_{β=0}c².
Expanding,
tr(PBPS) = ‖B‖_* − (2/n)1ᵀ|B|1 + (1ᵀB1)(1ᵀS1)/n²,
where ‖B‖_* = n + 2N(H), 1ᵀB1 = n + 2m̄, 1ᵀ|B|1 = n + 2m̄ + 2q, 1ᵀS1 = n − 2p − p₀.
Together with 2m/n = n−1−d̄_H this yields
**E(G) ≥ 2(n−1) − 2d̄_H + 2N(H) − [4q + (1+d̄_H)(2p+p₀)]/n.**
The exactness of this identity was checked numerically on 300 random graphs (error ≤ 5·10⁻¹⁴).

*Per-component bound.* B is block diagonal over the components K of H. For a component with h_K vertices and m_K edges,
h_K + 2m_K = 1_Kᵀ B 1_K ≤ (1+μ₁(K))(h_K − p_K − p₀_K) − q_K, so
q_K + (1+μ₁(K))(p_K + p₀_K) ≤ h_K(μ₁(K) − d̄_K).
Isolated vertices have B = [1] and contribute nothing.

## 3. The proof

Let G be connected, nonsingular and not complete.

**Step 1 (n ≤ 11).** Exhaustive enumeration of connected graphs (`code/check_energy_bound.py`, all residue classes). There are no violators. The minimum slack over non-complete nonsingular graphs is ≥ 0.96 (attained at n = 4) and is ≥ 1.1 for 5 ≤ n ≤ 10.

From now on n ≥ 12. (The argument below also works for many smaller n, but we do not need that.)

**Step 2 (Δ+δ ≤ n).** By AM–GM and |det A| ≥ 1, E ≥ n ≥ Δ+δ. Equality forces |λᵢ| = 1 for all i, so A² = I, which makes G a perfect matching; connected means G = K₂, which is complete. So from now on Δ+δ ≥ n+1. In particular δ ≥ 2, and by (F2) D ≥ 2.

**Step 3 (Case A: 2m̄ ≤ n/4).** Then d̄_H ≤ 1/4, and every component with an edge has μ₁(K) ≥ 1, so 1+d̄_H ≤ 2(1+μ₁(K)). Hence
4q_K + (1+d̄_H)(2p_K+p₀_K) ≤ 4h_K(μ₁(K) − d̄_K).
Lemma P then gives
E ≥ 2(n−1) + 2N(H) − (4/n)Σ_K h_K μ₁(K) + (2/n)Σ_K h_K d̄_K ≥ 2(n−1) + 2N(H) − 4hD/n,
where h ≤ 2m̄ ≤ n/4 is the number of non-isolated vertices of H. By (F2), N(H) > 0, so
E > 2(n−1) − D ≥ 2(n−1) − D − δ_H = Δ + δ.

**Step 4 (Case B: 2m̄ > n/4, and D = 2).** H has maximum degree 2. Its components are paths P_k and cycles C_k; K₂ and K₃ are excluded by (F2).
By (F3b) it suffices to show N(H) > μ₁(H) − 1 − δ_H/2. Let K be a component with μ₁(K) = μ₁(H).
* K = C_k with k ≥ 5 odd: μ₁ = 2, and the eigenvalue −2cos(π/k) ≤ −2cos(π/5) has multiplicity 2, so N(K) ≥ 2(2cos(π/5)−1) ≈ 1.236 > 1.
* K bipartite (a path, or an even cycle): the spectrum is symmetric and μ₁(K) ≥ √2, so N(K) = Σ_{λ>1}(λ−1) ≥ μ₁−1, with equality iff λ₂(K) ≤ 1. Among P_k (k ≥ 3) and C_{2j} (j ≥ 2) this happens exactly for P₃, P₄, P₅, C₄, C₆. In the equality case, strictness comes from any other nontrivial component (which adds ≥ √2−1 to N(H)) or from δ_H ≥ 1.
* What remains is H = K ∪ tK₁ with K ∈ {P₃, P₄, P₅, C₄, C₆} and t ≥ 1. Case B gives n < 8|E(K)| ≤ 48. These finitely many graphs with 12 ≤ n < 48 are checked directly; the minimum of E − (Δ+δ) is 2.17 (`code/sanity_pinching_and_exceptions.py`).

**Step 5 (Case B: 2m̄ > n/4, and D ≥ 3).** Put ε = d̄ − δ. Since 2m̄ = n(D − ε), Case B means ε < D − 1/4.
We use Δ ≤ n−1 and (★). It suffices to prove
Ψ(n,δ,ε) := ε − ln(δ+ε) + K(n,δ,ε) > 0, for δ ∈ [2, n−4] and ε ∈ [0, D−1/4),
where ρ = (δ−1+√((δ+1)²+4nε))/2.
If ε ≥ ln n, then ε − ln(δ+ε) > 0 because δ+ε = d̄ ≤ n−1. So assume ε < ln n.

*(i) 12 ≤ n ≤ 20 000: certified computation* (`code/certify_caseB2.py`).
ε − ln(δ+ε) is increasing (since δ+ε ≥ 1). K is non-increasing in ε, because ρ increases, r decreases and (n−1−ρ) decreases. Hence on a cell [a,b],
Ψ ≥ a − ln(δ+a) + K(b).
Starting from 8 equal cells per (n,δ) and refining where needed, every cell lower bound is ≥ **0.002335** (1.6·10⁹ cells; the worst cell has n = 26).
Arithmetic is IEEE double; the margin exceeds rounding error by many orders of magnitude.

*(ii) n > 20 000: analytic.* We use ρ ≤ δ + nε/(δ+1) and ρ ≤ δ + √(nε) (both from √(a²+b) ≤ a + min(b/2a, √b)), r(x) ≥ 1/(2(x+1)) (F1), and ε < ln n. It suffices to show K ≥ ln n.
* (ii-a) δ+1 ≥ n/2. Then nε/(δ+1) = ε + εD/(δ+1) ≤ ε + 2εD/n.
  * If D ≤ 4 ln n: 2εD/n < 8(ln n)²/n ≤ 1/8, so n−1−ρ ≥ (D−ε) − 1/8 > 1/8. Also r(min(ρ,D+1)) ≥ 1/(2(4ln n+2)) and δ−1 ≥ n/2 − 2. Hence
    K > (n−4)/(16(8ln n+4)). This is ≥ ln n for n ≥ 20 000: (n−4) − 128(ln n)² − 64 ln n is positive at n = 20 000 and increasing beyond.
  * If D > 4 ln n: ε < D/4 and 2εD/n ≤ ε (as D ≤ n/2), so n−1−ρ ≥ D/2. Also r ≥ 1/(2(D+2)). Hence
    K ≥ (n/2−2)·D/(4(D+2)) ≥ (3/20)(n/2−2) ≫ ln n.
* (ii-b) δ+1 < n/2.
  * If δ ≤ √n/4: from Δ ≥ n+1−δ we get Δ ≥ n − √n/4. The κ = 0 form gives E ≥ √Δ − ½ln Δ + n − 1. Moreover √Δ − ½ ln Δ ≥ 0.99√n − ½ ln n > √n/4 ≥ δ ≥ Δ + δ − (n−1), so E > Δ+δ.
  * If δ > √n/4: ρ < δ + √(n ln n), so n−1−ρ > n/2 − √(n ln n) ≥ n/3. Also r(min(ρ,D+1)) ≥ 1/(2(δ+√(n ln n)+1)). Since (δ−1)/(δ+c) increases in δ,
    K > (n/6)(√n/4−1)/(√n/4+√(n ln n)+1) ≥ (n/6)(√n/5)/(2√(n ln n)) = n/(60√(ln n)) ≥ ln n.
In every case K ≥ ln n > ln(δ+ε) − ε, so Ψ > 0.

**Equality.** Every non-complete case above gives strict inequality. E(K_n) = 2(n−1) = Δ+δ. ∎

## 4. Audit checklist (self-review)

* [x] Each external tool is standard or cited: Weyl/Cauchy interlacing, Ky Fan, the pinching inequality, trace-norm duality, HSF 2001.
* [x] Lemma A, HSF and Weyl were checked numerically on ≈3000 random graphs (`results/sanity_lemmaA_hsf_weyl.txt`).
* [x] The pinching identity and the per-component bound were checked numerically (`results/sanity_pinching_and_exceptions.txt`).
* [x] The worst case Δ = n−1 in Step 5 is legitimate: the requirement Δ+δ−n+1 ≤ δ, and (★) does not depend on Δ.
* [x] The Case A/B split covers everything, and Case B with D = 2 vs D ≥ 3 covers everything (D ≥ 2 by (F2)).
* [x] Interval arithmetic: the 15 cells whose floating-point lower bound is < 0.05 (all with D = 3) were re-checked with `mpmath.iv` at 40 digits (`code/interval_check_lowcells.py`). The rigorous minimum is 0.0023349637918… Every other cell has float margin ≥ 0.05, which exceeds any plausible rounding error (< 10⁻⁹) by orders of magnitude.
* [ ] Not done: independent human review.
