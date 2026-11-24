# The Akbari–Hosseinzadeh conjecture (graph energy of nonsingular graphs)

**Status: PARTIAL PROGRESS — the conjecture is NOT solved here.**
What is new here (priority uncertain; see the end of this file):
1. a reduction of the whole conjecture to a single spectral inequality ("Lemma D") about the complement graph;
2. exhaustive computer verification of the conjecture, and of Lemma D, on all graphs with at most 10 vertices; the conjecture's 11-vertex check is still running;
3. an AM–GM-with-variance energy bound (Lemma A). It settles every nonsingular graph on at most 10 vertices, but it is provably too weak for K_n minus a very sparse graph when n is large.

## Statement

Let G be a simple graph with adjacency matrix A, eigenvalues λ₁ ≥ … ≥ λₙ, energy
E(G) = Σ|λᵢ|, maximum degree Δ and minimum degree δ.

> **Conjecture (Akbari–Hosseinzadeh).** If A is nonsingular then E(G) ≥ Δ + δ, with equality iff G is complete.

The hypothesis matters: K_{Δ,δ} with Δ > δ is singular and has E = 2√(Δδ) < Δ + δ.

## Origin, attribution, prior work

* Posed by **S. Akbari and M. A. Hosseinzadeh**. The statement above follows Conjecture 21 in L. Liu, B. Ning,
  *Unsolved problems in spectral graph theory*, arXiv:2305.10290 (v3, 2023). That survey attributes it to them.
  We have **not** yet located the original paper in which it first appeared.
* **S. Al-Yakoob, S. Filipovski, D. Stevanović**, *Bounds for the energy of graphs*, Mathematics 9 (2021) 1687.
  They prove the conjecture under any one of these conditions (as summarised in the survey above):
  n ≥ Δ+δ; |det A| ≥ λ₁; 2m + n(n−1) ≥ (Δ+δ)²; λ₁ − ln λ₁ ≥ δ; Δ ≤ (n−1)^{1−1/n}.
* **S. Filipovski, R. Jajcay**: proved it for hyperenergetic graphs. **S. Akbari, A. Alazemi**: proved it for line graphs of connected graphs of order ≥ 7. (Both as reported by secondary sources; not yet read by us.)
* Priority search (2026-11-24): web search for "Akbari Hosseinzadeh conjecture energy nonsingular", for recent arXiv
  papers on energy lower bounds (e.g. arXiv:2608.22139, arXiv:2207.04599), and for the survey's later citations.
  We found **no claimed full resolution**; we have not read every paper citing the conjecture.

## 1. Computations (exhaustive, all graphs)

`code/check_energy_bound.py n res mod` enumerates connected graphs with `nauty-geng` and computes spectra in floating point.

| n | connected graphs | nonsingular non-complete violators | twin-free non-complete violators | min slack E−(Δ+δ), nonsingular |
|---|---|---|---|---|
| ≤ 9 | 273 191 | 0 | 0 | see `results/energy_bound_n3-9.txt` |
| 10 | 11 716 571 | 0 | 0 | 1.9978 |
| 11 | ≈1.0·10⁹ | running (48 chunks); 5 chunks so far, 0 violators | | |

*Twin-free* means no two vertices have the same open neighbourhood. Nonsingular graphs are twin-free, because twins give equal rows of A.
**Observation.** For n ≤ 10, every connected graph with E < Δ+δ has a pair of twins.
This suggests the stronger statement:

> **Conjecture T (twin-free strengthening).** Every twin-free non-complete graph satisfies E(G) > Δ + δ.

Floating-point caveat: the violator counts compare against a 1e-9 tolerance, and the minimum slacks are ≥ 0.74, far from the tolerance.
Singularity was tested as min|λᵢ| > 1e-7. This affects only which graphs are counted, not the twin-free statement.

## 2. Reduction to a complement inequality (Lemma D)

For a graph H, let N(H) := Σ_{λ ∈ spec(H), λ < −1} (|λ| − 1). This equals the sum of the absolute values of the negative eigenvalues of A(H)+I.

> **Lemma D (conjectural).** If H has no two *adjacent* vertices with the same *closed* neighbourhood, then
> λ₁(H) − N(H) ≤ Δ(H)/2.

**Proposition (proved).** Lemma D implies E(G) ≥ Δ(G)+δ(G) for every twin-free graph G. In particular, Lemma D implies the inequality part of the Akbari–Hosseinzadeh conjecture.

*Proof.* Let G be twin-free and not complete, and H = Ḡ its complement, with eigenvalues μ₁ ≥ … ≥ μₙ. Then A(G) = J − I − A(H). J is positive semidefinite of rank one, so Weyl's inequalities give, for i ≥ 2,
λᵢ(G) ≤ λ_{i−1}(−I − A(H)) = −1 − μ_{n−i+2}.
Hence Σ_{i≥2} (−λᵢ(G))⁺ ≥ Σ_{j=2}^{n} (1+μⱼ)⁺. G has an edge (an edgeless graph on n ≥ 2 vertices has twins), so λ₁(G) > 0. Since tr A(G) = 0,
E(G) = 2 Σ_{λ<0}|λ| ≥ 2 Σ_{j≥2} (1+μⱼ)⁺ = 2[(n−1) − μ₁ + Σ_{j≥2} (−1−μⱼ)⁺] = 2(n−1) − 2μ₁ + 2N(H).
Here we used x⁺ = x + (−x)⁺, Σμⱼ = 0 and μ₁ ≥ 0.
Also Δ(G)+δ(G) = 2(n−1) − Δ(H) − δ(H). Twin-freeness of G is exactly the hypothesis of Lemma D for H: if u ~_H v and N_H[u] = N_H[v], then N_G(u) = V∖N_H[u] = N_G(v).
So Lemma D gives μ₁ − N(H) ≤ Δ(H)/2 ≤ (Δ(H)+δ(H))/2, which is exactly what is needed. ∎

