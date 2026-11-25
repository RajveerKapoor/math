# Fajtlowicz's Randić-index/radius conjecture (Graffiti, 1988)

**Status: PARTIAL PROGRESS (reductions + computations; verified for n ≤ 11). NOT solved.**

## Statement
Randić index: R(G) = Σ_{uv∈E} (d_u d_v)^{−1/2}. Radius r(G), diameter d(G).
> **Conjecture (Fajtlowicz, Graffiti 1988).** For every connected graph G, R(G) ≥ r(G) − 1.

Stronger form (Caporossi–Hansen 2000): R(G) ≥ r(G) for all connected G except even paths. For P_{2k}, R − r = √2 − 3/2.

## Prior work (as reported in Deng–Tang–Zhang, arXiv:1210.2543, and Doig, arXiv:2107.00071)
* Trees (Caporossi–Hansen); unicyclic, bicyclic and tricyclic graphs (Liu–Gutman; You–Liu).
* Chemical graphs Δ ≤ 4, with R − r ≥ −1/2 (Cygan–Pilipczuk–Škrekovski 2012).
* Cyclomatic number ≤ 4, via the harmonic index (Deng–Tang–Zhang); cacti (Doig 2021).
* Graphs with ≤ 10 vertices (You–Liu).
* Best general bound: R(G) ≥ d(G)/2 (Dvořák–Lidický–Škrekovski, European J. Combin. 2011), hence R ≥ r/2.

## Our observations (2026-11-24)
1. **Reduction (one line; priority uncertain).** Since r ≤ d, the bound R ≥ d/2 gives R ≥ r − 1 whenever **d ≥ 2r − 2**. So the conjecture is open only for "cycle-like" graphs with **d ≤ 2r − 3**. Trees always have d ∈ {2r−1, 2r}, so they fall in the easy range.
   Neither of the two surveys we read records this observation. It is elementary, so it may well be known.
2. **Exhaustive computation, connected graphs with n ≤ 9** (`code/randic2.py`; distances by repeated matrix products):
   * min R − (r−1) = √2 − 1/2 ≈ 0.914, attained exactly by the even paths P₄, P₆, P₈;
   * the harmonic index H also satisfies H ≥ r − 1 (min slack 5/6);
   * R ≥ d/2 holds, with min slack √2 − 1;
   * the "hard" class d ≤ 2r − 3 is rare: 0, 1, 4, 39 and 500 graphs for n = 5, …, 9. All of them satisfy even the stronger **R ≥ r**, with equality only for even cycles.

## Update (2026-11-25): the R′ route and the "bag" frontier
Let R′(G) = Σ_{uv∈E} 1/max(d_u, d_v) ≤ R(G). Dvořák–Lidický–Škrekovski (DLS) prove R′(G) ≥ d(G)/2. Cygan–Pilipczuk–Škrekovski (CPS, MATCH 67 (2012); IMFM preprint 1141, 2011) prove R′(G) ≥ r(G) − 1/2 for chemical graphs (Δ ≤ 4). Since R ≥ R′, the inequality

> **(★)** R′(G) ≥ r(G) − 1/2 for every connected graph G

would imply Fajtlowicz's conjecture.

**CPS's reduction (their Sections 3–5, which work for any Δ).** A minimal counterexample to (★) is a tree of "bags" joined by paths. Their proof uses Δ ≤ 4 only in Proposition 4.3. So (★), and hence Fajtlowicz's conjecture, follows from:

> **Bag conjecture (CPS Prop. 4.3 without the degree bound).** Let H be a *bag*: deleting the leaves of H leaves a bridgeless graph C = C(H) on ≥ 3 vertices (the core); every vertex has at most one leaf neighbour; and deleting any edge of C strictly increases R′(H). Then R′(H) ≥ r(C) + 1.

CPS write that the general case "eluded us". We found no later resolution in literature searches up to Nov 2026. **So this is now the precise open frontier.**

