# Revised Local Irregularity Conjecture (Sedlar-Skrekovski): every connected decomposable graph other than the bow-tie B has a locally irregular 3-edge-colouring.
import networkx as nx, sys
from ortools.sat.python import cp_model
def lir_ok(G,k=3,tl=120):
    m=cp_model.CpModel(); E=list(G.edges()); x={(e,c):m.NewBoolVar('') for e in E for c in range(k)}
    for e in E: m.AddExactlyOne(x[(e,c)] for c in range(k))
    inc={v:[] for v in G}
    for e in E: inc[e[0]].append(e); inc[e[1]].append(e)
    d={(v,c):m.NewIntVar(0,len(inc[v]),'') for v in G for c in range(k)}
    for v in G:
        for c in range(k): m.Add(d[(v,c)]==sum(x[(e,c)] for e in inc[v]))
    for e in E:
        u,v=e
        for c in range(k): m.Add(d[(u,c)]!=d[(v,c)]).OnlyEnforceIf(x[(e,c)])
    m.Add(x[(E[0],0)]==1)
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=2
    r=s.Solve(m); return {cp_model.OPTIMAL:1,cp_model.FEASIBLE:1,cp_model.INFEASIBLE:0}.get(r,-1)
tested=0; bad=[]; und=[]
for line in open(sys.argv[1]):
    gid,n,g=line.split(); n=int(n)
    if n<3 or n>int(sys.argv[2]): continue
    G=nx.from_graph6_bytes(g.encode())
    if not nx.is_connected(G) or G.number_of_edges()==0: continue
    # skip non-decomposable: odd paths, odd cycles (trees handled by known theorem: trees have lir<=3)
    if nx.is_tree(G): continue
    if all(d==2 for _,d in G.degree()) and G.number_of_edges()%2==1: continue
    tested+=1; r=lir_ok(G)
    if r==0: bad.append(gid); print('NEEDS >3 COLOURS',gid,n,G.number_of_edges(),g,flush=True)
    if r==-1: und.append(gid); print('undecided',gid,n,flush=True)
print('tested',tested,'needs>3',len(bad),'undecided',len(und),flush=True)
