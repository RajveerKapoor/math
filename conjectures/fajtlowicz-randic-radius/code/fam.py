import networkx as nx, random, sys
out=[]
def emit(G):
    G=nx.convert_node_labels_to_integers(G)
    if G.number_of_nodes()<=32 and nx.is_connected(G): out.append(nx.to_graph6_bytes(G,header=False).decode().strip())
# suns
for k in range(3,17):
    for t in range(1,4):
        if k*(t+1)>32: continue
        G=nx.cycle_graph(k)
        for v in range(k):
            for j in range(t): G.add_edge(v,(v,j))
        emit(G)
# cycle with pendant paths at every / alternate vertex
for k in range(4,17):
    for L in range(1,4):
        for step in (1,2):
            G=nx.cycle_graph(k); 
            for v in range(0,k,step):
                prev=v
                for j in range(L): G.add_edge(prev,(v,j)); prev=(v,j)
            emit(G)
# random sparse graphs
random.seed(1)
for trial in range(20000):
    nn=random.randint(10,24)
    T=nx.random_labeled_tree(nn,seed=random.randint(0,10**9)) if hasattr(nx,'random_labeled_tree') else nx.random_tree(nn,seed=random.randint(0,10**9))
    G=nx.Graph(T)
    for _ in range(random.randint(1,6)):
        u,v=random.sample(range(nn),2); G.add_edge(u,v)
    # sometimes add leaves to random vertices
    for _ in range(random.randint(0,4)):
        if G.number_of_nodes()<32: G.add_edge(random.randrange(nn),('x',_))
    emit(G)
print("\n".join(out))
