import networkx as nx, subprocess, sys, collections
from math import comb
def signature(T,K):
    G=nx.convert_node_labels_to_integers(T)
    sig=[G.number_of_nodes()]
    for k in range(K):
        # sizes: |V(L(G))| = |E(G)|
        sig.append(G.number_of_edges())
        if k==K-1: break
        if G.number_of_edges()>200000: break
        G=nx.convert_node_labels_to_integers(nx.line_graph(G))
    # extra term from degrees: |E(L^K)| = sum C(deg,2) of last graph  -> next count
    sig.append(sum(comb(d,2) for _,d in G.degree()))
    return tuple(sig)
if __name__=="__main__":
    n=int(sys.argv[1]); K=int(sys.argv[2])
    trees=subprocess.run(['nauty-gentreeg','-q',str(n)],capture_output=True,text=True).stdout.split()
    groups=collections.defaultdict(list)
    for s in trees:
        T=nx.from_sparse6_bytes(s.encode()) if s.startswith(':') else nx.from_graph6_bytes(s.encode())
        groups[signature(T,K)].append(s)
    coll=[g for g in groups.values() if len(g)>1]
    print('n',n,'trees',len(trees),'K',K,'distinct signatures',len(groups),'colliding groups',len(coll),'example',coll[:2],flush=True)
