import numpy as np, networkx as nx, itertools
def perron(G):
    A=nx.to_numpy_array(G,nodelist=sorted(G.nodes())); w,V=np.linalg.eigh(A); x=np.abs(V[:,-1]); return w[-1],x
def build(a,b,L):
    G=nx.complete_bipartite_graph(a,b)   # nodes 0..a+b-1
    prev=0; nid=a+b
    for i in range(L):
        G.add_edge(prev,nid); prev=nid; nid+=1
    t1=prev; G.add_edge(t1,nid); G.add_edge(t1,nid+1); G.add_edge(nid,nid+1)  # triangle t1,nid,nid+1
    return G
for (a,b,L) in [(3,3,2),(3,3,4),(4,4,4),(5,5,6),(2,6,3)]:
    G=build(a,b,L); n=G.number_of_nodes()
    lam,x=perron(G)
    # independent set S = colour class of G minus triangle edge containing t1 side
    H=G.copy(); nodes=sorted(G.nodes()); t2,t3=n-2,n-1; H.remove_edge(t2,t3)
    col=nx.bipartite.color(H)
    S=[v for v in nodes if col[v]!=col[t2]]
    assert all(not G.has_edge(u,v) for u,v in itertools.combinations(S,2))
    wS=sum(x[v]**2 for v in S)
    k=3; R=np.sqrt((k-2)**2+4*(k-1)*(n-k+1))
    print((a,b,L),'n',n,'sum_S x^2 =',round(wS,8),' bound(1/2-(k-2)/(2R))=',round(0.5-(k-2)/(2*R),8),' bound(1/2-(k-2)/R)=',round(0.5-(k-2)/R,8))
