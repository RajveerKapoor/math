import networkx as nx, sys
from math import comb
def parse(s): return nx.from_sparse6_bytes(s.encode()) if s.startswith(':') else nx.from_graph6_bytes(s.encode())
def terms(s, build_upto):
    G=nx.convert_node_labels_to_integers(parse(s)); seq=[G.number_of_nodes()]
    for k in range(build_upto):
        G=nx.convert_node_labels_to_integers(nx.line_graph(G)); seq.append(G.number_of_nodes())
    # G = L^build_upto ; use its edge list to get next three terms
    deg=dict(G.degree())
    E=G.number_of_edges(); seq.append(E)                       # |V(L^{b+1})|
    d1=[deg[x]+deg[y]-2 for x,y in G.edges()]                  # degrees of L^{b+1}
    E1=sum(d1)//2; seq.append(E1)                               # |V(L^{b+2})|
    E2=sum(d*d for d in d1)//2 - E1; seq.append(E2)            # |V(L^{b+3})| = 1/2 sum deg^2 - |E(L^{b+1})|
    return seq
import ast
pairs=[tuple(ast.literal_eval(l.split('K1 6 ')[1].split('] (')[0]+']')) for l in open(sys.argv[2]) if l.startswith('STILL')]
b=int(sys.argv[1])
for s,t in pairs:
    a=terms(s,b); c=terms(t,b)
    print(s, a); print(t, c); print('equal' if a==c else 'DIFFER at index %d'%next(i for i in range(len(a)) if a[i]!=c[i]), flush=True)
