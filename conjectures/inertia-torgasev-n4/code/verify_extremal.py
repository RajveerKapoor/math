#!/usr/bin/env python3
"""Independent verification of the extremal graphs in this folder (exact arithmetic where it matters).

Checks:
  1. W5 (Chen-Li) and Gamma, built from their *definitions*, are isomorphic to the two graph6 strings
     in results/inertia_11_0_4_reduced_both.txt, and both have exact inertia (11, 0, 4).
  2. The four 30-vertex graphs in results/mohammadian_k4_extremal_order30.g6 are reduced
     (no isolated vertices, no twins), have exact rank 8, and have inertia (4, 22, 4).
Run from this folder:  python3 code/verify_extremal.py
"""
import itertools, sys
import networkx as nx
import sympy as sp

def exact_inertia(G):
    """(n+, n0, n-) from the exact characteristic polynomial (Descartes' rule is exact for real-rooted polynomials)."""
    x = sp.symbols('x')
    c = sp.Poly(sp.Matrix(nx.to_numpy_array(G, dtype=int)).charpoly(x).as_expr(), x).all_coeffs()
    n0 = 0
    while c and c[-1] == 0:
        c.pop(); n0 += 1
    sc = lambda cs: sum(1 for a, b in zip(cs, cs[1:]) if a * b < 0)
    nz = [t for t in c if t != 0]
    npos = sc(nz)
    neg = [t * (-1) ** (len(c) - 1 - i) for i, t in enumerate(c)]
    nneg = sc([t for t in neg if t != 0])
    return npos, n0, nneg

def W(k):
    G = nx.Graph(); pts = [('a', i) for i in range(k)]; prs = [('b', S) for S in itertools.combinations(range(k), 2)]
    G.add_edges_from(itertools.combinations(pts, 2))
    for (_, S), (_, T) in itertools.combinations(prs, 2):
        if not set(S) & set(T): G.add_edge(('b', S), ('b', T))
    for (_, i) in pts:
        for (_, S) in prs:
            if i in S: G.add_edge(('a', i), ('b', S))
    return G

def Gamma():
    G = nx.Graph(); cells = [('c', i, j) for i in range(3) for j in range(3)]
    rows = [('r', i) for i in range(3)]; cols = [('k', j) for j in range(3)]
    for a, b in itertools.combinations(cells, 2):
        if a[1] != b[1] and a[2] != b[2]: G.add_edge(a, b)
    G.add_edges_from(itertools.combinations(rows, 2)); G.add_edges_from(itertools.combinations(cols, 2))
    for (_, i, j) in cells:
        G.add_edge(('c', i, j), ('r', i)); G.add_edge(('c', i, j), ('k', j))
    return G

def reduced(G):
    return min(dict(G.degree()).values()) > 0 and len({frozenset(G[v]) for v in G}) == G.number_of_nodes()

ok = True
listed = [nx.from_graph6_bytes(l.split()[0].encode()) for l in open('results/inertia_11_0_4_reduced_both.txt')]
for name, G in (('W5', W(5)), ('Gamma', Gamma())):
    In = exact_inertia(G); iso = [nx.is_isomorphic(G, H) for H in listed]
    print(f'{name}: n={G.number_of_nodes()} m={G.number_of_edges()} exact inertia={In} reduced={reduced(G)} matches listed graph #{iso.index(True) if any(iso) else None}')
    ok &= In == (11, 0, 4) and any(iso) and reduced(G)
print('W5 and Gamma non-isomorphic:', not nx.is_isomorphic(W(5), Gamma()))
for l in open('results/mohammadian_k4_extremal_order30.g6'):
    G = nx.from_graph6_bytes(l.strip().encode()); M = sp.Matrix(nx.to_numpy_array(G, dtype=int)); r = M.rank()
    ev = sorted(float(e) for e in __import__('numpy').linalg.eigvalsh(nx.to_numpy_array(G)))
    npos = sum(e > 1e-8 for e in ev); nneg = sum(e < -1e-8 for e in ev)
    print(f'order-30 graph: m={G.number_of_edges()} reduced={reduced(G)} exact rank={r} numeric (n+,n-)=({npos},{nneg}) smallest |nonzero eig|={min(abs(e) for e in ev if abs(e)>1e-8):.4f}')
    ok &= reduced(G) and r == 8 and npos == 4 and nneg == 4
print('ALL CHECKS PASSED' if ok else 'SOME CHECK FAILED'); sys.exit(0 if ok else 1)
