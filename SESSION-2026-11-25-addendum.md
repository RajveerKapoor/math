# Session addendum, 2026-11-25 (continuation of the 2026-11-24 loop)

## Status-checked this block (not pursued, with reasons)
| Conjecture | Finding |
|---|---|
| Radenković–Gutman (path minimizes Laplacian energy among trees) | Claimed resolved, computer-assisted (J. J. Gebendorfer, Zenodo, Sept 2026; reported in google-deepmind/formal-conjectures #7222). |
| Hoffmann-Ostenhof 3-decomposition conjecture | Claimed proved (arXiv:2608.25385, Aug 2026). Earlier SAT verification for n ≤ 28. |
| 3/5-conjecture for the domination game | Stated as proved in Portier–Versteegen (arXiv 2023). |
| Šoltés' problem | Open. Vertex-transitive graphs up to 47 vertices and cubic vertex-transitive graphs up to 1280 vertices have already been searched (Bašić–Knor–Škrekovski; Cambie 2024). A search here would add little. |
| Kotzig's P(k)-graph conjecture | Open. Known for k ≤ 20 (Kostochka 1988); the Xing–Hu "k ≥ 12" proof is flawed. No uniform idea found. |
| Bondy–Jackson (planar uniquely Hamiltonian graphs have a degree-2 vertex) | Open. Verified to 25 vertices (Klocker–Fleischner–Raidl 2020). |
| Sheehan's conjecture | Open for 4-regular. Proved for r ≥ 17 (arXiv:2611.06985, Nov 2026). |
| Jeśmanowicz's conjecture | Open. Partial results rely on Baker-type methods. Not attempted. |
| Tang–Liu–Wang positive p-energy conjecture | Being actively resolved by others: bipartite graphs, odd p and p = 4 done (arXiv:2606.30996); a Zenodo record claims p ≥ 3. Our weak-majorization idea fails only on bipartite graphs for n ≤ 9, a case already covered. Not pursued further. |

## Fajtlowicz: main work of this block
See `conjectures/fajtlowicz-randic-radius/README.md` and issue #5.
* Progress: n ≤ 11 verification; the CPS bag-conjecture frontier; Theorem D and D\* (clean, verified for n ≤ 9); the corona case.
* Two of our own claims were found wrong and publicly retracted:
  1. "Pendant paths have length 1 in a minimal counterexample": the proof step was invalid.
  2. "Theorem E", a local 2-packing inequality: false for large bags, with explicit 61-vertex counterexample, although it held on all 2.6 M small cases.

**Lesson:** exhaustive small-case evidence is not reliable for "local" inequalities whose slack does not grow with n.
