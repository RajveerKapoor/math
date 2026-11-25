# Berge-Fulkerson conjecture: every bridgeless cubic graph has 6 perfect matchings covering each edge exactly twice.
# Trivial for 3-edge-colourable graphs (each colour class twice); test all non-3-edge-colourable bridgeless cubic HoG graphs (snarks).
import networkx as nx, sys
from ortools.sat.python import cp_model
def solve(G,k,cover,tl):
    m=cp_model.CpModel(); E=list(G.edges()); x={(e,i):m.NewBoolVar('') for e in E for i in range(k)}
    for v in G:
        inc=[e for e in E if v in e]
        for i in range(k): m.AddExactlyOne(x[(e,i)] for e in inc)
    if cover is not None:
        for e in E: m.Add(sum(x[(e,i)] for i in range(k))==cover)
    m.Add(x[(E[0],0)]==1)
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=1
    r=s.Solve(m); return {cp_model.OPTIMAL:1,cp_model.FEASIBLE:1,cp_model.INFEASIBLE:0}.get(r,-1)
snarks=0; bad=0; und=0; col=0
for line in open(sys.argv[1]):
    gid,n,g=line.split(); n=int(n)
    G=nx.from_graph6_bytes(g.encode())
    if any(d!=3 for _,d in G.degree()) or not nx.is_connected(G) or nx.has_bridges(G): continue
    c3=solve(G,3,1,30)          # 3-edge-colouring = 3 perfect matchings partitioning E
    if c3==1: col+=1; continue
    if c3==-1: print('3-col undecided',gid,n,flush=True); und+=1; continue
    snarks+=1; r=solve(G,6,2,float(sys.argv[2]))
    if r==0: bad+=1; print('BERGE-FULKERSON COUNTEREXAMPLE',gid,n,g,flush=True)
    elif r==-1: und+=1; print('undecided',gid,n,flush=True)
    else: print('ok snark',gid,n,flush=True)
print('3-edge-colourable',col,'non-3-edge-colourable tested',snarks,'counterexamples',bad,'undecided',und,flush=True)
