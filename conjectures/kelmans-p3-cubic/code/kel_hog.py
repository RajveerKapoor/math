import networkx as nx
from ortools.sat.python import cp_model
def packing(G,tl=60):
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
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=2
    r=s.Solve(m); return {cp_model.OPTIMAL:1,cp_model.FEASIBLE:1,cp_model.INFEASIBLE:0}.get(r,-1)
cnt=0; bad=0; unk=0
for line in open('all/hog_all.g6'):
    gid,n,g=line.split(); n=int(n)
    G=nx.from_graph6_bytes(g.encode())
    if n<4 or any(d!=3 for _,d in G.degree()) or not nx.is_connected(G) or nx.node_connectivity(G)<3: continue
    cnt+=1; r=packing(G)
    if r==0: bad+=1; print('COUNTEREXAMPLE to (P):',gid,n,flush=True)
    if r==-1: unk+=1; print('undecided',gid,n,flush=True)
print('3-connected cubic graphs in HoG:',cnt,'violations',bad,'undecided',unk)