The equality characterisation ("only K_n") needs an extra strictness argument, which is **not yet written**.

**Evidence for Lemma D.** `code/check_lemma_D.py` enumerates all graphs with minimum degree ≥ 1. Isolated vertices are irrelevant to Lemma D.

| n | graphs (min deg ≥ 1) | without adjacent true twins | violations | equality cases |
|---|---|---|---|---|
| 3–9 | 274 666 | 205 913 | 0 | P₃, P₄, C₄, P₅, K₁∨C₄, C₆, CP(3), K₁∨CP(3), CP(4), K₁∨CP(4) |
| 10 | 11 730 500 | 9 808 968 | 0 | CP(5) |

(CP(k) = K_{2k} minus a perfect matching, i.e. the cocktail-party graph.) A randomized annealing search for violations
on 11–24 vertices is running.

**Easy cases of Lemma D (proved).**
* *H bipartite:* its spectrum is symmetric, so λₙ = −λ₁. Twin-freeness excludes a perfect matching (K₂-components). Hence Δ ≥ 2 on some component, λ₁ > 1, and N(H) ≥ λ₁ − 1, giving λ₁ − N(H) ≤ 1 ≤ Δ/2. (Components with Δ = 1 are K₂'s, which are excluded; if H is disconnected apply this per component, since λ₁ and Δ are maxima over components and N is additive.)
* *Regular G (so regular H):* the conjecture itself is trivial for regular G, because E ≥ 2λ₁ = 2Δ = Δ+δ.
  Equality forces λ₁ to be the only positive eigenvalue, so G is complete multipartite, and a nonsingular complete multipartite graph is complete.

## 3. An AM–GM-with-variance bound (Lemma A, proved)

Let f(x) = x − 1 − ln x and g(x) = x² − 1 − 2ln x. Both are ≥ 0 on (0,∞) and vanish only at x = 1. Let r(x) = f(x)/g(x), with r(1) = 1/4.
Then r is decreasing on (0,∞) with range (0, 1/2). *(Checked numerically on a fine grid; a written proof of the monotonicity is still TODO.)*
For 0 < x ≤ M and 0 ≤ κ ≤ r(M): x ≥ 1 + (1−2κ) ln x + κ(x²−1).

> **Lemma A.** Let G be nonsingular with m edges, and M = max_{i≥2}|λᵢ| ≤ min(λ₁, n−δ). Then
> E(G) ≥ λ₁ + n − 1 − ln λ₁ + r(M)·max(0, (2m−n) − g(λ₁)),
> and in particular E(G) ≥ max( λ₁ + n − 1 − ln λ₁ , n + r(λ₁)(2m − n) ).

*Proof.* Apply the pointwise inequality to xᵢ = |λᵢ| (i ≥ 2), and use Σ_{i≥2} ln|λᵢ| = ln|det A| − ln λ₁ ≥ −ln λ₁ (det A is a nonzero integer) and Σ_{i≥2} λᵢ² = 2m − λ₁².
The bound M ≤ n − δ comes from Weyl applied to A = J − I − A(Ḡ): λ₂(G) ≤ −1 − μₙ ≤ Δ(Ḡ) − 1 and λₙ(G) ≥ −1 − μ₁ ≥ −1 − Δ(Ḡ), where Δ(Ḡ) = n−1−δ.
For the second form, note r(λ₁)·g(λ₁) = f(λ₁). ∎

`code/check_lemma_A_cover.py` shows that Lemma A (with M replaced by min(λ₁, n−δ)) already gives E ≥ Δ+δ for **every**
nonsingular non-complete connected graph on ≤ 10 vertices. But it cannot settle the conjecture: for G = K_n − P₃ the bound falls below 2n−4 once n ≳ 45, because of the unavoidable ln λ₁ loss.
This is why we pursue Lemma D.

## What remains open

* **Prove Lemma D** (or find a counterexample). If Lemma D is true, then Conjecture T and the inequality part of Akbari–Hosseinzadeh follow.
* Strictness / equality characterisation.
* Rigorous proof that r is decreasing (routine calculus; not yet written out).

## Reproducibility

Requires `nauty` (`nauty-geng`) and `numpy`. Example: `python3 code/check_energy_bound.py 10 0 4` (one of four residue
classes), `python3 code/check_lemma_D.py 9`. Raw outputs are in `results/`.

## Priority / novelty

We have not seen Lemma A, the complement reduction, or Lemma D in the literature we checked, but we have **not** done a full
literature review. Lemma A is a fairly standard style of AM–GM refinement, so it may well be known in some form.
Please treat every "new" claim as *priority uncertain*.
