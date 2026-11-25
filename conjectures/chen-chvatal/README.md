# Chen–Chvátal conjecture (lines in metric spaces), graph metrics

**Status: ATTEMPT (counterexample search). No counterexample found. NOT a resolution.**

## Statement
In a finite metric space (V, d), the *line* through distinct points a and b is

  ab = {x : d(a,x)+d(x,b) = d(a,b) or d(x,a)+d(a,b) = d(x,b) or d(a,b)+d(b,x) = d(a,x)}.

> **Conjecture (Chen–Chvátal 2008).** Every finite metric space on n ≥ 2 points either has a *universal* line (one containing all points) or has at least n distinct lines.

The conjecture is open even for metrics induced by connected graphs. Known results:
* graphs of diameter 2 and 3 (Matamala et al., 2025: arXiv:2510.19601 and arXiv:2512.12047);
* chordal, distance-hereditary and bipartite-related classes;
* the general lower bounds Ω(√n), and Ω(n^{4/7}) for graph metrics.

We found no published exhaustive computer search over all small graphs (checked 2026-11-25). Priority is uncertain.

## Our checks (2026-11-25)
* **All connected graphs on ≤ 11 vertices**: 1 006 700 565 graphs at n = 11, the complete count. Code: `code/cc.c`, which computes BFS distances, lines as bitsets, and deduplicates them. **No violation.**
* Among graphs with no universal line, the minimum of (#lines − n) is 1, 3, 2, 4, 3, 5 and 7 at n = 5, 6, 7, 8, 9, 10 and 11 (`results/exhaustive_n4-10.txt`, `results/exhaustive_n11.txt`).
* The tight cases at n ≤ 10 all have diameter 2. Graphs of diameter ≥ 4 with no universal line are rare and have large surplus: at least 11 extra lines at n = 10 (`code/cc2.c`).
* **House of Graphs**: all 29 720 connected graphs, up to 250 vertices (`code/cc_hog.py`). 17 715 of them have no universal line, and **none has fewer than n lines** (`results/house_of_graphs.txt`).
