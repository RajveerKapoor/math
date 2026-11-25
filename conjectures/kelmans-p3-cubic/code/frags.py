# Build all 3-port fragments F = G' - v, G' a non-Hamiltonian 3-connected cubic graph of order 10,12,14; dedupe by orbit of v.
import networkx as nx, subprocess
from ortools.sat.python import cp_model
def hamiltonian(G):
    m=cp_model.CpModel(); idx={v:i for i,v in enumerate(G)}; arcs=[]
    for u,v in G.edges():
        arcs.append((idx[u],idx[v],m.NewBoolVar(''))); arcs.append((idx[v],idx[u],m.NewBoolVar('')))
    m.AddCircuit(arcs); s=cp_model.CpSolver(); s.parameters.num_workers=1
    r=s.Solve(m); assert r in (cp_model.OPTIMAL,cp_model.FEASIBLE,cp_model.INFEASIBLE); return r!=cp_model.INFEASIBLE
out=[]
for n in (10,12,14):
    gs=subprocess.run(['nauty-geng','-cq','-d3','-D3',str(n)],capture_output=True,text=True).stdout.split()
    nh=[g for g in gs if nx.node_connectivity(nx.from_graph6_bytes(g.encode()))>=3 and not hamiltonian(nx.from_graph6_bytes(g.encode()))]
    print('# n=%d non-hamiltonian 3-connected cubic: %d'%(n,len(nh)),flush=True)
    for g in nh:
        G=nx.from_graph6_bytes(g.encode()); seen=set()
        for v in G:
            H=G.copy(); H.add_edge(v,'a'); H.add_edge('a','b')
            c=subprocess.run(['nauty-labelg','-q'],input=nx.to_graph6_bytes(nx.convert_node_labels_to_integers(H),header=False),capture_output=True).stdout.decode().strip()
            if c in seen: continue
            seen.add(c); out.append((g,v))
for g,v in out: print(g,v)
