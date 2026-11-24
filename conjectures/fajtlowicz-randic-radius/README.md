# Fajtlowicz's Randić-index/radius conjecture (Graffiti, 1988)

**Status: PARTIAL PROGRESS (a reduction plus computations). NOT solved.**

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
   The neither of the two surveys we read records this observation. It is elementary, so it may well be known.
2. **Exhaustive computation, connected graphs with n ≤ 9** (`code/randic2.py`; distances by repeated matrix products):
   * min R − (r−1) = √2 − 1/2 ≈ 0.914, attained exactly by the even paths P₄, P₆, P₈;
   * the harmonic index H also satisfies H ≥ r − 1 (min slack 5/6);
   * R ≥ d/2 holds, with min slack √2 − 1;
   * the "hard" class d ≤ 2r − 3 is rare: 0, 1, 4, 39 and 500 graphs for n = 5, …, 9. All of them satisfy even the stronger **R ≥ r**, with equality only for even cycles.

## What remains open
Prove R ≥ r − 1 for connected graphs with d ≤ 2r − 3. For self-centred graphs (d = r) this asks for R ≥ d − 1, about twice the Dvořák–Lidický–Škrekovski bound.
