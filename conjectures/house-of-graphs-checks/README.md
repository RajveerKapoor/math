# Named conjectures tested on the entire House of Graphs database

**Status: ATTEMPT (search for counterexamples). No counterexample found. These are NOT resolutions.**

The [House of Graphs](https://houseofgraphs.org) holds 30 161 curated "interesting" graphs with up to 250 vertices: snarks, cages, hypohamiltonian graphs, extremal and record graphs, and so on. On 2026-11-25 we downloaded all of them through the site's public API (`/api/enquiry` with a vertex-count range query) and tested several open named conjectures. This curated set is where counterexamples to graph conjectures are often found.

| Conjecture | Graphs tested | Result | Script |
|---|---|---|---|
| Fajtlowicz R ≥ r − 1; (★) R′ ≥ r − 1/2; Caporossi–Hansen R ≥ r (non-even-paths) | 29 723 connected | no violation; min slack 0.914 / 0 / 0 | `code/fajt_hog.py` (see the `fajtlowicz-randic-radius` folder) |
| Kelmans / Akiyama–Kano (λ = ⌊n/3⌋ for 3-connected cubic graphs) | 8 471 3-connected cubic | no violation | `code/kel_hog.py` (see the `kelmans-p3-cubic` folder) |
| Elphick–Linz–Wocjan (Σ_{i≤min(ω,n⁺)} λ_i² ≤ 2(1−1/ω)m) | 30 127 with edges | no violation; max LHS − RHS ≈ 6·10⁻¹² (equality cases) | `code/elw_hog.py` |
| Reed's ω, Δ, χ conjecture (χ ≤ ⌈(ω+Δ+1)/2⌉) | 27 338 with ≤ 150 vertices | no violation; all decided (DSATUR, then CP-SAT when needed) | `code/colorconj.py` |
| Borodin–Kostochka (Δ ≥ 9, ω ≤ Δ − 1 ⇒ χ ≤ Δ − 1) | same set, restricted to Δ ≥ 9 | no violation | `code/colorconj.py` |
| Erdős–Gyárfás (δ ≥ 3 ⇒ a cycle of length 2^k) | 26 393 with δ ≥ 3 | no violation; every graph has a cycle of length 4, 8, 16, … found by exhaustive DFS | `code/egyarfas.py` |
| Barnette (3-connected cubic bipartite planar ⇒ Hamiltonian) | 70 such graphs | all Hamiltonian | `code/hamconj.py`, `results/barnette_sheehan_matthews_sumner.txt` |
| Sheehan (4-regular Hamiltonian ⇒ a second Hamiltonian cycle) | 843 Hamiltonian 4-regular graphs with ≤ 120 vertices | every one has a second Hamiltonian cycle (CP-SAT with the first cycle forbidden) | same |
| Matthews–Sumner (4-connected claw-free ⇒ Hamiltonian) | 744 4-connected claw-free graphs with ≤ 150 vertices | all Hamiltonian | same |
| Akiyama–Watanabe (bipartite planar ⇒ induced forest ≥ ⌈5n/8⌉) | all 1 192 bipartite planar graphs with 8 ≤ n ≤ 120 | no violation; every graph certified by an explicit induced forest of size ≥ ⌈5n/8⌉ (CP-SAT, 30 s per graph; 58 graphs certified feasible but not proven optimal); equality at HoG #1022 (n = 8, forest 5) | `code/aw_hog.py`, `results/akiyama_watanabe.txt` |
| Total Colouring Conjecture (Behzad–Vizing: χ″ ≤ Δ + 2; open for Δ ≥ 6) | all 13 880 graphs with Δ ≥ 6 | no counterexample; 13 815 have an explicit (Δ+2)-total-colouring (CP-SAT); **65 undecided** within 20 s each (listed in `results/total_colouring_nonok.txt`) | `code/tcc_hog.py` |
| Berge–Fulkerson (6 perfect matchings covering each edge exactly twice) | all bridgeless cubic graphs: 6 669 are 3-edge-colourable (trivial), and all 2 638 snarks (non-3-edge-colourable) were tested | no counterexample; every snark has an explicit Fulkerson cover; 0 undecided | `code/bf_hog.py`, `results/berge_fulkerson_summary.txt` |

All exact claims rest on exact solvers: CP-SAT feasibility or optimality, or exhaustive DFS. A "no violation" therefore means each inequality was certified for each graph, not merely estimated.
