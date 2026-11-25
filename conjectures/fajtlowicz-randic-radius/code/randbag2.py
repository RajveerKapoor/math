import random, networkx as nx, sys, itertools
random.seed(int(sys.argv[1])); NMAX=int(sys.argv[2]); TR=int(sys.argv[3])
def is_bag(C,S):
    H=nx.Graph(C)
    for v in S: H.add_edge(v,('L',v))
    d=dict(H.degree()); kap={v:sum(1 for u in H[v] if d[u]<d[v]) for v in C}
    for u,v in C.edges():
        if d[u]<d[v]: u,v=v,u
        ku=kap[u]-(d[v]<d[u]); kv=kap[v]-(d[u]<d[v])
        if -1/d[u]+ku/(d[u]*(d[u]-1))+kv/(d[v]*(d[v]-1))<=1e-12: return None
    return H
def gamma_c(C):
    n=C.number_of_nodes(); nodes=list(C); cl={v:set(C[v])|{v} for v in C}
    for k in range(1,n+1):
        for Q in itertools.combinations(nodes,k):
            dom=set().union(*[cl[v] for v in Q])
            if len(dom)==n and nx.is_connected(C.subgraph(Q)): return k
def Rp(H): return sum(1/max(H.degree(u),H.degree(v)) for u,v in H.edges())
worst=(1e9,None); bags=0; worstbag=(1e9,None)
for t in range(TR):
    N=random.randint(6,NMAX)
    mode=random.random()
    if mode<0.4:
        C=nx.cycle_graph(N)
        for _ in range(random.randint(N//2,2*N)):
            u,v=random.sample(range(N),2); C.add_edge(u,v)
    elif mode<0.7:  # hubs + degree-2 connectors (K_{2,m}-like, theta chains)
        h=random.randint(2,max(2,N//3)); C=nx.Graph()
        for i in range(h): C.add_node(('h',i))
        k=0
        while C.number_of_nodes()<N:
            a,b=random.sample(range(h),2); C.add_edge(('h',a),('x',k)); C.add_edge(('x',k),('h',b)); k+=1
        for _ in range(random.randint(0,h)):
            a,b=random.sample(range(h),2); C.add_edge(('h',a),('h',b))
    else:  # random graph with min degree >= 2
        C=nx.gnm_random_graph(N,random.randint(N,3*N))
    C=nx.convert_node_labels_to_integers(C)
    if C.number_of_nodes()<5 or not nx.is_connected(C) or not nx.is_k_edge_connected(C,2): continue
    deg2=[v for v in C if C.degree(v)==2]; others=[v for v in C if C.degree(v)>2]
    for rep in range(8):
        p=random.random(); S=set(deg2)|{v for v in others if random.random()<p}
        H=is_bag(C,S)
        if H is None: continue
        bags+=1; d=dict(H.degree())
        L=C.number_of_nodes()-gamma_c(C)
        irr=sum(abs(1/d[u]-1/d[v]) for u,v in C.edges()); lhs=L+sum(1/d[w] for w in S)
        sl=lhs-4-irr
        if sl<worst[0]: worst=(sl,nx.to_graph6_bytes(C,header=False).decode().strip(),sorted(S),C.number_of_nodes())
        bs=Rp(H)-nx.radius(C)-1
        if bs<worstbag[0]: worstbag=(bs,C.number_of_nodes())
        if sl<-1e-9: print("DAGGER FAIL",worst,flush=True)
print("bags",bags,"worst dagger slack",worst,"worst bag slack",worstbag)
