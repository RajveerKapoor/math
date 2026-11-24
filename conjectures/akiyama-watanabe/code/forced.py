# find bipartite planar quadrangulations H with 8a(H) <= 5n+2 and a vertex in every maximum induced forest
import networkx as nx, subprocess, sys
from gadget import maxforest_constrained
n=int(sys.argv[1]); d=sys.argv[2] if len(sys.argv)>2 else '-d2'
p=subprocess.Popen(['nauty-geng','-c','-b',d,'-q',str(n),'%d:%d'%(2*n-4,2*n-4)],stdout=subprocess.PIPE,text=True)
cnt=0
for line in p.stdout:
    H=nx.from_graph6_bytes(line.strip().encode())
    if not nx.check_planarity(H)[0]: continue
    a=maxforest_constrained(H)
    if 8*a>5*n+2: continue
    cnt+=1
    forced=[v for v in H if maxforest_constrained(H,force_out=(v,))<a]
    print(n,line.strip(),'a',a,'forced vertices',forced,'degrees',dict(H.degree()),flush=True)
print('n',n,'low-a quadrangulations',cnt)
