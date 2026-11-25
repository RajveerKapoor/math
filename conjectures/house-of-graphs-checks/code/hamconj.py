import networkx as nx, sys
from ortools.sat.python import cp_model
def ham_cycle(G,tl=60,forbid=None):
    m=cp_model.CpModel(); arcs=[]; lits={}
    idx={v:i for i,v in enumerate(G)}
    for u,v in G.edges():
        for a,b in ((u,v),(v,u)):
            l=m.NewBoolVar(''); lits[(a,b)]=l; arcs.append((idx[a],idx[b],l))
    m.AddCircuit(arcs)
    if forbid:  # forbid a given cycle (list of arcs) to find a second HC
        m.AddBoolOr([lits[a].Not() for a in forbid])
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=2
    r=s.Solve(m)
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        return 1,[a for a,l in lits.items() if s.Value(l)]
    return (0 if r==cp_model.INFEASIBLE else -1),None
def ham_path(G,tl=60):
    H=G.copy(); H.add_node('z'); [H.add_edge('z',v) for v in G]
    return ham_cycle(H,tl)[0]
res={'barnette':[0,0,0],'lovasz':[0,0,0],'matthews_sumner':[0,0,0],'sheehan':[0,0,0]}
for line in open('all/hog_all.g6'):
    gid,n,g=line.split(); n=int(n)
    if n<3 or n>250: continue
    G=nx.from_graph6_bytes(g.encode())
    if not nx.is_connected(G): continue
    degs=[d for _,d in G.degree()]
    # Barnette
    if all(d==3 for d in degs) and nx.is_bipartite(G) and nx.check_planarity(G)[0] and nx.node_connectivity(G)>=3:
        res['barnette'][0]+=1; r,_=ham_cycle(G)
        if r==0: res['barnette'][1]+=1; print('BARNETTE COUNTEREXAMPLE',gid,n,flush=True)
        if r==-1: res['barnette'][2]+=1; print('barnette undecided',gid,n,flush=True)
    # Sheehan: 4-regular Hamiltonian -> second HC
    if all(d==4 for d in degs) and n<=120:
        r,cyc=ham_cycle(G)
        if r==1:
            res['sheehan'][0]+=1; r2,_=ham_cycle(G,60,forbid=cyc)
            if r2==0: res['sheehan'][1]+=1; print('SHEEHAN COUNTEREXAMPLE (uniquely hamiltonian 4-regular)',gid,n,flush=True)
            if r2==-1: res['sheehan'][2]+=1; print('sheehan undecided',gid,n,flush=True)
    # Matthews-Sumner: 4-connected claw-free -> Hamiltonian
    if min(degs)>=4 and n<=150:
        clawfree=True
        for v in G:
            nb=list(G[v])
            for a,b,c in __import__('itertools').combinations(nb,3):
                if not G.has_edge(a,b) and not G.has_edge(a,c) and not G.has_edge(b,c): clawfree=False; break
            if not clawfree: break
        if clawfree and nx.node_connectivity(G)>=4:
            res['matthews_sumner'][0]+=1; r,_=ham_cycle(G)
            if r==0: res['matthews_sumner'][1]+=1; print('MATTHEWS-SUMNER COUNTEREXAMPLE',gid,n,flush=True)
            if r==-1: res['matthews_sumner'][2]+=1; print('MS undecided',gid,n,flush=True)
print(res,flush=True)
