import networkx as nx, subprocess, sys, math
from forest import max_induced_forest
n=int(sys.argv[1])
p=subprocess.Popen(['nauty-geng','-c','-b','-d3','-q',str(n),'%d:%d'%(2*n-4,2*n-4)],stdout=subprocess.PIPE,text=True)
cnt=0; planar=0; worst=(9,None)
for line in p.stdout:
    cnt+=1
    G=nx.from_graph6_bytes(line.strip().encode())
    if not nx.check_planarity(G)[0]: continue
    planar+=1
    a=max_induced_forest(G)
    r=a/n
    if r<worst[0]: worst=(r,line.strip(),a)
    if 8*a<5*n: print('COUNTEREXAMPLE',line.strip(),a,flush=True)
print('n',n,'bip graphs',cnt,'planar (quadrangulations)',planar,'min a/n',worst,' 5/8=',0.625)
