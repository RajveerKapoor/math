import networkx as nx, random
random.seed(11)
out=set()
def emit(G):
    if G.number_of_nodes()>32 or not nx.is_connected(G): return
    G=nx.convert_node_labels_to_integers(G); out.add(nx.to_graph6_bytes(G,header=False).decode().strip())
kinds=[('path',1),('path',2),('spider',(1,1)),('spider',(1,1,1)),('star',2),('star',3),('tri',0),('c4',0)]
def attach(G,v,kind,tag):
    if kind[0]=='path':
        prev=v
        for j in range(kind[1]): G.add_edge(prev,(tag,j)); prev=(tag,j)
    elif kind[0]=='spider':
        hub=(tag,'h'); G.add_edge(v,hub)
        for li,L in enumerate(kind[1]):
            prev=hub
            for j in range(L): G.add_edge(prev,(tag,li,j)); prev=(tag,li,j)
    elif kind[0]=='star':
        for j in range(kind[1]): G.add_edge(v,(tag,j))
    elif kind[0]=='tri':
        G.add_edge(v,(tag,0)); G.add_edge(v,(tag,1)); G.add_edge((tag,0),(tag,1))
    elif kind[0]=='c4':
        G.add_edge(v,(tag,0)); G.add_edge((tag,0),(tag,1)); G.add_edge((tag,1),(tag,2)); G.add_edge((tag,2),v)
bases=[]
for k in range(5,25): bases.append(nx.cycle_graph(k))
for k in range(4,13): bases.append(nx.circular_ladder_graph(k)); 
for k in range(5,16):
    bases.append(nx.circulant_graph(k,[1,2]))
    if k>=7: bases.append(nx.circulant_graph(k,[1,3]))
for a in range(3,6):
    for b in range(3,7): bases.append(nx.grid_2d_graph(a,b,periodic=True))
# cycle of blobs: cycle where each vertex replaced by small graph
for k in range(4,9):
    for blob in ['K3','C4','K4','P2']:
        G=nx.Graph()
        for i in range(k):
            if blob=='K3': G.add_edges_from([((i,0),(i,1)),((i,1),(i,2)),((i,0),(i,2))])
            if blob=='C4': G.add_edges_from([((i,0),(i,1)),((i,1),(i,2)),((i,2),(i,3)),((i,3),(i,0))])
            if blob=='K4': G.add_edges_from([((i,a),(i,b)) for a in range(4) for b in range(a+1,4)])
            if blob=='P2': G.add_edge((i,0),(i,1))
            G.add_edge((i,1 if blob!='C4' else 2),((i+1)%k,0))
        bases.append(G)
for B in bases: emit(B)
for trial in range(80000):
    B=random.choice(bases); G=nx.Graph(B); vs=list(B.nodes()); p=random.choice([0.1,0.3,0.6,1.0])
    for v in vs:
        if random.random()<p:
            for t in range(random.choice([1,1,2])): attach(G,v,random.choice(kinds),(str(v),t))
    # random extra chords occasionally
    if random.random()<0.2:
        u,v=random.sample(vs,2); G.add_edge(u,v)
    emit(G)
print("\n".join(out))
