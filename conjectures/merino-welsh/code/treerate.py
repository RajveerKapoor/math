import networkx as nx, numpy as np, random, scipy.sparse as sp, scipy.sparse.linalg as spl
from scipy.sparse.linalg import splu
random.seed(1)
def biregular(a,b,nA):
    nB=nA*a//b
    G=nx.bipartite.configuration_model([a]*nA,[b]*nB,create_using=nx.MultiGraph(),seed=random.randint(0,10**9))
    G=nx.Graph(G)  # drop multi-edges (few)
    G.remove_edges_from(nx.selfloop_edges(G))
    return G
def logtau(G):
    G=nx.convert_node_labels_to_integers(max(nx.connected_components(G),key=len) and G.subgraph(max(nx.connected_components(G),key=len)))
    L=nx.laplacian_matrix(G).tocsc().astype(float)
    M=L[1:,1:]
    lu=splu(M)
    d=lu.U.diagonal()
    return np.sum(np.log(np.abs(d))), G.number_of_nodes(), G
for (a,b) in [(3,6),(4,4),(3,3),(3,5),(2,6),(4,8),(3,4)]:
    for nA in [1200,2400]:
        G=biregular(a,b,nA) if a!=b else nx.random_regular_graph(a,2*nA)
        lt,n,H=logtau(G)
        degs=[H.degree(v) for v in H]
        print("(%d,%d) n=%d  tau^(1/n)=%.4f  mean deg %.3f"%(a,b,n,np.exp(lt/n),np.mean(degs)))
