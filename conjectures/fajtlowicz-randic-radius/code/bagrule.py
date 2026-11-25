import networkx as nx, sys, itertools, subprocess
def Rp(G): return sum(1/max(G.degree(u),G.degree(v)) for u,v in G.edges())
def bag(C,S):
    H=nx.Graph(C)
    for v in S: H.add_edge(v,('L',v))
    d=dict(H.degree()); kap={v:sum(1 for u in H[v] if d[u]<d[v]) for v in C}
    for u,v in C.edges():
        if d[u]<d[v]: u,v=v,u
        ku=kap[u]-(d[v]<d[u]); kv=kap[v]-(d[u]<d[v])
        if -1/d[u]+ku/(d[u]*(d[u]-1))+kv/(d[v]*(d[v]-1))<=1e-12: return None
    return H
stats={'mindeg':[0,0],'maxdeg':[0,0],'mindeg_any':[0,0],'maxdeg_any':[0,0],'X_any':[0,0],'rH=rB':[0,0]}
for n in range(4,int(sys.argv[1])+1):
    out=subprocess.run(['nauty-geng','-cq','-d2',str(n)],capture_output=True,text=True).stdout.split()
    for g in out:
        C=nx.from_graph6_bytes(g.encode())
        if not nx.is_k_edge_connected(C,2): continue
        must=[v for v in C if C.degree(v)==2]; others=[v for v in C if C.degree(v)>2]
        for k in range(len(others)+1):
            for extra in itertools.combinations(others,k):
                S=set(must)|set(extra); H=bag(C,S)
                if H is None: continue
                ecc=nx.eccentricity(H); r=min(ecc.values()); rB=nx.radius(C)
                stats['rH=rB'][0]+= (r==rB); stats['rH=rB'][1]+=1
                sp=dict(nx.all_pairs_shortest_path_length(H))
                def crit(w):
                    l=('L',w)
                    return any(ecc[c]==r and [t for t in H if sp[c][t]==r]==[l] for c in C)
                d=dict(H.degree())
                mn=min(d[w] for w in S); mx=max(d[w] for w in S)
                mins=[w for w in S if d[w]==mn]; maxs=[w for w in S if d[w]==mx]
                stats['mindeg'][0]+= all(not crit(w) for w in mins); stats['mindeg'][1]+=1
                stats['mindeg_any'][0]+= any(not crit(w) for w in mins); stats['mindeg_any'][1]+=1
                stats['maxdeg'][0]+= all(not crit(w) for w in maxs); stats['maxdeg'][1]+=1
                stats['maxdeg_any'][0]+= any(not crit(w) for w in maxs); stats['maxdeg_any'][1]+=1
                X=[w for w in S if d[w]==3]
                if X: stats['X_any'][0]+= any(not crit(w) for w in X); stats['X_any'][1]+=1
print(stats)
