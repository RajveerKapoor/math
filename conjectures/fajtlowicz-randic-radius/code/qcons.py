import networkx as nx, sys, itertools, subprocess
def is_bag(C,S):
    H=nx.Graph(C)
    for v in S: H.add_edge(v,('L',v))
    d=dict(H.degree()); kap={v:sum(1 for u in H[v] if d[u]<d[v]) for v in C}
    for u,v in C.edges():
        if d[u]<d[v]: u,v=v,u
        ku=kap[u]-(d[v]<d[u]); kv=kap[v]-(d[u]<d[v])
        if -1/d[u]+ku/(d[u]*(d[u]-1))+kv/(d[v]*(d[v]-1))<=1e-12: return None
    return H
def min_connectors(C,Q):
    # min number of extra vertices to make Q connected (Steiner-like): BFS over component graph via single extra vertices, greedy exact for small
    Q=set(Q); extra=0
    while True:
        comps=list(nx.connected_components(C.subgraph(Q)))
        if len(comps)<=1: return extra,Q
        # find a vertex outside Q adjacent to >=2 components; else add a shortest connecting path
        best=None
        for v in C:
            if v in Q: continue
            k=sum(1 for c in comps if any(u in c for u in C[v]))
            if k>=2 and (best is None or k>best[0]): best=(k,v)
        if best: Q.add(best[1]); extra+=1
        else:
            # shortest path between first comp and others
            c0=comps[0]; others=set().union(*comps[1:])
            p=min((nx.shortest_path(C,a,b) for a in c0 for b in others),key=len)
            for v in p[1:-1]: Q.add(v); extra+=1
worst={'Q1':1e9,'Q2':1e9}; ex={}
for n in range(5,int(sys.argv[1])+1):
    out=subprocess.run(['nauty-geng','-cq','-d2',str(n)],capture_output=True,text=True).stdout.split()
    for g in out:
        C=nx.from_graph6_bytes(g.encode())
        if not nx.is_k_edge_connected(C,2): continue
        must=[v for v in C if C.degree(v)==2]; others=[v for v in C if C.degree(v)>2]
        for k in range(len(others)+1):
            for extra in itertools.combinations(others,k):
                S=set(must)|set(extra); H=is_bag(C,S)
                if H is None: continue
                d=dict(H.degree())
                need=4+sum(abs(1/d[u]-1/d[v]) for u,v in C.edges())-sum(1/d[w] for w in S)
                # Q1: Y plus connectors
                Y=[v for v in C if d[v]>=4]
                e1,Q1=min_connectors(C,Y); s1=(n-len(Q1))-need
                # Q2: forest attaching each vertex to its max-degree core neighbour if strictly higher; Q2 = vertices with children, plus roots, plus connectors
                par={}
                for v in C:
                    hi=[u for u in C[v] if d[u]>d[v]]
                    if hi: par[v]=max(hi,key=lambda u:(d[u],u))
                internal=set(par.values())|{v for v in C if v not in par}
                # dominating? every vertex either in internal or has parent in internal (true by construction)
                e2,Q2=min_connectors(C,internal); s2=(n-len(Q2))-need
                for key,s in (('Q1',s1),('Q2',s2)):
                    if s<worst[key]: worst[key]=s; ex[key]=(g,sorted(S))
print(worst, ex)