### New computations (this session)
* **The whole House of Graphs database** (30 161 curated "interesting" graphs with ≤ 250 vertices, downloaded 2026-11-25 via its public API) was checked. All 29 723 connected graphs satisfy Fajtlowicz's R ≥ r − 1, the stronger (★) R′ ≥ r − 1/2, and the Caporossi–Hansen form R ≥ r (except even paths). Minimum slack: 0.914 for R − r + 1; 0 for (★) and for Caporossi–Hansen, attained at an even path and an even cycle respectively (`code/fajt_hog.py`).
* **(★) holds for every connected graph with n ≤ 11.** That is 1 006 700 565 graphs at n = 11 (`code/rr.c`, `results/rprime_vs_radius_n11.txt`). Hence **Fajtlowicz's conjecture holds for all graphs with n ≤ 11**, improving the n ≤ 10 verification of You–Liu. The minimum of R′ − r is exactly −1/2, attained only in the classes (r, d) with d = 2r − 1 and in (2, 3).
* **The bag conjecture holds for every bag whose core has ≤ 9 vertices.** There are 1, 5, 12, 80, 504 and 5 468 bags for cores of 4, …, 9 vertices (`code/bags2.c`, `results/bags_cores_le9.txt`). The minimum slack R′(H) − r(C) − 1 is 0. It is attained only by K_{2,3} with a leaf at each of its five vertices. For 9-vertex cores the minimum slack is already 1.
* **One-step reduction lemma, verified but not proved.** For every graph with d ≤ 2r − 2 there is a "safe move": deleting a non-bridge edge, or a non-cut vertex, without increasing R′ or decreasing r. Checked on all graphs with n ≤ 10 (3.9 M graphs with d ≤ 2r − 2) and on about 74k structured or random graphs with ≤ 32 vertices (`code/onestep.c`, `code/fam*.py`). If proved, this lemma together with DLS (applied after the moves reach d ≥ 2r − 1) would prove (★).
* **Proved (our Lemma P).** Suppose a vertex b has two pendant trees and the deepest vertex ℓ₂ of the shallower one is radius-critical, i.e. r(G − ℓ₂) < r(G). Then d(G) ≥ 2r(G) − 1. (Proof sketch: the centre certifying criticality of ℓ₂ must lie in the deeper pendant tree S₁. Then the rest of the graph lies within distance depth(ℓ₂) of b, so G has the same eccentricities on S₁ ∪ {b} as the tree S₁ ∪ {b} plus a pendant path. Compare that tree's radius and diameter.) Consequence: in a graph with no safe move and d ≤ 2r − 2, every pendant tree is a path and each vertex carries at most one. This is consistent with CPS's Lemma 3.2.

### Further properties of a minimal counterexample G₀ to (★) (proved here; elementary, priority uncertain)
Take G₀ minimizing |V| + |E|. Call an operation *safe* if it yields a smaller connected graph G′ with R′(G′) − r(G′) ≤ R′(G₀) − r(G₀). A safe operation would give a smaller counterexample, so G₀ admits none.
1. *Every non-bridge edge e satisfies R′(G₀ − e) > R′(G₀) and r(G₀ − e) = r(G₀).* For any non-bridge edge, the change in R′ is −1/max(d_u, d_v) + k_u/(d_u(d_u−1)) + k_v/(d_v(d_v−1)) ≤ 1/min(d_u, d_v) ≤ 1/2. So if deleting e raised the radius, the deletion would be safe.
2. *Every leaf is radius-critical* (r(G₀ − ℓ) = r(G₀) − 1). Deleting a leaf never increases R′ (DLS).
3. *Pendant trees are paths, at most one per vertex.* This follows from Lemma P and (5). **Correction (2026-11-25):** an earlier version of this item also claimed that pendant paths have length 1 and attach only at vertices of degree ≥ 3. That claim was **wrong**. Deleting the end leaf of a pendant path lowers R′ by 1/2 but lowers r by 1, so the smaller graph need not be a counterexample. Pendant paths of any length remain possible.
   Moreover, *the centre certifying that a pendant-path end is radius-critical never lies on that path*. If it did, the rest of the graph would lie within r − 1 − s of the attachment vertex, giving d ≥ 2r − 1 as in Lemma P.
4. *Every cut vertex splits G₀ into exactly two components* (CPS Lemma 3.2).
5. *d(G₀) ≤ 2r(G₀) − 2* (DLS).
6. *Single-bag case with leaves only.* (Valid only when every pendant path has length 1; see the correction in item 3.) Suppose G₀ is one bridgeless core B plus single leaves. If r(G₀) = r(B), then a radius-critical leaf would force a centre with eccentricity < r(B) in B, which is impossible. So r(G₀) = r(B) + 1, and every leaf base w has a centre c of B with d(c, w) = r(B), where w is the only leaf base at that distance from c. Here (★) needs only **R′(G₀) ≥ r(B) + 1/2**, weaker than the CPS bag inequality. In this situation, K_{2,3} with five leaves is not a minimal counterexample, because its leaves at the degree-2 core vertices are not radius-critical.

### A reduction for graphs with one bridgeless component (conditional)
Suppose G₀ is a minimal counterexample consisting of a single bridgeless component plus single leaves (pendant paths of length 1 only). Then G₀ is a bag in which *every* leaf is radius-critical (facts 2 and 6). This would be ruled out by:

> **Lemma C (conjectured).** In every bag H, some leaf ℓ satisfies r(H − ℓ) = r(H).

*Evidence.* Lemma C holds for all 6 070 bags whose core has ≤ 9 vertices: none has all leaves radius-critical (`code/bagcrit.c`). It also holds for about 5 000 random bags with cores of 6–14 vertices (`code/randbag.py`); see `results/bags_allleaves_critical.txt`. In the case r(H) = r(C) it is proved (fact 6). No simple local rule identifies the non-critical leaf: the leaf at a vertex of minimum degree, of maximum degree, or of degree 3 can each be critical (`code/bagrule.py`). Per-layer weight bounds are also false: BFS layers from a centre can carry R′-weight as small as 0.2 (`code/layers.c`).
*A proved mechanism behind Lemma C (dominated pairs).* Suppose x ≠ x′ are leaf bases with N_C(x) ⊆ N_C[x′]. Then every vertex c ≠ x satisfies d(c, x) ≥ d(c, x′). So the leaf at x′ is never the *unique* farthest vertex from a centre c ≠ x. If r(H) ≥ 3, c = x cannot be a centre that witnesses it either, so that leaf is not radius-critical. Such a pair exists in all but 9 of the 6 070 bags with cores of ≤ 9 vertices (`code/dompair.c`). In the 9 exceptions, a non-critical leaf exists for a different reason: the far set of every relevant centre contains two leaf bases.
**If Lemma C holds, then a minimal counterexample cannot be a single bridgeless component plus single leaves.** (An earlier version claimed more, namely all graphs with one bridgeless component. That claim relied on the incorrect part of item 3 and is withdrawn.) The case of longer pendant paths, and the case of several bags, still need the CPS bag inequality or a new argument.

### A sharper sufficient condition: "Theorem D" (conjectured; would imply the bag conjecture)
For a bag H with core C, S = set of leaf bases and d = degrees in H:

> **Theorem D (conjectured).** If |C| ≥ 5, then R′(H) ≥ γ_c(C)/2 + 2. Here γ_c is the connected domination number of the core, equivalently |C| minus the maximum number of leaves of a spanning tree of C.

*Why it suffices (proved).* Take a minimum connected dominating set Q of C, a spanning tree of C[Q], and attach every other vertex as a leaf. This tree has diameter ≤ |Q| + 1, so r(C) ≤ ⌈(γ_c + 1)/2⌉ ≤ γ_c/2 + 1. Hence Theorem D gives the bag inequality R′(H) ≥ r(C) + 1. The single bag with |C| = 4 satisfies the bag inequality directly, with slack 5/12. **So Theorem D ⇒ CPS bag conjecture ⇒ (★) ⇒ Fajtlowicz's conjecture.**

*Equivalent local form.* Use R′(H) = |C|/2 + ½ Σ_{w∈S} 1/d_w − ½ Σ_{uv∈E(C)} |1/d_u − 1/d_v|. Then Theorem D reads L_max(C) + Σ_{w∈S} 1/d_w ≥ 4 + Σ_{uv∈E(C)} |1/d_u − 1/d_v|. It is exactly tight on K_{2,3} with five leaves, and trivial whenever R′(H) ≥ |C|/2 + 1.

*Evidence* (`results/theoremD_evidence.txt`):
* It holds for all bags with 5 ≤ |C| ≤ 9. The minimum slack is 0, 2/3, 1.10, 1.33 and 1.83 for |C| = 5, …, 9.
* It holds for about 26 000 random bags with cores of ≤ 14 vertices; worst slack 2/3 (`code/randbag2.py`).
* It holds under much weaker hypotheses than the bag axioms. Assume only that (LM) no core vertex is locally minimal in H and (A33) no two degree-3 vertices are adjacent. Then it holds for all 2-edge-connected cores with 5–8 vertices (55 853 configurations at |C| = 8). Dropping (A33) gives failures only at |C| = 5. Dropping (LM) gives many failures (`code/dagger4.c`).
* The two obvious explicit constructions of a small connected dominating set do **not** suffice; both are in `code/qcons.py`. Any proof must produce near-optimal trees, since the inequality is tight on K_{2,3}.

### An even more local sufficient condition: "Theorem E" — **FALSE (retracted 2026-11-25)**
> **Retraction.** Theorem E below is false, even for bags. Counterexample (`code/twolevel.py`):
> * take a hub p with a leaf, adjacent to q₁, …, q₁₀;
> * join each cyclically consecutive pair q_i, q_{i+1} by 5 "ears" q_i–x–q_{i+1}, each x carrying a leaf.
>
> This is a genuine bag with 61 core vertices. Its slack in Theorem E is −0.485. The analogous bags with (t, k) = (12, 6), (14, 7), (16, 8) have slack −3.85, −8.53, −14.55. The reason: every 2-packing holds only one of p, q₁, …, q_t, so the star bonus grows like t, while the degree-irregularity cost grows like t·k.
> These bags satisfy Theorem D comfortably (γ_c ≤ t + 1 = 11 against 2R′ − 4 = 49.5), because a spanning tree can hang every ear as a leaf. The small-case evidence below is therefore *not* a reliable indicator, and **Theorem E must not be used**. Theorems D and D\* stand as conjectures; we know of no counterexample to them.

(Original, now-refuted text kept for the record:)
Let P range over 2-packings of the core, i.e. sets of vertices pairwise at distance ≥ 3. A spanning tree containing the full stars at all vertices of P has ≥ 2 + Σ_{p∈P}(deg_C(p) − 2) leaves. So Theorem D, and hence everything above it, follows from

> **Theorem E (conjectured).** Under (LM) and (A33), and in particular for every bag with |C| ≥ 5:
> Σ_{w∈S} 1/d_w − Σ_{uv∈E(C)} |1/d_u − 1/d_v| + max_P Σ_{p∈P} (deg_C(p) − 2) ≥ 2.

Here deg_C(v) − 2 counts extra leaves of a star, and the edge sum is the degree irregularity of the core. This is a purely local statement about degrees and distances ≤ 2.
*Evidence* (`code/pack.c`, `results/theoremE_evidence.txt`): it holds for **all** 2-edge-connected cores with 5–9 vertices under (LM) + (A33). That is 2 637 766 configurations at |C| = 9, and every bag is among them. The minimum slack is 1/3 for |C| = 6, …, 9, so it does not grow, and infinite tight-ish families may exist. Over bags alone the minimum slack is 0, 2/3, 1/2, 2/3 and 5/6 for |C| = 5, …, 9.
**Chain of implications:** Theorem D ⇒ CPS bag conjecture ⇒ (★) R′ ≥ r − 1/2 ⇒ Fajtlowicz's conjecture R ≥ r − 1. Each arrow is proved, the second by CPS Sections 3–5. (The extra step "Theorem E ⇒ Theorem D" is valid, but Theorem E is false; see the retraction above.)

### The cleanest formulation found: D* (conjectured; a statement about *all* connected graphs)
> **D\* (conjectured).** Let C be any connected graph with n ≥ 7 vertices, and S ⊆ V(C). Let H be C with one pendant leaf added at each vertex of S. Suppose (LM) every core vertex outside S has a core neighbour of strictly smaller H-degree. Then **γ_c(C) ≤ 2R′(H) − 4**.

* D\* needs neither 2-edge-connectivity nor (A33) nor the bag edge conditions. Every bag satisfies its hypotheses, so **D\* ⇒ Theorem D ⇒ bag conjecture ⇒ (★) ⇒ Fajtlowicz**.
* *Verified for every connected graph with 7, 8 or 9 vertices and every admissible S.* That is 3 829, 83 545 and 3 407 187 configurations, with minimum slack 1/3, 1/3 and 1/2 (`code/dstar.c`, `results/dstar_evidence.txt`). For n = 6 there is a single exception, EEiW (slack −1/6); for n = 5 there are three.
* *Corona special case* (S = V, so H = C∘K₁): γ_c(C) ≤ 2R′(C∘K₁) − 4 holds for every connected graph with 6–9 vertices. The minimum slack is 0, 1/3, 2/3 and 1, attained by paths, for which R′(P_n∘K₁) = 2n/3 and γ_c = n − 2 (`code/corona.c`).
* *Proved reduction steps.* For a minimal counterexample to D\*:
  * (i) Every w ∈ S has no strictly lower core neighbour. Otherwise delete w's leaf: R′ does not increase (DLS), γ_c is unchanged, and (LM) is preserved.
  * (ii) In the corona setting, deleting a core vertex v that is locally minimal in C lowers R′ by at least 1/(deg v + 1), and γ_c(C) ≤ γ_c(C − v) + 1 for non-cut v. So deleting a degree-1 core vertex (with its leaf) is always a valid induction step.
* *A deletion-closed variant (Theorem G, conjectured).* For **all** connected C with n ≥ 7 and **all** S, with no (LM) hypothesis: γ_c(C) ≤ 2R′(H) − 4 + (3/2)·λ(H). Here λ is the number of leafless core vertices with no strictly lower neighbour. This holds for all connected graphs with 7, 8 and 9 vertices and all S, with minimum slack 1/3, 1/3 and 1/2 (`code/dcorr.c`, `results/theoremG_n9.txt`; about 1.3·10⁸ configurations at n = 9). The coefficient 3/2 is the smallest of those tried that works for all three sizes. It is the natural statement for an inductive proof, since its class is closed under vertex deletion.

#### Notes on an inductive proof of the corona case (attempt; incomplete)
Induct on (n, |E|) with these moves, each of which preserves the inequality γ_c(G) ≤ 2R′(G∘K₁) − 4:
* (M1) delete a degree-1 vertex of G with its leaf; R′ drops by ≥ 1/2 and γ_c rises by ≤ 1;
* (M2) delete an edge whose removal does not raise R′; γ_c cannot rise;
* (M3) delete a non-cut vertex whose removal lowers R′ by ≥ 1/2;
* (M4) delete a non-cut vertex v with ΔR′ ≥ 0 that has a "dominated partner" w, i.e. N(w) ∖ {v} ⊆ N(v). Every connected dominating set of G − v of size ≥ 2 then dominates v, so γ_c does not rise.

The base case is n = 6, verified. On every connected graph with ≤ 9 vertices, some move applies (`code/corind2.c`). **But the move lemma fails in general.** In the corona of the subdivided K₅:
* each vertex deletion lowers R′ by only 1/3;
* subdivision vertices have no dominated partners;
* every edge deletion raises R′.

The inequality itself holds there with large slack (γ_c = 8 against 2R′ − 4 = 12.67, verified by computer). So a proof needs multi-vertex moves or a global argument.

#### Why simple certificates for D\* fail (negative results, 2026-11-25)
* *Upward forest.* Point every vertex to its highest-degree higher neighbour, then join the trees greedily. The resulting tree violates the D\* bound in 8 of 3 829 configurations at n = 7 and in 29 of 83 545 at n = 8, by up to 0.83 (`code/upforest.c`). In these cases the optimal connected dominating set uses low-degree connectors.
* *1-swap local optima.* A spanning tree admitting no leaf-increasing edge swap can still violate the bound: 41 configurations at n = 7 and 170 at n = 8 (`code/localopt.c`).
* So D\* is tight enough at small n that a proof must use genuinely global structure. Alternatively, use an argument valid for n ≥ 10, where the slack observed on random and structured graphs is large (`code/dstar_big.py`, worst ≈ 1.9 even with heuristic γ_c upper bounds), combined with the exhaustive n ≤ 9 base.
* *Deletion-then-DLS approach.* Delete leaves and then cycle edges at locally minimal vertices, which keeps R′ non-increasing, aiming for a long tree with leaves at both ends, then apply DLS. This stalls for the same reason as the safe-move approach: bags admit no R′-non-increasing core-edge deletion until leaves are removed, and removing leaves destroys the "+2" at the path ends.

### A pointed version: "Theorem F" (conjectured; bag-specific)
> **Theorem F (conjectured).** In every bag H, for *every* vertex z of maximum degree, R′(H) ≥ ecc_C(z) + 1.

Since r(C) ≤ ecc_C(z), this also implies the bag conjecture. It holds for all bags with cores of ≤ 9 vertices. The minimum slack is 0, 1/3, 1/12, 3/10 and 7/12 for |C| = 5, …, 9, tight only at K_{2,3} (`code/eccz2.c`, `results/theoremF_evidence.txt`). Unlike Theorems D and E, it **fails** under (LM) + (A33) alone, with slack −1/4 at |C| = 8. So the bag edge conditions are essential for it. Layer-by-layer versions also fail: prefix or suffix sums of BFS-layer weights from z can fall below the layer count.

### Natural strengthenings that are FALSE (checked by computer)
* R′(G) ≥ (γ_c(G) + 1)/2, where γ_c is the connected domination number. This would imply (★) because r ≤ ⌊γ_c/2⌋ + 1. Counterexample: `G?`FEc` (n = 8, edges 04 06 07 15 16 17 26 37 67), with γ_c = 4 and R′ = 29/12 < 5/2.
* For bags, R′(H) ≥ d(C) + 1. Counterexample: core `DF{` with three leaves, R′ − d(C) − 1 = −1/4.

## What remains open
The bag conjecture, or (★) directly; the facts above say a minimal counterexample is very rigid. (Original formulation:) Prove R ≥ r − 1 for connected graphs with d ≤ 2r − 3. For self-centred graphs (d = r) this asks for R ≥ d − 1, about twice the Dvořák–Lidický–Škrekovski bound.
