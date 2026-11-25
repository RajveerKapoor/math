import networkx as nx
from ortools.sat.python import cp_model
def max_induced_forest_cpsat(G, time_limit=60.0, upper=None):
    V=list(G.nodes()); n=len(V); idx={v:i for i,v in enumerate(V)}
    m=cp_model.CpModel()
    x={v:m.NewBoolVar(f'x{v}') for v in V}
    t={v:m.NewIntVar(0,n,f't{v}') for v in V}
    par={}
    for u,v in G.edges():
        a=m.NewBoolVar(''); b=m.NewBoolVar('')   # a: u parent of v ; b: v parent of u
        par[(u,v)]=a; par[(v,u)]=b
        # if both chosen then exactly one orientation
        m.AddBoolOr([x[u].Not(),x[v].Not(),a,b])
        m.AddImplication(a,x[u]); m.AddImplication(a,x[v]); m.AddImplication(b,x[u]); m.AddImplication(b,x[v])
        m.AddBoolOr([a.Not(),b.Not()])
        m.Add(t[u]<t[v]).OnlyEnforceIf(a); m.Add(t[v]<t[u]).OnlyEnforceIf(b)
    for v in V:
        m.Add(sum(par[(u,v)] for u in G[v])<=1)
    if upper is not None: m.Add(sum(x.values())<=upper)
    m.Maximize(sum(x.values()))
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=time_limit; s.parameters.num_workers=1
    st=s.Solve(m)
    return int(s.ObjectiveValue()), s.StatusName(st), int(s.BestObjectiveBound())
def radial(M):
    ok,emb=nx.check_planarity(M)
    assert ok
    faces=[]; seen=set()
    for u,v in emb.edges():
        if (u,v) in seen: continue
        f=emb.traverse_face(u,v,mark_half_edges=seen)
        faces.append(f)
    Q=nx.Graph()
    for v in M.nodes(): Q.add_node(('v',v))
    for i,f in enumerate(faces):
        for v in f: Q.add_edge(('f',i),('v',v))
    return Q
