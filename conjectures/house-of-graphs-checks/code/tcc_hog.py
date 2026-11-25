# Total Colouring Conjecture (Behzad 1965, Vizing 1964): chi''(G) <= Delta+2. Proven for Delta <= 5; test HoG graphs with Delta >= 6.
# Exact CP-SAT feasibility of a total colouring with Delta+2 colours (vertices and edges; adjacent/incident elements get distinct colours).
import networkx as nx, sys
from ortools.sat.python import cp_model
def total_colourable(G,k,tl):
    m=cp_model.CpModel(); V=list(G); E=list(G.edges())
    cv={v:m.NewIntVar(0,k-1,'') for v in V}; ce={e:m.NewIntVar(0,k-1,'') for e in E}
    for v in V:
        inc=[ce[e] for e in E if v in e]
        m.AddAllDifferent(inc+[cv[v]])
    for u,v in E: m.Add(cv[u]!=cv[v])
    if E: m.Add(ce[E[0]]==0)
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=1
    r=s.Solve(m); return {cp_model.OPTIMAL:1,cp_model.FEASIBLE:1,cp_model.INFEASIBLE:0}.get(r,-1)
tested=0; bad=0; und=[]
for line in open(sys.argv[1]):
    gid,n,g=line.split(); n=int(n)
    if n>int(sys.argv[2]): continue
    G=nx.from_graph6_bytes(g.encode())
    if G.number_of_edges()==0: continue
    D=max(d for _,d in G.degree())
    if D<6: continue
    tested+=1; r=total_colourable(G,D+2,float(sys.argv[3]))
    if r==0: bad+=1; print('TCC COUNTEREXAMPLE',gid,n,D,g,flush=True)
    elif r==-1: und.append(gid); print('undecided',gid,n,D,flush=True)
    else: print('ok',gid,n,D,flush=True)
print('tested(Delta>=6)',tested,'counterexamples',bad,'undecided',len(und),flush=True)
