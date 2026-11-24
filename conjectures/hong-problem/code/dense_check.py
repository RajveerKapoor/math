# verify: for t <= n/2 missing edges, the unique lambda1-minimiser among graphs K_n - H (|E(H)|=t) is H = matching
import numpy as np, networkx as nx, subprocess, sys, math
for n in range(4,11):
    N=n*(n-1)//2
    for t in range(1,n//2+1):
        m=N-t
        out=subprocess.run(['nauty-geng','-cq',str(n),'%d:%d'%(m,m)],capture_output=True,text=True).stdout.split()
        best=(1e9,[])
        for s in out:
            G=nx.from_graph6_bytes(s.encode()); A=nx.to_numpy_array(G)
            l=np.linalg.eigvalsh(A)[-1]
            if l<best[0]-1e-9: best=(l,[G])
            elif abs(l-best[0])<1e-9: best[1].append(G)
        ok=all(max(dict(nx.complement(G).degree()).values())==1 for G in best[1])
        # closed form Phi(2t)
        s_=1.0; phi=(n-2-s_+math.sqrt((n+s_)**2-8*t))/2
        print(n,t,'#minimisers',len(best[1]),'all complements are matchings:',ok,'lambda1',round(best[0],10),'Phi(2t)',round(phi,10))
