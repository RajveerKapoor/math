# Local Irregularity Conjecture (revised form of Sedlar–Škrekovski)

**Status: ATTEMPT (counterexample search). No new counterexample. NOT a resolution.**

## Statement
A graph is *locally irregular* if adjacent vertices have different degrees. A connected graph is *decomposable* if its edges can be coloured so that every colour class is locally irregular. The least number of colours needed is χ′_irr. The non-decomposable connected graphs are odd paths, odd cycles and a special family of cacti.

* **Baudon–Bensmail–Przybyło–Woźniak (2015):** χ′_irr ≤ 3 for every decomposable graph. This is false: the **bow-tie graph B** needs 4 colours (Sedlar–Škrekovski 2021).
* **Revised conjecture (Sedlar–Škrekovski, arXiv:2207.03941):** B is the *only* decomposable connected graph with χ′_irr > 3. It is proven for cacti, trees, subcubic claw-free graphs, graphs of very large minimum degree, and others. It is open in general as of 2026-11-25.

## Our checks (2026-11-25)
* **Exact backtracking (`code/lir.c`) on all connected graphs with n ≤ 10.** The n = 10 run covered 11 716 571 graphs; 109 dense ones were settled with CP-SAT (`code/lir_hog.py`).
  * Every decomposable graph has χ′_irr ≤ 3 **except exactly one**: the graph6 string `I?\`@?bKKw` (n = 10, m = 13). It consists of two "butterflies" (two triangles sharing a vertex) whose centres are joined by an edge, i.e. the bow-tie graph B. **The checker independently rediscovered B**, which validates it.
* **Sparse graphs:** all connected graphs with n = 11 and m ≤ 16 (1.27 M), n = 12 and m ≤ 17 (7.5 M), and n = 13 and m ≤ 18 (42.2 M) are 3-colourable whenever decomposable (`results/sparse_n11-13.txt`).
* **Butterfly gadgets (`code/gadget.py`):** 529 293 non-cactus graphs. Each is a 2-connected non-cycle core on 4 or 5 vertices with 0–2 pendant triangles and 0–2 pendant edges, or a pendant P₃, attached at every core vertex. All are 3-colourable.
* **House of Graphs (PARTIAL):** stopped after the first 12 953 of 30 161 database entries, to free CPU (`code/lir_hog.py` uses CP-SAT with a 120 s limit per graph; trees and odd cycles are skipped). Results:
  * every graph flagged as needing more than 3 colours, 7 in all (HoG ids 132, 238, 330, 416, 482, 822, 53503, with 5–9 vertices), is **non-decomposable**: it has no locally irregular colouring with ≤ 6 colours, so it is one of the known exceptional cacti;
  * **11 graphs are undecided** at the time limit (HoG ids 49481, 51398, 51399, 51424 and 56954–56960, with 109–162 vertices);
  * the remaining 17 208 entries were not tested.
  Log: `results/house_of_graphs_partial.txt`.
