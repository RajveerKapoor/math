import networkx as nx, random, itertools
random.seed(7)
cores=[]
for k in range(3,11): cores.append(nx.cycle_graph(k))
cores.append(nx.complete_graph(4)); cores.append(nx.complete_bipartite_graph(2,3)); cores.append(nx.complete_bipartite_graph(2,4))
for a,b,c in [(1,2,2),(2,2,2),(1,3,3),(2,3,3),(3,3,3),(2,2,4),(3,3,4),(1,4,4),(4,4,4)]:  # theta graphs with path lengths
    G=nx.Graph(); s,t='s','t'
    for i,L in enumerate((a,b,c)):
        prev=s
        for j in range(L-1): G.add_edge(prev,(i,j)); prev=(i,j)
        G.add_edge(prev,t)
    cores.append(G)
cores.append(nx.petersen_graph()); cores.append(nx.cubical_graph()); cores.append(nx.circular_ladder_graph(4))
out=set()
def attach(G,v,kind,tag):
    if kind[0]=='path':
        prev=v
        for j in range(kind[1]): G.add_edge(prev,(tag,j)); prev=(tag,j)
    elif kind[0]=='spider':  # spider with legs
        hub=(tag,'h'); G.add_edge(v,hub)
        for li,L in enumerate(kind[1]):
            prev=hub
            for j in range(L): G.add_edge(prev,(tag,li,j)); prev=(tag,li,j)
kinds=[('path',1),('path',2),('path',3),('path',4),('path',5),('spider',(1,1)),('spider',(2,1)),('spider',(2,2)),('spider',(3,1))]
for trial in range(60000):
    C=random.choice(cores); G=nx.Graph(C); vs=list(C.nodes())
    for v in vs:
        for t in range(random.choice([0,0,1,1,2,2,3])):
            attach(G,v,random.choice(kinds),(str(v),t,trial))
    if G.number_of_nodes()>32: continue
    G=nx.convert_node_labels_to_integers(G)
    out.add(nx.to_graph6_bytes(G,header=False).decode().strip())
print("\n".join(out))
