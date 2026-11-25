import networkx as nx, math
from ortools.sat.python import cp_model
def max_induced_forest(G,tl=120):
    # induced forest: choose X; G[X] acyclic. Model via orientation/level encoding: each chosen vertex picks parent among chosen nbrs or is root; acyclicity via depth vars.
    m=cp_model.CpModel(); n=G.number_of_nodes(); x={v:m.NewBoolVar('') for v in G}
    # edge variables y_uv = x_u and x_v (induced edges); forest iff for every connected... use cycle-free via 'each induced edge oriented to parent; each vertex at most one parent; depth strictly increases'
    d={v:m.NewIntVar(0,n,'') for v in G}; p={}
    for u,v in G.edges():
        for a,b in ((u,v),(v,u)):
            p[(a,b)]=m.NewBoolVar('')  # a's parent is b
            m.AddImplication(p[(a,b)],x[a]); m.AddImplication(p[(a,b)],x[b])
            m.Add(d[a]>=d[b]+1).OnlyEnforceIf(p[(a,b)])
        # induced edge present => oriented one way
        m.AddBoolOr([p[(u,v)],p[(v,u)],x[u].Not(),x[v].Not()])
    for a in G: m.Add(sum(p[(a,b)] for b in G[a])<=1)
    m.Maximize(sum(x.values()))
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=2
    r=s.Solve(m); return int(s.ObjectiveValue()), int(s.BestObjectiveBound()+1e-9), r==cp_model.OPTIMAL
cnt=0; viol=0; worst=(9,None)
for line in open('all/hog_all.g6'):
    gid,n,g=line.split(); n=int(n)
    if n<8 or n>120: continue
    G=nx.from_graph6_bytes(g.encode())
    if not nx.is_bipartite(G) or not nx.check_planarity(G)[0]: continue
    cnt+=1; best,bound,opt=max_induced_forest(G,tl=30); print("done",gid,n,best,bound,opt,flush=True)
    need=math.ceil(5*n/8)
    if bound<need: viol+=1; print('AW VIOLATION',gid,n,bound,need,flush=True)
    if best<need: print('  not certified yet',gid,n,best,bound,need,flush=True)
    sl=best/n-5/8
    if sl<worst[0]: worst=(sl,gid,n,best)
print('bipartite planar graphs (8<=n<=120):',cnt,'violations',viol,'worst a/n - 5/8',worst)
