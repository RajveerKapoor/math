# Graphs with four negative eigenvalues

*A self-contained account of the results in this folder (computer-assisted; priority uncertain; 2026-11-25).*

## Statements
For a graph G, In(G) = (n⁺, n⁰, n⁻) is the inertia of its adjacency matrix A(G). G is *reduced* if no two vertices have the same open neighbourhood. Torgašev's functions are

* n⁺(k) = max{n⁺(G) : n⁻(G) = k}, and
* n(k) = max{|G| : G reduced, no isolated vertex, n⁻(G) = k}.

Known values: n⁺(1), n⁺(2), n⁺(3) = 1, 3, 6 and n(1), n(2), n(3) = 2, 6, 14 (Torgašev).

* **Theorem 1.** n⁺(4) = 11. The reduced graphs with n⁻ = 4 and n⁺ = 11 are exactly W₅, Γ, W₅ + K₁ and Γ + K₁.
* **Theorem 2.** n(4) = 30. Exactly four graphs attain it, each with inertia (4, 22, 4).

Here:
* W₅ is the Chen–Li graph: K₅ on {a_i}, the Petersen graph on the 2-subsets {b_S}, and a_i ~ b_S iff i ∈ S.
* Γ is the 3×3 grid graph: cells adjacent iff they share no line, the three row vertices and the three column vertices each forming a triangle, and each line joined to its three cells.

Theorem 2 confirms **Mohammadian's conjecture** n(k) ≤ 2^{k+1} − 2 for k = 4. Theorem 1 shows the Akbari–Elphick–Kumar–Pragada–Tang bound n⁺ ≤ n⁻(n⁻+1)/2, already disproved by Chen–Li, fails at k = 4 by exactly one.

## Lemmas (elementary)
Throughout, H = G − v, and b ∈ {0,1}^{V(H)} is the neighbourhood vector of v.

**L0 (bordered inertia).**
* If b ∉ col A(H), then In(G) = In(H) + (1, −1, 1).
* If b = A(H)y, then In(G) = In(H) + In(−yᵀA(H)y).

*Proof.* Conjugate by [[I, −y],[0, 1]]. In the second case this gives the block diagonal matrix diag(A(H), −yᵀA(H)y). In the first case, write b = A(H)y + z with 0 ≠ z ∈ ker A(H). On ker A(H) ⊕ ⟨e_v⟩ the form is [[0, z],[zᵀ, c]], which has one positive and one negative eigenvalue and uses up one kernel dimension. ∎

**L1.** If G is reduced and G − v is not, then In(G − v) = In(G) − (1, −1, 1).

*Proof.* Twins u, u′ of G − v must be separated by v, so b_u ≠ b_{u′}. Rows u and u′ of A(G − v) are equal, so every vector in col A(G − v) has equal u- and u′-coordinates. Hence b ∉ col, and L0 applies. ∎

**L2 (core vertices).** Suppose x ∈ ker A(G) and x_v ≠ 0. Then In(G − v) = In(G) − (0, 1, 0). If G is also reduced, so is G − v.

*Proof.* Write x = (x′, x_v). The rows u ≠ v of A(G)x = 0 give b = A(H)y with y = −x′/x_v. Row v gives b·x′ = 0, so yᵀA(H)y = yᵀb = 0, and L0 applies. If G − v were not reduced, L1 would make the nullity increase, a contradiction. ∎

**L3 (Bondy 1972).** n distinct subsets of an n-set remain distinct after deleting some element. Applied to the neighbourhoods of a reduced graph, this gives a vertex whose deletion leaves the graph reduced.

**L4 (reduction and chains).**
* Removing a twin or an isolated vertex changes only n⁰. So does deleting a core vertex (L2).
* Hence every G with n⁻ = k contains a nonsingular reduced induced subgraph G′ with In(G′) = (n⁺(G), 0, k).
* Deleting Bondy vertices one at a time from G′ (order N = n⁺ + k) gives reduced induced subgraphs G_M of every order M ≤ N, with n⁻(G_M) ≤ k and n⁺(G_M) ≥ M − k (interlacing).

**L5 (basis lemma).** Let G have rank ρ.
* It has a nonsingular induced subgraph B on ρ vertices, and A(G) = Cᵀ A(B)⁻¹ C with C = A(G)[V(B), ·]. By Sylvester, In(G) has the same nonzero part as In(B).
* Every vertex x of G is determined by its neighbourhood vector c_x on V(B). It satisfies c_xᵀ adj(B) c_x = 0, and for two vertices, c_xᵀ adj(B) c_y ∈ {0, det B}, the two values meaning non-adjacent and adjacent.
* Conversely, every set of distinct nonzero such vectors that are pairwise compatible gives a reduced graph with basis B.

## Proof of Theorem 1 (computation)
Let S(M) be the set of reduced graphs of order M with n⁻ ≤ 4 and n⁺ ≥ M − 4.
* By L3 and interlacing, S(M) ⊆ ext(S(M−1)), the single-vertex extensions.
* We computed S(M) exactly for M ≤ 16, starting from a brute-force S(8). Admissibility of each extension is screened with L0 using generous tolerances, isomorphs are removed with nauty, and inertia is then recomputed exactly with a 128-bit Faddeev–LeVerrier characteristic polynomial and Descartes' rule.
* The sizes are 3 730, 10 401, 14 424, 10 810, 4 473, 993, 110, **2** and **0** for M = 8, …, 16.
* By L4, a graph with n⁻ = 4 and n⁺ = p gives a member of S(p + 4). Hence p ≤ 11.
* The two members of S(15) are W₅ and Γ. Extending back through core vertices (L2) gives only W₅ + K₁ and Γ + K₁. ∎

*Validation.* The same pipeline reproduces Torgašev's n⁺(3) = 6 and n(1..3) = 2, 6, 14, and matches brute force at every order checked.

## Proof of Theorem 2 (computation)
* By L5, n(4) is the maximum, over all nonsingular B with n⁻(B) = 4, of |B| + ω(Compat_B), where Compat_B is the compatibility graph on the admissible non-seed vectors.
* These B are exactly the graphs with In = (|B| − 4, 0, 4). By Theorem 1 their orders are 5–15. Theorem 1's computation lists all of them: **45 155** graphs.
* An exact maximum-clique search over every one gives **30**, attained by four graphs. The same code reproduces n(1..3) and the ACK maxima m(2..9). ∎

## Remarks
* The maximum order of a reduced graph with n⁻ = 4 and n⁺ = p is 5, 10, 18, **30**, 26, 22, 20, 17, 15, 15, 15 for p = 1, …, 11. Analogous rows for k = 2, 3 also peak at n⁺ = n⁻ with value 2^{k+1} − 2.
* The ACK conjecture (|G| ≤ m(rank) for reduced G) implies Mohammadian's conjecture for all graphs with n⁺ ≤ n⁻, since m(2k) = 2^{k+1} − 2.
* A complete computation for k = 5 needs all nonsingular graphs with n⁻ = 5. Already at order 10 there are 4.3 · 10⁶ of them, which we could not handle. W₆ shows n⁺(5) ≥ 16, and no single-vertex extension of W₅, W₆ or W₇ increases n⁺.
