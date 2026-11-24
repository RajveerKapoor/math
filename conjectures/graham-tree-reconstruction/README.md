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
| 16 | 19320 | — | (run in progress) | ≥ 2 groups agree through L⁷ |

**Result:** every tree with **at most 15 vertices** is determined by the first eight terms |V(Lᵏ(T))|, k = 0, …, 7. This extends the previously reported verification range (n ≤ 10).

**n = 16: the first eight terms no longer suffice.** We found pairs of non-isomorphic 16-vertex trees whose sequences agree for k = 0, …, 7 and first differ at k = 8, always by exactly 1 (`code/moreterms.py` computes terms up to L¹⁰ via degree moments):
* `:O`ESyTlEE\Zxvv` vs `:O`ESyTlBE\ZxuF`: both start 16, 15, 15, 17, 26, 70, 384, 4221; then 91548 vs 91549.
* `:O`ESyTb]E\ZxuF` vs `:O`ESyTbBE\ZxBv`: both start 16, 15, 16, 23, 57, 285, 2872, 57503; then 2299634 vs 2299635.

So these pairs are separated, and they are not counterexamples. The full n = 16 run is in progress.

**Observation:** the number of initial terms needed to separate all n-vertex trees grows with n. Terms up to L⁴ suffice for n ≤ 9, up to L⁵ for n ≤ 11, and up to L⁷ for n ≤ 14. This *suggests* that no fixed finite prefix suffices for all n; we have not proved that. It is consistent with Prouhet–Tarry–Escott-type constructions that make many initial terms agree.

## What remains open
The conjecture itself. A disproof would need two non-isomorphic trees whose sequences agree for *all* k. By Whitney's theorem their iterated line graphs are never isomorphic, so such an agreement would have to be "numerical". A proof would need a structural reading of the full sequence.
