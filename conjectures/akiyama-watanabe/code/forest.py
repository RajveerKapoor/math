import networkx as nx, itertools
def max_induced_forest(G):
    # exact via branch and bound on vertices (small graphs): maximize |F| s.t. G[F] acyclic
    nodes=sorted(G.nodes(), key=lambda v:-G.degree(v)); n=len(nodes)
    adj={v:set(G[v]) for v in G}
    best=[0]
    # union-find incremental with recursion
    def rec(i, chosen, parent):
        if len(chosen)+(n-i)<=best[0]: return
        if i==n:
            best[0]=len(chosen); return
        v=nodes[i]
        # try include v: check it doesn't close a cycle: v's neighbours in chosen must be in distinct components
        def find(p,x):
            while p[x]!=x: x=p[x]
            return x
        roots=[find(parent,u) for u in adj[v] if u in chosen]
        if len(roots)==len(set(roots)):
            p2=dict(parent); p2[v]=v
            for r in roots: p2[r]=v
            rec(i+1, chosen|{v}, p2)
        rec(i+1, chosen, parent)
    rec(0, frozenset(), {})
    return best[0]
