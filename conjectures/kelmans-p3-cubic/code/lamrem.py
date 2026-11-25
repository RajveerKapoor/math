import sys, networkx as nx
sys.path.insert(0,'/tmp/claude-0/-home-user/67033cb7-0260-56c0-97d5-132a95234714/scratchpad/kelmans')
from ortools.sat.python import cp_model
def packing(G, force_edge=None, timelimit=60):
    m=cp_model.CpModel(); paths=[]
    for c in G:
        nb=sorted(G[c])
        for i in range(len(nb)):
            for j in range(i+1,len(nb)): paths.append((nb[i],c,nb[j]))
    x=[m.NewBoolVar('') for _ in paths]; cover={v:[] for v in G}
    for k,(a,c,b) in enumerate(paths):
        for v in (a,c,b): cover[v].append(x[k])
    for v in G: m.Add(sum(cover[v])<=1)
    m.Add(sum(x)==G.number_of_nodes()//3)
    if force_edge:
        u,v=force_edge; m.Add(sum(x[k] for k,(a,c,b) in enumerate(paths) if (c==u and v in (a,b)) or (c==v and u in (a,b)))>=1)
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=timelimit; s.parameters.num_workers=1
    r=s.Solve(m); return {cp_model.OPTIMAL:1,cp_model.FEASIBLE:1,cp_model.INFEASIBLE:0}.get(r,-1)
bad=0; cnt=0; z3bad=0
for line in open(sys.argv[1]):
    g=line.strip()
    if not g: continue
    G=nx.from_graph6_bytes(g.encode()); n=G.number_of_nodes(); cnt+=1
    r=packing(G)
    if r!=1: bad+=1; print('NOT CONFIRMED',g,n,r,flush=True)
    if n%3==0 and r==1:
        for e in G.edges():
            if packing(G,e,30)==0: z3bad+=1; print('Z3 VIOLATION',g,e,flush=True); break
print('checked',cnt,'lambda not confirmed',bad,'z3 violations',z3bad)
