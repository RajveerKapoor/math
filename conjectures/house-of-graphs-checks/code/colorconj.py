import networkx as nx, math, sys
from ortools.sat.python import cp_model
def chi_upto(G,k,tl=30):
    """return True if G is k-colorable (CP-SAT), None if unknown"""
    m=cp_model.CpModel(); n=G.number_of_nodes(); V=list(G)
    x={(v,c):m.NewBoolVar('') for v in V for c in range(k)}
    for v in V: m.AddExactlyOne([x[(v,c)] for c in range(k)])
    for u,v in G.edges():
        for c in range(k): m.AddBoolOr([x[(u,c)].Not(),x[(v,c)].Not()])
    # symmetry breaking: fix a max clique
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=2
    r=s.Solve(m); return True if r in (cp_model.OPTIMAL,cp_model.FEASIBLE) else (False if r==cp_model.INFEASIBLE else None)
cnt=0; reedbad=0; bkbad=0; unk=0
for line in open('all/hog_all.g6'):
    gid,n,g=line.split(); n=int(n)
    if n>150: continue
    G=nx.from_graph6_bytes(g.encode())
    if G.number_of_edges()==0: continue
    D=max(d for _,d in G.degree()); om=max(len(c) for c in nx.find_cliques(G))
    reedb=math.ceil((om+D+1)/2)
    # greedy coloring upper bound
    gc=max(nx.coloring.greedy_color(G,strategy='DSATUR').values())+1
    cnt+=1
    if gc>reedb:
        ok=chi_upto(G,reedb)
        if ok is False: reedbad+=1; print('REED (omega,Delta,chi) VIOLATION',gid,n,om,D,flush=True)
        elif ok is None: unk+=1; print('reed undecided',gid,n,flush=True)
    if D>=9 and om<=D-1 and gc>D-1:
        ok=chi_upto(G,D-1)
        if ok is False: bkbad+=1; print('BORODIN-KOSTOCHKA VIOLATION',gid,n,om,D,flush=True)
        elif ok is None: unk+=1; print('BK undecided',gid,n,flush=True)
print('graphs',cnt,'Reed violations',reedbad,'BK violations',bkbad,'undecided',unk)
