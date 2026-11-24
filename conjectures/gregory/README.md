# Gregory's conjecture (principal eigenvector mass on independent sets)

**Status: ALREADY RESOLVED IN LITERATURE (disproved). Not counted.**

## Statement
As stated in Liu–Ning, *Unsolved problems in spectral graph theory* (arXiv:2305.10290, Conj. 23, attributed to D. Gregory, 2010).
Let G be connected with chromatic number k ≥ 2, let S be an independent set, and let x be the unit Perron vector. Then
Σ_{v∈S} x_v² ≤ 1/2 − (k−2)/√((k−2)² + 4(k−1)(n−k+1)).
This strengthens Cioabă's theorem (ELA 20 (2010)), which gives the bound 1/2.

## Our check (2026-11-24)
* **The survey formula has a typo.** The claimed equality graph, the complete split graph S_{n,k−1}, has independent-set mass exactly 1/2 − (k−2)/(2R), where R = √((k−2)²+4(k−1)(n−k+1)). Without the factor 2 the survey's own equality claim fails (`near_bipartite_example.py` verifies this).
* **Both versions are false.** Take G = K_{a,b} with a long path attached, ending in a triangle; then χ = 3. Let S be the colour class of G minus one triangle edge. The identity λ·(Σ_{S^c}x² − Σ_S x²) = 2Σ_{uv∈E(S^c)} x_u x_v gives
  Σ_S x² = 1/2 − x_{t₂}x_{t₃}/λ.
  The correction is exponentially small in the path length, while the conjectured deficit is of order n^{−1/2}. For example (a,b,L) = (4,4,4), n = 14, gives Σ_S x² = 0.49999988 against the bound 0.4492.
* **Priority:** this conjecture was already disproved, e.g. "An exponentially small gap of the Perron vector on independent sets" (arXiv:2604.24077). Earlier constructions also appear in L. Liu, B. Ning, *Variants of spectral Turán theorems and eigenvectors of graphs* (arXiv:2312.16138) and in a 2025 JCTB paper. Our construction is a rediscovery of the same phenomenon.
