import numpy as np, networkx as nx, subprocess, sys
for n in range(3,10):
    out=subprocess.run(['nauty-geng','-q','-d1',str(n)],capture_output=True,text=True).stdout.split()
    for s in out:
        H=nx.from_graph6_bytes(s.encode()); A=nx.to_numpy_array(H)
        C=A+np.eye(n)
        if any((C[i]==C[j]).all() for i,j in H.edges()): continue
        ev=np.linalg.eigvalsh(A)
        sl=ev[-1]-np.clip(-1-ev,0,None).sum()-A.sum(1).max()/2
        if abs(sl)<1e-9:
            comps=[sorted(dict(H.subgraph(c).degree()).values()) for c in nx.connected_components(H)]
            print(n,s,'edges',H.number_of_edges(),'comps degs',comps,'spec',np.round(ev,3))
