import networkx as nx
def spider(legs):
    T=nx.Graph(); T.add_node(0); nid=1
    for L in legs:
        prev=0
        for i in range(L): T.add_edge(prev,nid); prev=nid; nid+=1
    return T
def seq(T,K):
    G=nx.convert_node_labels_to_integers(T); s=[G.number_of_nodes()]
    for k in range(K):
        G=nx.convert_node_labels_to_integers(nx.line_graph(G)); s.append(G.number_of_nodes())
    deg=dict(G.degree()); E=G.number_of_edges(); s.append(E)
    d1=[deg[x]+deg[y]-2 for x,y in G.edges()]; E1=sum(d1)//2; s.append(E1)
    return s
for fam in [[(1,9,9),(1,8,10),(1,7,11),(1,6,12)],[(2,9,9),(2,8,10),(2,6,12)]]:
    seqs=[seq(spider(l),6) for l in fam]
    for l,s in zip(fam,seqs): print(l,s)
    first_diff=[next((i for i in range(len(seqs[0])) if seqs[0][i]!=s[i]),None) for s in seqs[1:]]
    print('first index where differs from',fam[0],':',first_diff)
