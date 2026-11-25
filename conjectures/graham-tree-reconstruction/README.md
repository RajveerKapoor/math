# Graham's conjecture on tree reconstruction (iterated line graphs)

**Status: PARTIAL PROGRESS (computational verification only). NOT solved.**

## Statement
R. L. Graham's question, as recorded in Godsil–Royle, *Algebraic Graph Theory* (2001), p. 18, and on the Open Problem Garden:
> Is a tree T determined, up to isomorphism, by the integer sequence |V(T)|, |V(L(T))|, |V(L²(T))|, …, where L is the line-graph operator?

## Prior work found (2026-11-24)
* **Cooper, Kay, Swifton**, *Graham's tree reconstruction conjecture and a Waring-type problem on partitions*, arXiv:1109.0522. The number of "Graham classes" of n-vertex trees is e^{Ω((log n)^{3/2})}. The proof uses caterpillars and Prouhet–Tarry–Escott partitions.
* **Weatherspoon–Zeilberger**, *Experimenting with Graham's Tree-Line Conjecture* (web note, May 2025): verification for trees with ≤ 10 vertices.
* No claimed resolution was found. The Open Problem Garden lists it as open.

## What we did
`code/graham.py` enumerates all trees on n vertices (`nauty-gentreeg`) and computes the signature
(|V(L⁰)|, …, |V(L^{K})|, |V(L^{K+1})|) by building the iterated line graphs explicitly.
`code/deeper.py` re-examines every group of trees whose short signatures collide, using longer signatures.

| n | trees | colliding groups using terms up to L⁴ | … up to L⁵ | … up to L⁷ |
|---|---|---|---|---|
| ≤ 9 | — | 0 | 0 | 0 |
| 10 | 106 | 5 | 0 | 0 |
| 11 | 235 | 20 | 0 | 0 |
| 12 | 551 | 63 | 5 | **0** |
| 13 | 1301 | 198 | 24 | **0** |
| 14 | 3159 | 530 | 105 | **0** |
| 15 | 7741 | — | 360 | **0** |
| 16 | 19320 | — | 1323 | 4 (all separated at L⁸) |

**Result:** every tree with **at most 15 vertices** is determined by the first eight terms |V(Lᵏ(T))|, k = 0, …, 7. This extends the previously reported verification range (n ≤ 10).

**n = 16: the first eight terms no longer suffice.** We found pairs of non-isomorphic 16-vertex trees whose sequences agree for k = 0, …, 7 and first differ at k = 8, always by exactly 1 (`code/moreterms.py` computes terms up to L¹⁰ via degree moments):
* `:O`ESyTlEE\Zxvv` vs `:O`ESyTlBE\ZxuF`: both start 16, 15, 15, 17, 26, 70, 384, 4221; then 91548 vs 91549.
* `:O`ESyTb]E\ZxuF` vs `:O`ESyTbBE\ZxBv`: both start 16, 15, 16, 23, 57, 285, 2872, 57503; then 2299634 vs 2299635.

The complete n = 16 run found exactly **4** such pairs (`results/deeper_n16.txt`). All 4 separate at L⁸, each by exactly 1 (`results/n16_pairs_terms_to_L9.txt`).

**Hence every tree with at most 16 vertices is determined by the first nine terms |V(Lᵏ(T))|, k = 0, …, 8.**

**Observation:** the number of initial terms needed to separate all n-vertex trees grows with n. Terms up to L⁴ suffice for n ≤ 9, up to L⁵ for n ≤ 11, and up to L⁷ for n ≤ 14. The spider lemma below shows that no fixed finite prefix suffices for all n. It is consistent with Prouhet–Tarry–Escott-type constructions that make many initial terms agree.


## A simple mechanism for long agreements (spider lemma; priority uncertain)
Let S(c, a, b) be the spider with legs of lengths c, a, b at one centre.

**Claim.** If a + b = a′ + b′, then S(c, a, b) and S(c, a′, b′) have equal |V(Lᵏ)| for all k below roughly min(a, b, a′, b′).

*Reason.* A pendant path of length ℓ attached at v becomes, under L, a pendant path of length ℓ − 1. It is attached at the new vertex vx₁, whose neighbourhood depends only on the rest of the tree at v. By induction, while every long leg is longer than k, Lᵏ is a fixed "core" (independent of the long-leg lengths) plus pendant paths of lengths a − k and b − k. So the vertex count depends on a + b only.

**Numerical confirmation** (`code/spiders.py`, `results/spiders.txt`):
* S(1,9,9), S(1,8,10) and S(1,7,11) agree on every computed term up to |V(L⁸)|.
* S(1,6,12) separates from them at L⁸, by exactly 1.
* The two colliding 16-vertex pairs found above are of this type: S(1,6,8) vs S(1,7,7), and a two-centre analogue.

Consequence: for every K there are non-isomorphic trees whose first K terms agree. So the conjecture is about *eventual* separation; no finite prefix can suffice uniformly. This also explains why the number of terms needed grows with n. It does not decide the conjecture: in every case we computed, the sequences separate once a leg is "exhausted".

## What remains open
The conjecture itself. A disproof would need two non-isomorphic trees whose sequences agree for *all* k. By Whitney's theorem their iterated line graphs are never isomorphic, so such an agreement would have to be "numerical". A proof would need a structural reading of the full sequence.
