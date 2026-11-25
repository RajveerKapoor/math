# For each quadrangulation: certify a(G) >= ceil(5n/8) via randomized greedy forests; fall back to exact B&B
import networkx as nx, sys, random, math
from forest import max_induced_forest
def greedy_forest(G,order):
    parent={}
    def find(x):
        while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
        return x
    F=set()
    for v in order:
        roots=[find(u) for u in G[v] if u in F]
        if len(roots)==len(set(roots)):
            F.add(v); parent[v]=v
            for r in roots: parent[r]=v
    return len(F)
inp=sys.argv[1]; random.seed(1)
cnt=0; exact=0; worst=(9,None)
for s in open(inp).read().split():
    G=nx.from_graph6_bytes(s.encode()); n=G.number_of_nodes(); need=math.ceil(5*n/8); cnt+=1
    best=0; nodes=list(G.nodes())
    for t in range(40):
        if t==0: order=sorted(nodes,key=lambda v:G.degree(v))
        else:
            random.shuffle(nodes); order=sorted(nodes,key=lambda v:G.degree(v)+random.random()*2)
        best=max(best,greedy_forest(G,order))
        if best>=need: break
    if best<need:
        exact+=1; a=max_induced_forest(G)
        if a<need: print('COUNTEREXAMPLE',s,a,'n',n,flush=True)
        best=a
        if a/n<worst[0]: worst=(a/n,s,a)
print(inp,'graphs',cnt,'needed exact',exact,'min a/n among exact-checked',worst,flush=True)
