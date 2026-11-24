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

**Result:** every tree with at most 14 vertices is determined by the first eight terms |V(Lᵏ(T))|, k = 0, …, 7. This extends the previously reported verification range (n ≤ 10). Runs for n = 15 and 16 are in progress; see `results/`.

**Observation:** the number of initial terms needed to separate all n-vertex trees grows with n. Terms up to L⁴ suffice for n ≤ 9, up to L⁵ for n ≤ 11, and up to L⁷ for n ≤ 14. This *suggests* that no fixed finite prefix suffices for all n; we have not proved that. It is consistent with Prouhet–Tarry–Escott-type constructions that make many initial terms agree.

## What remains open
The conjecture itself. A disproof would need two non-isomorphic trees whose sequences agree for *all* k. By Whitney's theorem their iterated line graphs are never isomorphic, so such an agreement would have to be "numerical". A proof would need a structural reading of the full sequence.
