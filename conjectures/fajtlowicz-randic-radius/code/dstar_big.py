import networkx as nx, random, sys
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def Rp(C,S):
    d={v:C.degree(v)+(v in S) for v in C}
    return sum(1/max(d[u],d[v]) for u,v in C.edges())+sum(1/d[w] for w in S), d
def lm_ok(C,S,d): return all((v in S) or any(d[u]<d[v] for u in C[v]) for v in C)
def make_lm(C,S):
    S=set(S)
    while True:
        d={v:C.degree(v)+(v in S) for v in C}
        bad=[v for v in C if v not in S and not any(d[u]<d[v] for u in C[v])]
        if not bad: return S
        S.add(random.choice(bad))
def cds_upper(C):
    # leafy spanning tree heuristic: several greedy expansions from high-degree starts, then prune
    best=None
    starts=sorted(C,key=lambda v:-C.degree(v))[:5]
    for s in starts:
        Q={s}; dom=set(C[s])|{s}
        while len(dom)<len(C):
            cand=[v for v in dom if v not in Q]
            # pick candidate maximizing newly dominated
            v=max(cand,key=lambda v:(len(set(C[v])-dom),C.degree(v)))
            if not (set(C[v])-dom):
                # need a 2-step: pick candidate adjacent to a vertex adjacent to undominated
                v=max(cand,key=lambda v:max([len(set(C[u])-dom) for u in C[v] if u not in dom]+[0]))
            Q.add(v); dom|=set(C[v])
        # prune
        changed=True
        while changed:
            changed=False
            for v in sorted(Q,key=lambda v:C.degree(v)):
                Q2=Q-{v}
                if Q2 and nx.is_connected(C.subgraph(Q2)) and len(set().union(*[set(C[u])|{u} for u in Q2]))==len(C):
                    Q=Q2; changed=True; break
        if best is None or len(Q)<len(best): best=Q
    return len(best)
worst=1e9; cnt=0
fams=[]
for t in range(60):
    kind=random.choice(['gnm','tree+','hubs','subdiv','corona','grid'])
    n=random.randint(12,45)
    if kind=='gnm': C=nx.gnm_random_graph(n,random.randint(n,3*n))
    elif kind=='tree+':
        C=nx.random_labeled_tree(n,seed=random.randint(0,10**9)) if hasattr(nx,'random_labeled_tree') else nx.random_tree(n,seed=random.randint(0,10**9))
        for _ in range(random.randint(0,n//3)):
            u,v=random.sample(range(n),2); C.add_edge(u,v)
    elif kind=='hubs':
        h=random.randint(2,6); C=nx.Graph(); 
        for i in range(n): a,b=random.sample(range(h),2); C.add_edge(('h',a),('x',i)); C.add_edge(('x',i),('h',b))
        for _ in range(random.randint(0,h)): a,b=random.sample(range(h),2); C.add_edge(('h',a),('h',b))
    elif kind=='subdiv':
        B=nx.random_regular_graph(random.choice([3,4,5]),random.choice([6,8,10])); C=nx.Graph()
        for u,v in B.edges(): C.add_edge(u,(u,v)); C.add_edge((u,v),v)
    elif kind=='corona':
        C=nx.gnm_random_graph(n//2,random.randint(n//2,n))
    else:
        C=nx.grid_2d_graph(random.randint(3,6),random.randint(3,6),periodic=random.random()<0.5)
    if not nx.is_connected(C) or C.number_of_nodes()<7: continue
    C=nx.convert_node_labels_to_integers(C)
    for rep in range(3):
        S0=set(v for v in C if random.random()<random.random())
        if kind=='corona': S0=set(C)
        S=make_lm(C,S0); R,d=Rp(C,S)
        g=cds_upper(C); sl=2*R-4-g; cnt+=1
        if sl<worst: worst=sl; print('new worst',kind,'n',C.number_of_nodes(),'slack(upper-bound gc)=%.3f'%sl,flush=True)
print('configs',cnt,'worst slack (with heuristic gc upper bound)',worst)
