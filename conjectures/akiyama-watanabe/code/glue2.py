# Two-copy gluing search: G = H ∪_{s,t} H' ; check a(G) < 5 n(G)/8
import networkx as nx, subprocess, sys, itertools
from gadget import maxforest_constrained
from cpsat_forest import max_induced_forest_cpsat
def face_pairs(H):
    ok,emb=nx.check_planarity(H); seen=set(); pairs=set()
    for u,v in emb.edges():
        if (u,v) in seen: continue
        f=emb.traverse_face(u,v,mark_half_edges=seen)
        for a,b in itertools.combinations(f,2): pairs.add(tuple(sorted((a,b))))
    return pairs
def glue(H,s,t,swap):
    G=nx.Graph()
    for u,v in H.edges(): G.add_edge(('A',u),('A',v))
    m={s:('A',t),t:('A',s)} if swap else {s:('A',s),t:('A',t)}
    for u,v in H.edges():
        uu=m.get(u,('B',u)); vv=m.get(v,('B',v))
        if uu!=vv: G.add_edge(uu,vv)
    return G
n=int(sys.argv[1])
p=subprocess.Popen(['nauty-geng','-c','-b','-d2','-q',str(n),'%d:%d'%(2*n-4,2*n-4)],stdout=subprocess.PIPE,text=True)
cand=0; tested=0; best=(9,None)
col=None
for line in p.stdout:
    H=nx.from_graph6_bytes(line.strip().encode())
    if not nx.check_planarity(H)[0]: continue
    a=maxforest_constrained(H)
    if not (8*a < 5*n+7): continue
    cand+=1
    colr=nx.bipartite.color(H)
    for s,t in face_pairs(H):
        # quick necessary condition: every max forest contains s and t  <=> forcing s out or t out drops a
        if maxforest_constrained(H,force_out=(s,))>=a or maxforest_constrained(H,force_out=(t,))>=a: continue
        for swap in ([False,True] if colr[s]==colr[t] else [False]):
            G=glue(H,s,t,swap)
            if not nx.check_planarity(G)[0] or not nx.is_bipartite(G): continue
            tested+=1
            N=G.number_of_nodes()
            aG,st,ub=max_induced_forest_cpsat(G,time_limit=60)
            r=aG/N
            if r<best[0]: best=(r,line.strip(),(s,t,swap),aG,N)
            if 8*aG<5*N: print('COUNTEREXAMPLE?',line.strip(),(s,t,swap),'a(G)=',aG,st,'n=',N,flush=True)
print('n_H',n,'candidate H',cand,'glued graphs tested',tested,'best ratio',best,flush=True)
