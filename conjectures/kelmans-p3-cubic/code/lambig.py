# Lambda-packing check (floor(n/3) disjoint 3-vertex paths) for large cubic graphs via ILP (OR-tools CP-SAT), plus P3-factor containing each edge for n%3==0 (sampled edges)
import sys, json, networkx as nx
from ortools.sat.python import cp_model
def packing(G, force_edge=None, timelimit=60):
    m=cp_model.CpModel(); paths=[]
    for c in G:
        nb=sorted(G[c])
        for i in range(len(nb)):
            for j in range(i+1,len(nb)):
                paths.append((nb[i],c,nb[j]))
    x=[m.NewBoolVar('') for _ in paths]
    cover={v:[] for v in G}
    for k,(a,c,b) in enumerate(paths):
        for v in (a,c,b): cover[v].append(x[k])
    for v in G: m.Add(sum(cover[v])<=1)
    n=G.number_of_nodes(); m.Add(sum(x)==n//3)
    if force_edge:
        u,v=force_edge; m.Add(sum(x[k] for k,(a,c,b) in enumerate(paths) if (c==u and v in (a,b)) or (c==v and u in (a,b)))>=1)
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=timelimit; s.parameters.num_workers=1
    r=s.Solve(m); return {cp_model.OPTIMAL:1,cp_model.FEASIBLE:1,cp_model.INFEASIBLE:0}.get(r,-1)
hog=sys.argv[1]
import glob
seen={}
for f in glob.glob(hog+'/*.json'):
    if f.endswith('q.json') or f.endswith('res.json'): continue
    d=json.load(open(f))
    for x in d.get('_embedded',{}).get('graphSearchModelList',[]):
        if len(x['adjacencyList'])<=64: continue
        G=nx.Graph(); [G.add_edge(i,j) for i,nb in enumerate(x['adjacencyList']) for j in nb]
        if all(G.degree(v)==3 for v in G) and nx.is_connected(G) and nx.node_connectivity(G)>=3: seen[x['graphId']]=G
print('large 3-connected cubic graphs:',len(seen),flush=True)
bad=0
for gid,G in sorted(seen.items(),key=lambda t:t[1].number_of_nodes()):
    n=G.number_of_nodes(); r=packing(G)
    ze='-'
    if n%3==0 and r==1:
        ze=1
        for e in list(G.edges())[:12]:
            t=packing(G,e,30)
            if t==0: ze=0; print('  edge',e,'in no Lambda-factor!',flush=True)
    if r!=1: bad+=1
    print(gid,'n',n,'lambda_ok',r,'z3(sampled 12 edges)',ze,flush=True)
print('done; non-confirmed',bad)
