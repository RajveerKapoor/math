import random, networkx as nx, sys
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def Rp(G): return sum(1/max(G.degree(u),G.degree(v)) for u,v in G.edges())
def is_bag(C,S):
    H=nx.Graph(C)
    for v in S: H.add_edge(v,('L',v))
    d=dict(H.degree())
    kap={v:sum(1 for u in H[v] if d[u]<d[v]) for v in C}
    for u,v in C.edges():
        if d[u]<d[v]: u,v=v,u
        ku=kap[u]-(d[v]<d[u]); kv=kap[v]-(d[u]<d[v])
        dR=-1/d[u]+ku/(d[u]*(d[u]-1))+kv/(d[v]*(d[v]-1))
        if dR<=1e-12: return None
    return H
def allcrit(H,S):
    ecc=nx.eccentricity(H); r=min(ecc.values())
    sp=dict(nx.all_pairs_shortest_path_length(H))
    for w in S:
        l=('L',w); ok=False
        for c in H:
            if ecc[c]!=r: continue
            far=[t for t in H if sp[c][t]==r]
            if far==[l]: ok=True; break
        if not ok: return False
    return True
found=0; bags=0
for trial in range(200000):
    N=random.randint(6,14)
    # random 2-edge-connected graph: random cycle + random chords/ears
    C=nx.cycle_graph(N); 
    for _ in range(random.randint(N//2, 2*N)):
        u,v=random.sample(range(N),2); C.add_edge(u,v)
    if not nx.is_k_edge_connected(C,2): continue
    deg2=[v for v in C if C.degree(v)==2]
    others=[v for v in C if C.degree(v)>2]
    for rep in range(6):
        p=random.random()
        S=set(deg2)|{v for v in others if random.random()<p}
        H=is_bag(C,S)
        if H is None: continue
        bags+=1
        if allcrit(H,S):
            found+=1; print("ALLCRIT", nx.to_graph6_bytes(C,header=False).decode().strip(), sorted(S), flush=True)
print("bags tested",bags,"allcrit",found)
