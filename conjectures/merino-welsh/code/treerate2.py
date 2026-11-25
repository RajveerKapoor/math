import networkx as nx, numpy as np, random
from scipy.sparse.linalg import splu
random.seed(2)
def biregular(a,b,nA):
    nB=nA*a//b
    G=nx.Graph(nx.bipartite.configuration_model([a]*nA,[b]*nB,create_using=nx.MultiGraph(),seed=random.randint(0,10**9)))
    G.remove_edges_from(nx.selfloop_edges(G)); return G
def taurate(G):
    H=G.subgraph(max(nx.connected_components(G),key=len)); H=nx.convert_node_labels_to_integers(H)
    L=nx.laplacian_matrix(H).tocsc().astype(float); lu=splu(L[1:,1:]); return np.exp(np.sum(np.log(np.abs(lu.U.diagonal())))/H.number_of_nodes())
for a in (3,4):
    for b in range(a+2,16):
        nA=b*400
        t=taurate(biregular(a,b,nA))
        mn=a*b/(a+b); fa=b/(a+b); fb=a/(a+b)
        strong=2**mn*(1-2**(1-a))**fa*(1-2**(1-b))**fb
        print("(%d,%d): tau-rate %.4f   strong-heuristic %.4f   ratio strong/tau %.4f"%(a,b,t,strong,strong/t))
